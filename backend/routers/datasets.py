import shutil
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
import pandas as pd

from database import get_db, Dataset
from config import DATASETS_DIR
from services.eda import perform_eda

router = APIRouter(prefix="/api/datasets", tags=["datasets"])


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...), db: Session = Depends(get_db)):
    filepath = DATASETS_DIR / file.filename
    with open(filepath, "wb") as f:
        shutil.copyfileobj(file.file, f)

    df = pd.read_csv(filepath)
    dataset = Dataset(
        filename=file.filename,
        filepath=str(filepath),
        num_rows=len(df),
        num_cols=len(df.columns),
    )
    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return {"id": dataset.id, "filename": dataset.filename, "num_rows": dataset.num_rows, "num_cols": dataset.num_cols}


@router.get("/{dataset_id}")
def get_dataset(dataset_id: int, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        return {"error": "Dataset not found"}
    return {
        "id": dataset.id,
        "filename": dataset.filename,
        "num_rows": dataset.num_rows,
        "num_cols": dataset.num_cols,
        "task_type": dataset.task_type,
        "target_column": dataset.target_column,
        "created_at": dataset.created_at,
    }


@router.get("/{dataset_id}/eda")
def get_eda(dataset_id: int, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        return {"error": "Dataset not found"}
    return perform_eda(dataset.filepath)
