from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Human Review MCP Tool Server")

review_tasks = []


class HumanReviewRequest(BaseModel):
    case_id: str
    case_type: str
    risk: str
    summary: str


@app.get("/")
def health():
    return {"status": "ok", "server": "human-review-mcp"}


@app.get("/tools/list")
def list_tools():
    return {"tools": ["create_human_review_task"]}


@app.post("/tools/create_human_review_task")
def create_human_review_task(payload: HumanReviewRequest):
    task = {
        "review_id": len(review_tasks) + 1,
        "case_id": payload.case_id,
        "case_type": payload.case_type,
        "risk": payload.risk,
        "summary": payload.summary,
        "status": "PENDING_HUMAN_REVIEW",
    }

    review_tasks.append(task)

    return {
        "created": True,
        "task": task,
    }