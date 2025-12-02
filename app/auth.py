
from fastapi import APIRouter, Depends
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Auth"])

class Login(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(data: Login):
    return {"token": "fake-jwt-token-for-demo"}
