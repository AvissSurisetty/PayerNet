from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Prior Authorization MCP Tool Server")


class PriorAuthReviewRequest(BaseModel):
    procedure_code: str
    diagnosis_code: str
    clinical_summary: str
    policy_context: str


@app.get("/")
def health():
    return {"status": "ok", "server": "priorauth-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["review_prior_authorization"]}


@app.post("/tools/review_prior_authorization")
def review_prior_authorization(payload: PriorAuthReviewRequest):
    text = payload.clinical_summary.lower()

    has_conservative_treatment = (
        "physical therapy" in text
        or "pt completed" in text
        or "conservative treatment" in text
    )

    has_red_flags = (
        "neurological deficit" in text
        or "cancer" in text
        or "trauma" in text
        or "loss of bladder" in text
    )

    if payload.procedure_code.upper().startswith("MRI") and has_red_flags:
        recommendation = "APPROVE"
        risk_level = "LOW"
        reason = "Red-flag symptoms justify immediate MRI."
    elif payload.procedure_code.upper().startswith("MRI") and has_conservative_treatment:
        recommendation = "APPROVE"
        risk_level = "LOW"
        reason = "Conservative treatment documentation is present."
    elif payload.procedure_code.upper().startswith("MRI"):
        recommendation = "REQUEST_MORE_INFORMATION"
        risk_level = "MEDIUM"
        reason = "Physical therapy or conservative treatment documentation is missing."
    else:
        recommendation = "MANUAL_REVIEW"
        risk_level = "MEDIUM"
        reason = "Procedure requires manual review."

    return {
        "recommendation": recommendation,
        "risk_level": risk_level,
        "reason": reason,
        "policy_context_used": payload.policy_context[:500],
    }