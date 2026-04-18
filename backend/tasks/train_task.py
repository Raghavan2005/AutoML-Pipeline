import threading
from datetime import datetime, timezone
import joblib

from config import MODELS_DIR
from database import SessionLocal, Dataset, Experiment, TrainedModel, ExperimentLog
from services.preprocessing import preprocess_dataset
from services.training import train_single_model, CLASSIFICATION_MODELS, REGRESSION_MODELS
from services.evaluation import evaluate_classification, evaluate_regression


def _log(db, experiment_id, message, level="INFO"):
    entry = ExperimentLog(experiment_id=experiment_id, level=level, message=message)
    db.add(entry)
    db.commit()


def run_experiment(experiment_id: int):
    thread = threading.Thread(target=_run_experiment_sync, args=(experiment_id,), daemon=True)
    thread.start()


def _run_experiment_sync(experiment_id: int):
    db = SessionLocal()
    try:
        experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
        dataset = db.query(Dataset).filter(Dataset.id == experiment.dataset_id).first()

        task_type = dataset.task_type
        models_dict = CLASSIFICATION_MODELS if task_type == "classification" else REGRESSION_MODELS

        _log(db, experiment_id, f"Experiment started | Dataset: {dataset.filename} | Task: {task_type}")
        _log(db, experiment_id, f"Dataset shape: {dataset.num_rows} rows x {dataset.num_cols} cols | Target: {dataset.target_column}")
        _log(db, experiment_id, f"Models to train: {', '.join(models_dict.keys())}")

        _log(db, experiment_id, "Preprocessing data...")
        data = preprocess_dataset(dataset.filepath, dataset.target_column, task_type)
        _log(db, experiment_id, f"Preprocessing complete | Train: {data['X_train'].shape[0]} samples | Test: {data['X_test'].shape[0]} samples | Features: {len(data['feature_names'])}")

        results = []

        for i, algo_name in enumerate(models_dict, 1):
            _log(db, experiment_id, f"[{i}/{len(models_dict)}] Training {algo_name}...")
            _log(db, experiment_id, f"  Running Optuna hyperparameter search (20 trials)...")

            try:
                result = train_single_model(
                    algo_name,
                    data["X_train"], data["y_train"],
                    data["X_test"], data["y_test"],
                    task_type,
                    data["feature_names"],
                    n_trials=20,
                )

                if task_type == "classification":
                    metrics = evaluate_classification(data["y_test"], result["y_pred"], result["y_proba"])
                else:
                    metrics = evaluate_regression(data["y_test"], result["y_pred"])

                params_str = ", ".join(f"{k}={v}" for k, v in result["best_params"].items()) if result["best_params"] else "defaults"
                _log(db, experiment_id, f"  Best params: {params_str}")

                metrics_str = " | ".join(f"{k}: {v}" for k, v in metrics.items() if v is not None)
                _log(db, experiment_id, f"  Metrics: {metrics_str}")
                _log(db, experiment_id, f"  Trained in {result['training_time']}s", "SUCCESS")

                model_path = str(MODELS_DIR / f"exp{experiment_id}_{algo_name.replace(' ', '_')}.joblib")
                joblib.dump(result["model"], model_path)

                trained_model = TrainedModel(
                    experiment_id=experiment_id,
                    algorithm_name=algo_name,
                    hyperparameters=result["best_params"],
                    metrics=metrics,
                    model_path=model_path,
                    training_time=result["training_time"],
                    feature_importance=result["feature_importance"],
                )
                db.add(trained_model)
                db.commit()

                results.append((trained_model, metrics))

            except Exception as e:
                _log(db, experiment_id, f"  FAILED: {str(e)}", "ERROR")
                trained_model = TrainedModel(
                    experiment_id=experiment_id,
                    algorithm_name=algo_name,
                    metrics={"error": str(e)},
                    training_time=0,
                )
                db.add(trained_model)
                db.commit()
                results.append((trained_model, None))

            experiment.completed_models += 1
            db.commit()

        primary_metric = "f1" if task_type == "classification" else "r2"
        valid_results = [(m, met) for m, met in results if met and primary_metric in met]
        valid_results.sort(key=lambda x: x[1][primary_metric], reverse=True)

        for rank, (model, _) in enumerate(valid_results, 1):
            model.rank = rank
        db.commit()

        if valid_results:
            best = valid_results[0]
            _log(db, experiment_id, f"Best model: {best[0].algorithm_name} ({primary_metric}: {best[1][primary_metric]})", "SUCCESS")

        experiment.status = "completed"
        experiment.completed_at = datetime.now(timezone.utc)
        db.commit()
        _log(db, experiment_id, "Experiment completed successfully!", "SUCCESS")

    except Exception as e:
        _log(db, experiment_id, f"Experiment failed: {str(e)}", "ERROR")
        experiment.status = "failed"
        db.commit()
    finally:
        db.close()
