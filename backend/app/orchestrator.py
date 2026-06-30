import httpx
from sqlalchemy.orm import Session

from app.config import settings
from app.models import PriorAuthRequest, Claim, CaseDecision, AuditLog
from app.schemas import PriorAuthCreate, ClaimCreate, HumanDecisionCreate
from app.bedrock_service import BedrockPolicyService


async def call_tool(server_url: str, tool_name: str, payload: dict):
    print(f"\nCALLING {tool_name}")
    print("URL:", server_url)
    print("PAYLOAD:", payload)

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            f"{server_url}/tools/{tool_name}",
            json=payload
        )

        print("STATUS:", response.status_code)
        print("BODY:", response.text)

        response.raise_for_status()

        data = response.json()

        print("PARSED:", data)

        return data


class PayerNetOrchestrator:
    def __init__(self):
        self.policy = BedrockPolicyService()

    def log(self, db: Session, case_id: str, action: str, details: dict):
        db.add(AuditLog(case_id=case_id, action=action, details=details))
        db.commit()

    async def process_prior_auth(self, db: Session, payload: PriorAuthCreate):
        auth = PriorAuthRequest(**payload.model_dump())
        db.add(auth)
        db.commit()
        db.refresh(auth)

        policy_context = self.policy.search_policy(
            f"""
            Check insurance medical policy rules for:
            Procedure: {payload.procedure_code}
            Diagnosis: {payload.diagnosis_code}
            Clinical summary: {payload.clinical_summary}
            """
        )

        eligibility = await call_tool(
            settings.ELIGIBILITY_MCP_URL,
            "verify_member_eligibility",
            {"member_id": payload.member_id},
        )

        provider = await call_tool(
            settings.PROVIDER_MCP_URL,
            "check_provider_network",
            {"provider_id": payload.provider_id},
        )

        priorauth = await call_tool(
            settings.PRIORAUTH_MCP_URL,
            "review_prior_authorization",
            {
                "procedure_code": payload.procedure_code,
                "diagnosis_code": payload.diagnosis_code,
                "clinical_summary": payload.clinical_summary,
                "policy_context": policy_context,
            },
        )

        fraud = await call_tool(
            settings.FRAUD_MCP_URL,
            "detect_fraud_waste_abuse",
            {
                "member_id": payload.member_id,
                "provider_id": payload.provider_id,
                "procedure_code": payload.procedure_code,
                "amount": 0,
            },
        )

        recommendation = (
            f"Eligibility: {eligibility['status']}. "
            f"Provider: {provider['network_status']}. "
            f"Prior auth recommendation: {priorauth['recommendation']}. "
            f"FWA risk: {fraud['risk_level']}."
        )

        final_risk = "HIGH" if fraud["risk_level"] == "HIGH" else priorauth["risk_level"]

        decision = CaseDecision(
            case_type="PRIOR_AUTH",
            case_id=payload.auth_id,
            ai_recommendation=recommendation,
            eligibility_result=eligibility,
            provider_result=provider,
            priorauth_result=priorauth,
            fraud_result=fraud,
            final_risk=final_risk,
        )

        db.add(decision)
        db.commit()
        db.refresh(decision)

        await call_tool(
            settings.HUMAN_REVIEW_MCP_URL,
            "create_human_review_task",
            {
                "case_id": payload.auth_id,
                "case_type": "PRIOR_AUTH",
                "risk": final_risk,
                "summary": recommendation,
            },
        )

        self.log(db, payload.auth_id, "PRIOR_AUTH_PROCESSED", {"recommendation": recommendation})

        return decision

    async def process_claim(self, db: Session, payload: ClaimCreate):
        claim = Claim(**payload.model_dump())
        db.add(claim)
        db.commit()
        db.refresh(claim)

        eligibility = await call_tool(
            settings.ELIGIBILITY_MCP_URL,
            "verify_member_eligibility",
            {"member_id": payload.member_id},
        )

        provider = await call_tool(
            settings.PROVIDER_MCP_URL,
            "check_provider_network",
            {"provider_id": payload.provider_id},
        )

        claims_result = await call_tool(
            settings.CLAIMS_MCP_URL,
            "adjudicate_claim",
            {
                "claim_id": payload.claim_id,
                "member_id": payload.member_id,
                "provider_id": payload.provider_id,
                "procedure_code": payload.procedure_code,
                "diagnosis_code": payload.diagnosis_code,
                "amount": payload.amount,
                "eligibility": eligibility,
                "provider": provider,
            },
        )

        fraud = await call_tool(
            settings.FRAUD_MCP_URL,
            "detect_fraud_waste_abuse",
            {
                "member_id": payload.member_id,
                "provider_id": payload.provider_id,
                "procedure_code": payload.procedure_code,
                "amount": payload.amount,
            },
        )

        final_risk = "HIGH" if fraud["risk_level"] == "HIGH" else claims_result["risk_level"]

        recommendation = (
            f"Claim recommendation: {claims_result['decision']}. "
            f"Reason: {claims_result['reason']}. "
            f"FWA risk: {fraud['risk_level']}."
        )

        decision = CaseDecision(
            case_type="CLAIM",
            case_id=payload.claim_id,
            ai_recommendation=recommendation,
            eligibility_result=eligibility,
            provider_result=provider,
            claims_result=claims_result,
            fraud_result=fraud,
            final_risk=final_risk,
        )

        db.add(decision)
        db.commit()
        db.refresh(decision)

        await call_tool(
            settings.HUMAN_REVIEW_MCP_URL,
            "create_human_review_task",
            {
                "case_id": payload.claim_id,
                "case_type": "CLAIM",
                "risk": final_risk,
                "summary": recommendation,
            },
        )

        self.log(db, payload.claim_id, "CLAIM_PROCESSED", {"recommendation": recommendation})

        return decision

    def submit_human_decision(self, db: Session, payload: HumanDecisionCreate):
        decision = db.query(CaseDecision).filter(CaseDecision.case_id == payload.case_id).first()

        if not decision:
            raise ValueError("Case not found")

        decision.human_status = payload.decision

        self.log(
            db,
            payload.case_id,
            "HUMAN_DECISION_SUBMITTED",
            {
                "reviewer": payload.reviewer_name,
                "decision": payload.decision,
                "notes": payload.notes,
            },
        )

        db.commit()
        db.refresh(decision)
        return decision