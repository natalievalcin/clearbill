from fastapi import FastAPI
from app.database import engine
from sqlalchemy import text

app = FastAPI(
    title="ClearBill",
    description="Plain English summaries of every bill in Congress - nonpartisan, AI-powered, and built for everyone.",
    version="0.1.0"
)

@app.get("/")
def read_root():
    return {"message": "ClearBill API is running"}

@app.get("/test-db")
def test_db():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {"database": "connected successfully"}
    
@app.get("/test-config")
def test_config():
    from app.config import settings
    return {
        "database_url": settings.database_url,
        "congress_api_key": bool(settings.congress_api_key),
        "openapi_api_key": bool(settings.openai_api_key)
    }

