from fastapi import FastAPI
from pydantic import BaseModel

from backend.predictor import predict_transaction

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="Predicts whether a transaction is fraudulent.",
    version="1.0.0",
)


class FraudDetection(BaseModel):
    step: int
    types: int
    amount: float
    oldbalanceorig: float
    newbalanceorig: float
    oldbalancedest: float
    newbalancedest: float
    isflaggedfraud: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=list[str])
def predict(data: FraudDetection) -> list[str]:
    return [predict_transaction(data.model_dump())]
