import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ARTIFACTS_DIR = BASE_DIR / "artifacts"
ARTIFACTS_DIR.mkdir(exist_ok=True)
DATASETS_DIR = ARTIFACTS_DIR / "datasets"
DATASETS_DIR.mkdir(exist_ok=True)
MODELS_DIR = ARTIFACTS_DIR / "models"
MODELS_DIR.mkdir(exist_ok=True)

DATABASE_URL = f"sqlite:///{BASE_DIR / 'automl.db'}"
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
