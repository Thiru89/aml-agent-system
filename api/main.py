from fastapi import FastAPI
from orchestrator.workflow import app as workflow

api = FastAPI()

@api.get("/")
def health():
    return {"status": "running"}

@api.post("/investigate")
def investigate(payload: dict):
    result = workflow.invoke(payload)
    return result