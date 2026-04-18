from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import datasets, experiments, models

app = FastAPI(title="AutoML Pipeline", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(datasets.router)
app.include_router(experiments.router)
app.include_router(models.router)


@app.get("/")
def root():
    return {"message": "AutoML Pipeline API", "version": "1.0.0"}
