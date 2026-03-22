from fastapi import FastAPI
from app.database import engine, Base
from app.models import Bill
from app.routers import bills

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ClearBill",
    description="Plain English summaries of every bill in Congress - nonpartisan, AI-powered, and built for everyone.",
    version="0.1.0"
)

app.include_router(bills.router)

@app.get("/")
def read_root():
    return {"message": "ClearBill API is running"}

