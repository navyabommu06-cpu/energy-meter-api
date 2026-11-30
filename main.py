from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

db = sqlite3.connect("readings.db", check_same_thread=False)
db.execute("""
    CREATE TABLE IF NOT EXISTS readings (
        id INTEGER PRIMARY KEY,
        meter_id TEXT,
        ts TEXT,
        kw REAL
    )
""")


class Reading(BaseModel):
    meter_id: str
    ts: str
    kw: float


@app.post("/readings")
def add_reading(r: Reading):
    db.execute(
        "INSERT INTO readings (meter_id, ts, kw) VALUES (?, ?, ?)",
        (r.meter_id, r.ts, r.kw),
    )
    db.commit()
    return {"status": "saved"}