from fastapi import FastAPI
from sqlalchemy import text

from database import engine

app = FastAPI(title="Airline Check-in System")

@app.get("/health")
def health():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        result.scalar_one()

    return {"status": "ok", "database": "ok"}
