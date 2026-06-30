from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(title="Claims MCP Tool Server")


class ClaimAdjudicationRequest(BaseModel):
    claim_id: str
    member_id: str
    provider_id: str
    procedure_code: str
    diagnosis_code: str
    amount: float
    eligibility: Dict[str, Any]
    provider: Dict[str, Any]


@app.get("/")
def health():
    return {"status": "ok", "server": "claims-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["adjudicate_claim"]}


@app.post("/tools/adjudicate_claim")
def adjudicate_claim(payload: ClaimAdjudicationRequest):
    if not payload.eligibility.get("eligible"):
        decision = "DENY"
        risk_level = "LOW"
        reason = "Member is not eligible."
        allowed_amount = 0
    elif not payload.provider.get("allowed"):
        decision = "DENY"
        risk_level = "MEDIUM"
        reason = "Provider is out-of-network."
        allowed_amount = 0
    elif payload.amount > 5000:
        decision = "PEND_FOR_REVIEW"
        risk_level = "HIGH"
        reason = "High-dollar claim requires manual review."
        allowed_amount = payload.amount * 0.7
    else:
        decision = "APPROVE"
        risk_level = "LOW"
        reason = "Claim passed eligibility and network checks."
        allowed_amount = payload.amount * 0.8

    return {
        "claim_id": payload.claim_id,
        "decision": decision,
        "risk_level": risk_level,
        "reason": reason,
        "allowed_amount": round(allowed_amount, 2),
    }