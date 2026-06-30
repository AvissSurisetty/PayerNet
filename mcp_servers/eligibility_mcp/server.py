import os
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)

app = FastAPI(title="Eligibility MCP Tool Server")


class EligibilityRequest(BaseModel):
    member_id: str


@app.get("/")
def health():
    return {"status": "ok", "server": "eligibility-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["verify_member_eligibility"]}


@app.post("/tools/verify_member_eligibility")
def verify_member_eligibility(payload: EligibilityRequest):
    db = SessionLocal()
    row = db.execute(
        text("""
            SELECT member_id, name, plan_type, active, region, age
            FROM members
            WHERE member_id = :member_id
        """),
        {"member_id": payload.member_id},
    ).mappings().first()
    db.close()

    if not row:
        return {
            "status": "NOT_FOUND",
            "eligible": False,
            "reason": "Member does not exist.",
        }

    return {
        "status": "ACTIVE" if row["active"] else "INACTIVE",
        "eligible": bool(row["active"]),
        "member_id": row["member_id"],
        "plan_type": row["plan_type"],
        "region": row["region"],
        "age": row["age"],
    }