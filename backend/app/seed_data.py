from app.database import Base, engine, SessionLocal
from app.models import Member, Provider

Base.metadata.create_all(bind=engine)

db = SessionLocal()

members = [
    Member(member_id="M001", name="John Miller", plan_type="Commercial PPO", active=True, region="Texas", age=45),
    Member(member_id="M002", name="Sarah Adams", plan_type="Medicare Advantage", active=True, region="Florida", age=68),
    Member(member_id="M003", name="David Lee", plan_type="Commercial HMO", active=False, region="California", age=37),
]

providers = [
    Provider(provider_id="P001", name="Austin Spine Center", specialty="Orthopedics", network_status="IN_NETWORK", region="Texas"),
    Provider(provider_id="P002", name="Florida Imaging Group", specialty="Radiology", network_status="OUT_OF_NETWORK", region="Florida"),
    Provider(provider_id="P003", name="Bay Neuro Clinic", specialty="Neurology", network_status="IN_NETWORK", region="California"),
]

db.add_all(members + providers)
db.commit()
db.close()

print("Seed data inserted.")