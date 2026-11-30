from fastapi import FastAPI, HTTPException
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
@app.get("/readings/{meter_id}")
def get_readings(meter_id: str):
    rows = db.execute(
        "SELECT id, meter_id, ts, kw FROM readings WHERE meter_id = ? ORDER BY ts",
        (meter_id,),
    ).fetchall()
    return [
        {"id": r[0], "meter_id": r[1], "ts": r[2], "kw": r[3]}
        for r in rows
    ]


@app.get("/meters/{meter_id}/summary")
def get_summary(meter_id: str):
    count, avg_kw, max_kw = db.execute(
        "SELECT COUNT(*), AVG(kw), MAX(kw) FROM readings WHERE meter_id = ?",
        (meter_id,),
    ).fetchone()
    if count == 0:
        raise HTTPException(status_code=404, detail="Meter not found")
    return {
        "meter_id": meter_id,
        "total_readings": count,
        "average_kw": round(avg_kw, 2),
        "peak_kw": max_kw,
    }
HIGH_USAGE_KW = 5.0


@app.get("/alerts")
def get_alerts(limit_kw: float = HIGH_USAGE_KW):
    rows = db.execute(
        "SELECT id, meter_id, ts, kw FROM readings WHERE kw > ? ORDER BY ts",
        (limit_kw,),
    ).fetchall()
    return {
        "limit_kw": limit_kw,
        "alert_count": len(rows),
        "alerts": [
            {"id": r[0], "meter_id": r[1], "ts": r[2], "kw": r[3]}
            for r in rows
        ],
    }