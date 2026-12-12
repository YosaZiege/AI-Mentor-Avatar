"""Run each exercise test in a disposable Docker container (local development only)."""
import json
import subprocess
import uuid

CASES = {
    "loops": ("total", [([1, 2, 3], 6), ([], 0), ([-2, 5], 3)]),
    "conditions": ("is_even", [(0, True), (3, False), (-4, True)]),
    "lists": ("positives", [([-1, 0, 2], [2]), ([], []), ([3, 1], [3, 1])]),
}
IMAGE = "python:3.12-alpine"

def evaluate(concept, code):
    name, cases = CASES[concept]
    results = []
    for value, expected in cases:
        container = "mentor-" + uuid.uuid4().hex
        script = code + "\nimport json as _json\nprint(_json.dumps(" + name + "(" + repr(value) + ")))\n"
        cmd = ["docker", "run", "--rm", "--name", container, "--pull=never",
               "--network=none", "--read-only", "--cap-drop=ALL",
               "--security-opt=no-new-privileges", "--user=65534:65534",
               "--memory=64m", "--memory-swap=64m", "--cpus=0.5", "--pids-limit=16",
               "--log-driver=none", "-i", IMAGE, "python", "-I", "-B", "-"]
        try:
            # Limit captured bytes by reading only a bounded prefix.
            with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT) as proc:
                import threading
                timer = threading.Timer(5, lambda: proc.kill() if proc.poll() is None else None)
                timer.start()
                try:
                    proc.stdin.write(script.encode())
                    proc.stdin.close()
                    output = proc.stdout.read(8193)
                    if len(output) > 8192:
                        proc.kill()
                        results.append({"passed": False, "message": "Output limit exceeded"})
                        continue
                    status = proc.wait()
                    if status == 125:
                        raise RuntimeError("Docker runner unavailable")
                    if status != 0:
                        results.append({"passed": False, "message": "Execution failed or timed out: " + output.decode(errors="replace")[-500:]})
                        continue
                    try:
                        actual = json.loads(output.decode().splitlines()[-1])
                        passed = type(actual) is type(expected) and actual == expected
                    except (ValueError, IndexError):
                        passed = False
                    results.append({"passed": passed, "message": "Correct" if passed else "Unexpected result"})
                finally:
                    timer.cancel()
        except FileNotFoundError:
            raise RuntimeError("Docker is not installed") from None
        finally:
            try:
                subprocess.run(["docker", "rm", "-f", container], stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, timeout=3)
            except (OSError, subprocess.TimeoutExpired):
                pass
    return {"passed": sum(r["passed"] for r in results), "total": len(cases), "results": results}
