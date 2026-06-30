from sqlalchemy import Column, Integer, String, Float, Text, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from app.database import Base


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    member_id = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    plan_type = Column(String, nullable=False)
    active = Column(Boolean, default=True)
    region = Column(String, nullable=False)
    age = Column(Integer, nullable=False)


class Provider(Base):
    __tablename__ = "providers"

    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    specialty = Column(String, nullable=False)
    network_status = Column(String, nullable=False)
    region = Column(String, nullable=False)


class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(String, unique=True, nullable=False)
    member_id = Column(String, nullable=False)
    provider_id = Column(String, nullable=False)
    procedure_code = Column(String, nullable=False)
    diagnosis_code = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String, default="SUBMITTED")


class PriorAuthRequest(Base):
    __tablename__ = "prior_auth_requests"

    id = Column(Integer, primary_key=True, index=True)
    auth_id = Column(String, unique=True, nullable=False)
    member_id = Column(String, nullable=False)
    provider_id = Column(String, nullable=False)
    procedure_code = Column(String, nullable=False)
    diagnosis_code = Column(String, nullable=False)
    clinical_summary = Column(Text, nullable=False)
    status = Column(String, default="PENDING")


class CaseDecision(Base):
    __tablename__ = "case_decisions"

    id = Column(Integer, primary_key=True, index=True)
    case_type = Column(String, nullable=False)
    case_id = Column(String, nullable=False)
    ai_recommendation = Column(Text)
    eligibility_result = Column(JSON)
    provider_result = Column(JSON)
    priorauth_result = Column(JSON)
    claims_result = Column(JSON)
    fraud_result = Column(JSON)
    final_risk = Column(String)
    human_status = Column(String, default="PENDING_REVIEW")
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(String, nullable=False)
    action = Column(String, nullable=False)
    details = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())