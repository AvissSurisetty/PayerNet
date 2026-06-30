from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Fraud Waste Abuse MCP Tool Server")


class FraudRequest(BaseModel):
    member_id: str
    provider_id: str
    procedure_code: str
    amount: float = 0


@app.get("/")
def health():
    return {"status": "ok", "server": "fraud-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["detect_fraud_waste_abuse"]}


@app.post("/tools/detect_fraud_waste_abuse")
def detect_fraud_waste_abuse(payload: FraudRequest):
    risk_score = 0
    reasons = []

    if payload.amount and payload.amount > 7000:
        risk_score += 40
        reasons.append("High-dollar claim.")

    if payload.provider_id.endswith("999"):
        risk_score += 50
        reasons.append("Provider has suspicious historical pattern.")

    if payload.procedure_code.upper().startswith("MRI"):
        risk_score += 10
        reasons.append("High-utilization imaging procedure.")

    if risk_score >= 70:
        risk_level = "HIGH"
    elif risk_score >= 30:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons,
    }