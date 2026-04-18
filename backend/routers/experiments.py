from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db, Dataset, Experiment, TrainedModel, ExperimentLog
from models.schemas import ExperimentCreate
from tasks.train_task import run_experiment

router = APIRouter(prefix="/api/experiments", tags=["experiments"])


@router.post("/")
def create_experiment(req: ExperimentCreate, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == req.dataset_id).first()
    if not dataset:
        return {"error": "Dataset not found"}

    dataset.target_column = req.target_column
    dataset.task_type = req.task_type

    model_count = 6
    experiment = Experiment(
        dataset_id=req.dataset_id,
        status="running",
        total_models=model_count,
        completed_models=0,
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    run_experiment(experiment.id)

    return {"id": experiment.id, "status": experiment.status, "total_models": model_count}


@router.get("/{experiment_id}")
def get_experiment(experiment_id: int, db: Session = Depends(get_db)):
    exp = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    if not exp:
        return {"error": "Experiment not found"}
    return {
        "id": exp.id,
        "dataset_id": exp.dataset_id,
        "status": exp.status,
        "total_models": exp.total_models,
        "completed_models": exp.completed_models,
        "created_at": exp.created_at,
        "completed_at": exp.completed_at,
    }


@router.get("/{experiment_id}/logs")
def get_logs(experiment_id: int, after: int = 0, db: Session = Depends(get_db)):
    logs = (
        db.query(ExperimentLog)
        .filter(ExperimentLog.experiment_id == experiment_id, ExperimentLog.id > after)
        .order_by(ExperimentLog.id.asc())
        .all()
    )
    return [
        {
            "id": log.id,
            "timestamp": log.timestamp,
            "level": log.level,
            "message": log.message,
        }
        for log in logs
    ]


@router.get("/{experiment_id}/leaderboard")
def get_leaderboard(experiment_id: int, db: Session = Depends(get_db)):
    models = (
        db.query(TrainedModel)
        .filter(TrainedModel.experiment_id == experiment_id)
        .order_by(TrainedModel.rank.asc().nullslast())
        .all()
    )
    return [
        {
            "id": m.id,
            "algorithm_name": m.algorithm_name,
            "hyperparameters": m.hyperparameters,
            "metrics": m.metrics,
            "training_time": m.training_time,
            "rank": m.rank,
            "feature_importance": m.feature_importance,
        }
        for m in models
    ]
