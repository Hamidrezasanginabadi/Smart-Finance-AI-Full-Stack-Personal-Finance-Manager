
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import transactions, categories, stats, ai
from .auth import router as auth_router

app = FastAPI(title="Smart Finance AI - Full Version")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_router)
app.include_router(transactions.router)
app.include_router(categories.router)
app.include_router(stats.router)
app.include_router(ai.router)

@app.get("/")
def home():
    return {"msg": "Smart Finance AI (Full Version)"}
