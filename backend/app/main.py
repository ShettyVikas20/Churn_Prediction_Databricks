from fastapi import FastAPI

from app.api.dataset import router as dataset_router

app = FastAPI(
    title="Customer Churn Platform"
)

app.include_router(dataset_router)


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }