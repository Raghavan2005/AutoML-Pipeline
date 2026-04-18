from datetime import datetime, timezone
from celery import Celery
import joblib

from config import REDIS_URL, MODELS_DIR
from database import SessionLocal, Dataset, Experiment, TrainedModel
from services.preprocessing import preprocess_dataset
from services.training import train_single_model, CLASSIFICATION_MODELS, REGRESSION_MODELS
from services.evaluation import evaluate_classification, evaluate_regression

celery_app = Celery("automl", broker=REDIS_URL, backend=REDIS_URL)
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
)


@celery_app.task(name="run_experiment")
def run_experiment(experiment_id: int):
    db = SessionLocal()
    try:
        experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
        dataset = db.query(Dataset).filter(Dataset.id == experiment.dataset_id).first()

        task_type = dataset.task_type
        models_dict = CLASSIFICATION_MODELS if task_type == "classification" else REGRESSION_MODELS

        data = preprocess_dataset(dataset.filepath, dataset.target_column, task_type)

        results = []

        for algo_name in models_dict:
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

        experiment.status = "completed"
        experiment.completed_at = datetime.now(timezone.utc)
        db.commit()

    except Exception as e:
        experiment.status = "failed"
        db.commit()
        raise e
    finally:
        db.close()
