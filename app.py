from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from runner import evaluate
from mentor import EXERCISES, mentor

app = FastAPI(title="AI Mentor Avatar")

class Turn(BaseModel):
    concept: str
    code: str = Field(max_length=12000)
    question: str = Field(default="", max_length=2000)
    attempt: int = Field(default=1, ge=1, le=1000)
    execution: dict | None = None
    history: list[str] = Field(default_factory=list, max_length=12)

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

@app.get("/api/exercises")
def exercises():
    return {k: {"task":v["task"], "starter":v["starter"]} for k,v in EXERCISES.items()}

@app.post("/api/mentor")
async def feedback(turn: Turn):
    if turn.concept not in EXERCISES:
        raise HTTPException(400, "Unknown concept")
    if any(len(item)>2000 for item in turn.history):
        raise HTTPException(400, "History item too long")
    try:
        return await mentor(**turn.model_dump())
    except Exception:
        raise HTTPException(502, "Mentor provider unavailable or invalid response") from None

class Submission(BaseModel):
    concept: str
    code: str = Field(max_length=12000)

@app.post("/api/evaluate")
def check(submission: Submission):
    if submission.concept not in EXERCISES:
        raise HTTPException(400, "Unknown concept")
    try:
        return evaluate(submission.concept, submission.code)
    except RuntimeError:
        raise HTTPException(503, "Docker runner unavailable") from None
