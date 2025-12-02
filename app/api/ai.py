
from fastapi import APIRouter
import numpy as np

router = APIRouter(prefix="/ai", tags=["AI"])

@router.get("/forecast")
def forecast():
    fake_prediction = np.random.rand() * 1000 + 500
    return {"predicted_next_month_expense": round(float(fake_prediction), 2)}
