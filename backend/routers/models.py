from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from database import get_db, TrainedModel

router = APIRouter(prefix="/api/models", tags=["models"])


@router.get("/{model_id}/download")
def download_model(model_id: int, db: Session = Depends(get_db)):
    model = db.query(TrainedModel).filter(TrainedModel.id == model_id).first()
    if not model or not model.model_path:
        return {"error": "Model not found"}
    return FileResponse(
        model.model_path,
        filename=f"{model.algorithm_name.replace(' ', '_')}_model.joblib",
        media_type="application/octet-stream",
    )


@router.get("/{model_id}/importance")
def get_importance(model_id: int, db: Session = Depends(get_db)):
    model = db.query(TrainedModel).filter(TrainedModel.id == model_id).first()
    if not model:
        return {"error": "Model not found"}
    return {"algorithm_name": model.algorithm_name, "feature_importance": model.feature_importance or {}}
