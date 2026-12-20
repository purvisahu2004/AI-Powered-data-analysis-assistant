from fastapi import FastAPI
from sqlalchemy import text

from app.database.connection import engine
from app.api.history import router as history_router
from app.api.query import router as query_router
app = FastAPI(
    title="Conversational Data Analysis Assistant",
    description="An AI-powered Text-to-SQL and RAG application",
    version="1.0.0"
)
app.include_router(history_router)
app.include_router(query_router)
@app.get("/")
def home():
    return {
        "message": "Conversational Data Analysis Assistant API is running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as error:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(error)
        }

    