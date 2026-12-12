"""Disposable Docker execution for local development only."""
import json
import subprocess
import threading
import uuid
import os

CASES = {
    "loops": ("total", [([1,2,3],6),([],0),([-2,5],3)]),
    "conditions": ("is_even", [(0,True),(3,False),(-4,True)]),
    "lists": ("positives", [([-1,0,2],[2]),([],[]),([3,1],[3,1])]),
}
IMAGE = "python:3.12-alpine"
def run_code(code):
    if os.getenv("MENTOR_ENABLE_DOCKER") != "1":
        raise RuntimeError("Set MENTOR_ENABLE_DOCKER=1 to enable local execution")
    name = "mentor-"+uuid.uuid4().hex
    cmd = ["docker","run","--rm","--name",name,"--pull=never","--network=none",
           "--read-only","--cap-drop=ALL","--security-opt=no-new-privileges",
           "--user=65534:65534","--memory=64m","--memory-swap=64m","--cpus=0.5",
           "--pids-limit=16","--log-driver=none","-i",IMAGE,"python","-I","-B","-"]
    timed_out = threading.Event()
    try:
        with subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) as proc:
            def timeout():
                timed_out.set()
                if proc.poll() is None: proc.kill()
            timer=threading.Timer(5,timeout)
            timer.start()
            try:
                try:
                    proc.stdin.write(code.encode())
                    proc.stdin.close()
                except BrokenPipeError: pass
                output=proc.stdout.read(8193)
                limited=len(output)>8192
                if limited: proc.kill()
                status=proc.wait()
                if status==125: raise RuntimeError("Docker runner unavailable")
                return {"output":output[:8192].decode(errors="replace"),
                        "exit_code":124 if timed_out.is_set() else (1 if limited else status),
                        "timed_out":timed_out.is_set(),"truncated":limited}
            finally: timer.cancel()
    except OSError as exc:
        raise RuntimeError("Docker runner unavailable") from exc
    finally:
        try:
            subprocess.run(["docker","rm","-f",name],stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL,timeout=3)
        except (OSError,subprocess.TimeoutExpired): pass

def evaluate(concept,code):
    name,cases=CASES[concept]
    results=[]
    for value,expected in cases:
        result=run_code(code+"\nimport json as _json\nprint(_json.dumps("+name+"("+repr(value)+")))\n")
        passed=False
        if result["exit_code"]==0:
            try:
                actual=json.loads(result["output"].splitlines()[-1])
                passed=type(actual) is type(expected) and actual==expected
            except (ValueError,IndexError): pass
        results.append({"passed":passed,"message":"Correct" if passed else
                        ("Unexpected result" if result["exit_code"]==0 else result["output"][-500:] or "Execution failed")})
    return {"passed":sum(r["passed"] for r in results),"total":len(cases),"results":results}
