# AutoML Pipeline

A full-stack AutoML platform that automatically trains, tunes, and compares multiple ML models. Upload a CSV dataset and let the system find the best model for you.

## Features

- **Auto EDA** - Automatic exploratory data analysis with statistics, distributions, and correlation matrices
- **Multi-Model Training** - Trains 6 models simultaneously (Random Forest, XGBoost, LightGBM, SVM, KNN, Logistic/Linear Regression)
- **Hyperparameter Tuning** - Optuna-powered Bayesian optimization (20 trials per model)
- **Model Leaderboard** - Ranked comparison with metrics, radar charts, and bar charts
- **Feature Importance** - Visualize which features matter most for each model
- **Model Export** - Download the best model as a `.joblib` file
- **Classification & Regression** - Supports both task types with appropriate metrics

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, FastAPI |
| Frontend | React, Vite, Recharts |
| ML | scikit-learn, XGBoost, LightGBM, Optuna |
| Task Queue | Celery, Redis |
| Database | SQLite (SQLAlchemy) |

## Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- Redis

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
```

### Start Redis

```bash
redis-server
```

## Running

### Start Backend

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

### Start Celery Worker

```bash
cd backend
source venv/bin/activate
celery -A tasks.train_task.celery_app worker --loglevel=info
```

### Start Frontend

```bash
cd frontend
npm run dev
```

Open http://localhost:5173 in your browser.

## Usage

1. **Upload** - Drag and drop a CSV file
2. **Explore** - Review auto-generated EDA (stats, charts, data preview)
3. **Configure** - Select target column and task type (classification/regression)
4. **Train** - Click "Start Auto-Training" and watch progress
5. **Compare** - View the leaderboard with ranked models and metrics
6. **Download** - Export the best model

## Metrics

**Classification:** Accuracy, Precision, Recall, F1-Score, ROC-AUC

**Regression:** RMSE, MAE, R², MAPE

## Project Structure

```
AutoML/
├── backend/
│   ├── main.py              # FastAPI entry point
│   ├── database.py          # SQLAlchemy models
│   ├── config.py            # Configuration
│   ├── routers/             # API endpoints
│   ├── services/            # EDA, preprocessing, training, evaluation
│   ├── tasks/               # Celery async tasks
│   └── artifacts/           # Saved datasets & models
├── frontend/
│   ├── src/
│   │   ├── pages/           # Upload, EDA, Experiment, Leaderboard
│   │   ├── components/      # Reusable UI components
│   │   └── api.js           # API client
│   └── package.json
└── README.md
```
