"""Local, persistent formative learning evidence (not a grading system)."""
import sqlite3
import os
import json
from contextlib import closing

def connect():
    db = sqlite3.connect(os.getenv("MENTOR_DB", "mentor.sqlite3"), timeout=10)
    db.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY, student TEXT NOT NULL, concept TEXT NOT NULL,
        kind TEXT NOT NULL, payload TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    return db

def record(student, concept, kind, payload):
    with closing(connect()) as db, db:
        db.execute("INSERT INTO events(student,concept,kind,payload) VALUES(?,?,?,?)",
                   (student, concept, kind, json.dumps(payload)))

def profile(student):
    with closing(connect()) as db:
        rows = db.execute("SELECT concept,kind,payload FROM events WHERE student=? ORDER BY id",
                          (student,)).fetchall()
    skills = {}
    for concept, kind, raw in rows:
        p = json.loads(raw)
        s = skills.setdefault(concept, {"attempts":0,"hints":0,"gaps":[],
            "baseline":None,"latest":None,"independent_passes":0,"last_execution":None})
        if kind == "test":
            s["attempts"] += 1
            score = p["passed"] / p["total"]
            if s["baseline"] is None: s["baseline"] = score
            s["latest"] = score
            if score == 1 and s["hints"] == 0: s["independent_passes"] += 1
        elif kind == "hint":
            s["hints"] += 1
            if p.get("misconception") and p["misconception"] not in s["gaps"]:
                s["gaps"].append(p["misconception"][:200])
            s["gaps"] = s["gaps"][-8:]
        if kind in ("test","run"):
            s["last_execution"] = p
    for s in skills.values():
        s["gain"] = None if s["baseline"] is None else round(s["latest"]-s["baseline"], 3)
        s["hint_dependency"] = round(s["hints"]/max(1,s["attempts"]), 2)
    return skills

def strategy(skill, execution):
    if execution and execution.get("total") and execution.get("passed")==execution["total"]:
        return "reflection"
    if execution and (execution.get("exit_code",0)!=0 or execution.get("passed",1)<execution.get("total",1)):
        return "debugging_question" if skill.get("hints",0)<2 else "targeted_scaffold"
    if skill.get("hints",0)>=2: return "targeted_scaffold"
    return "guiding_question"
