from pydantic import BaseModel
from typing import Optional


class PriorAuthCreate(BaseModel):
    auth_id: str
    member_id: str
    provider_id: str
    procedure_code: str
    diagnosis_code: str
    clinical_summary: str


class ClaimCreate(BaseModel):
    claim_id: str
    member_id: str
    provider_id: str
    procedure_code: str
    diagnosis_code: str
    amount: float


class HumanDecisionCreate(BaseModel):
    case_id: str
    decision: str
    reviewer_name: str
    notes: Optional[str] = None