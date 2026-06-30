import os
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)

app = FastAPI(title="Provider MCP Tool Server")


class ProviderRequest(BaseModel):
    provider_id: str


@app.get("/")
def health():
    return {"status": "ok", "server": "provider-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["check_provider_network"]}


@app.post("/tools/check_provider_network")
def check_provider_network(payload: ProviderRequest):
    db = SessionLocal()
    row = db.execute(
        text("""
            SELECT provider_id, name, specialty, network_status, region
            FROM providers
            WHERE provider_id = :provider_id
        """),
        {"provider_id": payload.provider_id},
    ).mappings().first()
    db.close()

    if not row:
        return {
            "network_status": "UNKNOWN",
            "allowed": False,
            "reason": "Provider not found.",
        }

    allowed = row["network_status"] == "IN_NETWORK"

    return {
        "provider_id": row["provider_id"],
        "provider_name": row["name"],
        "specialty": row["specialty"],
        "network_status": row["network_status"],
        "region": row["region"],
        "allowed": allowed,
    }