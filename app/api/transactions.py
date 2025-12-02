
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/transactions", tags=["Transactions"])

class Tx(BaseModel):
    id: int | None = None
    category: str
    amount: float
    ts: int

_fake_db: List[Tx] = []

@router.post("/")
def add_tx(data: Tx):
    data.id = len(_fake_db) + 1
    _fake_db.append(data)
    return {"status": "ok", "added": data}

@router.get("/")
def list_tx():
    return _fake_db
