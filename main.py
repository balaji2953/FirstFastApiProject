from contextlib import asynccontextmanager
from fastapi import FastAPI
from config import get_settings
from app.database import create_tables
from app.auth.router import router as auth_router
from app.apis.router import router as apis_router

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield

app = FastAPI(
    title="OpenSource API Hub",
    lifespan=lifespan,
)

app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(apis_router, prefix="/apis", tags=["APIs"])

@app.get("/health")
def health():
    return {"status": "ok"}
