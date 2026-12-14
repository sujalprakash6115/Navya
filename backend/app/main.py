from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database import connect_to_mongo, close_mongo_connection
from app.routes.products import router as products_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    yield
    await close_mongo_connection()


app = FastAPI(
    title="NAVYA API",
    description=(
        "Backend API for NAVYA — A New Way to Style.\n\n"
        "This service exposes the product catalogue and related resources. "
        "The Products resource is fully implemented with validation and persistence."
    ),
    version="0.2.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", tags=["Health"])
async def health_check():
    return {
        "status": "ok",
        "application": "NAVYA API",
        "version": "0.2.0",
    }


app.include_router(products_router, prefix="/api")
