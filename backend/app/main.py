from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import traceback
from app.database import Base, engine, get_db
from app.models import CaseDecision, AuditLog
from app.schemas import PriorAuthCreate, ClaimCreate, HumanDecisionCreate
from app.orchestrator import PayerNetOrchestrator
from app.config import settings
from app.config import settings

print("=" * 80)
print("ELIGIBILITY:", settings.ELIGIBILITY_MCP_URL)
print("PROVIDER:", settings.PROVIDER_MCP_URL)
print("PRIORAUTH:", settings.PRIORAUTH_MCP_URL)
print("CLAIMS:", settings.CLAIMS_MCP_URL)
print("FRAUD:", settings.FRAUD_MCP_URL)
print("HUMAN:", settings.HUMAN_REVIEW_MCP_URL)
print("=" * 80)


print("=" * 80)
print("BACKEND VERSION: 2026-06-30 BUILD 5",flush=True)
print("=" * 80)

print("Provider:", settings.PROVIDER_MCP_URL,flush=True)
print("Eligibility:", settings.ELIGIBILITY_MCP_URL,flush=True)
print("PriorAuth:", settings.PRIORAUTH_MCP_URL,flush=True)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PayerNet AI",
    description="MCP-Based Autonomous Healthcare Insurance Operations Platform",
    version="1.0.0",
)

orchestrator = PayerNetOrchestrator()


@app.get("/")
def health():
    return {"status": "ok", "service": "PayerNet AI Backend"}


@app.post("/prior-auth")
async def create_prior_auth(payload: PriorAuthCreate, db: Session = Depends(get_db)):
    try:
        return await orchestrator.process_prior_auth(db, payload)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/claims")
async def create_claim(payload: ClaimCreate, db: Session = Depends(get_db)):
    try:
        return await orchestrator.process_claim(db, payload)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/human-decision")
def human_decision(payload: HumanDecisionCreate, db: Session = Depends(get_db)):
    try:
        return orchestrator.submit_human_decision(db, payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/decisions")
def list_decisions(db: Session = Depends(get_db)):
    return db.query(CaseDecision).order_by(CaseDecision.id.desc()).all()


@app.get("/audit/{case_id}")
def get_audit(case_id: str, db: Session = Depends(get_db)):
    return db.query(AuditLog).filter(AuditLog.case_id == case_id).order_by(AuditLog.id.asc()).all()