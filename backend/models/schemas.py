from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DatasetResponse(BaseModel):
    id: int
    filename: str
    num_rows: int
    num_cols: int
    task_type: Optional[str] = None
    target_column: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ExperimentCreate(BaseModel):
    dataset_id: int
    target_column: str
    task_type: str


class ExperimentResponse(BaseModel):
    id: int
    dataset_id: int
    status: str
    total_models: int
    completed_models: int
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TrainedModelResponse(BaseModel):
    id: int
    experiment_id: int
    algorithm_name: str
    hyperparameters: Optional[dict] = None
    metrics: Optional[dict] = None
    training_time: Optional[float] = None
    rank: Optional[int] = None
    feature_importance: Optional[dict] = None
    created_at: datetime

    class Config:
        from_attributes = True
