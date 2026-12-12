from pathlib import Path
from hashlib import sha256
from uuid import UUID
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from runner import evaluate, run_code
from mentor import EXERCISES, mentor
from student import profile, record, strategy

app=FastAPI(title="AI Mentor Avatar")
class Submission(BaseModel):
    student: UUID
    concept: str
    code: str=Field(max_length=12000)
class Turn(Submission):
    question: str=Field(default="",max_length=2000)
    history: list[str]=Field(default_factory=list,max_length=12)

def validate(concept):
    if concept not in EXERCISES: raise HTTPException(400,"Unknown concept")
def fingerprint(code):
    return sha256(code.encode()).hexdigest()
@app.get("/")
def home():
    return FileResponse(Path(__file__).parent/"static"/"index.html")
@app.get("/api/exercises")
def exercises():
    return {k:{"task":v["task"],"starter":v["starter"]} for k,v in EXERCISES.items()}
@app.get("/api/students/{student}")
def progress(student: UUID):
    return profile(str(student))
@app.post("/api/mentor")
async def feedback(turn: Turn):
    validate(turn.concept)
    if any(len(x)>2000 for x in turn.history): raise HTTPException(400,"History item too long")
    sid=str(turn.student)
    skill=profile(sid).get(turn.concept,{})
    execution=skill.get("last_execution")
    if execution and execution.get("code_hash")!=fingerprint(turn.code): execution=None
    policy=strategy(skill,execution)
    try:
        result=await mentor(turn.concept,turn.code,turn.question,skill.get("hints",0)+1,
                            turn.history,execution,skill,policy)
    except Exception:
        raise HTTPException(502,"Mentor provider unavailable or invalid response") from None
    record(sid,turn.concept,"hint",{"misconception":result.get("misconception"),"strategy":policy})
    return {**result,"policy":policy,"profile":profile(sid)}
def execute(submission,kind):
    validate(submission.concept)
    try:
        result=evaluate(submission.concept,submission.code) if kind=="test" else run_code(submission.code)
    except RuntimeError as exc:
        raise HTTPException(503,str(exc)) from None
    record(str(submission.student),submission.concept,kind,{**result,"code_hash":fingerprint(submission.code)})
    return {**result,"profile":profile(str(submission.student))}
@app.post("/api/evaluate")
def check(submission: Submission):
    return execute(submission,"test")
@app.post("/api/run")
def run(submission: Submission):
    return execute(submission,"run")
