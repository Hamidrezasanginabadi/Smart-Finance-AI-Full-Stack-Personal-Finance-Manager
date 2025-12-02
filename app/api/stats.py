
from fastapi import APIRouter

router = APIRouter(prefix="/stats", tags=["Stats"])

@router.get("/monthly")
def monthly():
    return {"month": "December", "spent": 1830.4, "trend": "up"}
