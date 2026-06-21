from fastapi import FastAPI
from sqlalchemy import text
from fastapi.middleware.cors import CORSMiddleware
from app.api.incidents import router as incident_router
from app.db.database import engine

from app.api.intelligence import router as intelligence_router

from app.api.dispatch import (
    router as dispatch_router
)

app = FastAPI(
    title="Traffic Command Center",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)

app.include_router(
    incident_router
)

app.include_router(
    intelligence_router
)

app.include_router(
    dispatch_router
)

@app.get("/")
def root():

    return {
        "message": "Traffic Command Center API Running"
    }


@app.get("/health")
def health_check():

    try:

        with engine.connect() as conn:

            conn.execute(
                text("SELECT 1")
            )

        return {
            "database": "connected",
            "result": 1
        }

    except Exception as e:

        return {
            "database": "failed",
            "error": str(e)
        }