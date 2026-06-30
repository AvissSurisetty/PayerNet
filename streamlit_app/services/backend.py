import os
import requests

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://payernet-backend-alb-165994165.us-east-1.elb.amazonaws.com"
)


def get_decisions():
    response = requests.get(f"{BACKEND_URL}/decisions")
    response.raise_for_status()
    return response.json()


def get_audit(case_id: str):
    response = requests.get(f"{BACKEND_URL}/audit/{case_id}")
    response.raise_for_status()
    return response.json()


def submit_prior_auth(payload: dict):
    response = requests.post(f"{BACKEND_URL}/prior-auth", json=payload)
    response.raise_for_status()
    return response.json()


def submit_claim(payload: dict):
    response = requests.post(f"{BACKEND_URL}/claims", json=payload)
    response.raise_for_status()
    return response.json()


def submit_human_decision(payload: dict):
    response = requests.post(f"{BACKEND_URL}/human-decision", json=payload)
    response.raise_for_status()
    return response.json()