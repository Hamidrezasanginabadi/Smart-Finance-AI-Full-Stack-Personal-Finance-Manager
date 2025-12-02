
from fastapi import APIRouter

router = APIRouter(prefix="/categories", tags=["Categories"])

CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Entertainment"]

@router.get("/")
def get_categories():
    return CATEGORIES
