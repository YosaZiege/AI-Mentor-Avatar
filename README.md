# AI Mentor Avatar

Local prototype: adaptive Socratic Python mentor, integrated editor and console, speech input/output, persistent learning evidence.

## Run

Python 3.11+ and optional Docker.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker pull python:3.12-alpine
export MENTOR_ENABLE_DOCKER=1
# Optional: export LLM_API_KEY="your-key"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. Without an LLM key, scripted demo hints are used. Optional LLM_BASE_URL and LLM_MODEL configure the OpenAI-compatible provider (defaults DeepSeek). Do not commit credentials.

Run Python executes a script and displays output; Check exercise evaluates deterministic cases; Review execution asks the mentor about the latest server-recorded result for the exact code. Microphone transcription depends on browser support and permission; review before sending. Browser speech services may process audio externally.

SQLite persists anonymous browser-profile evidence in mentor.sqlite3 (override MENTOR_DB). No authentication; local use only. First/latest test score, hints per attempt and unassisted passes are formative proxies, not validated mastery metrics. Test stdout can be spoofed. Docker is opt-in, not a hardened multi-tenant sandbox; never expose this service publicly. No interactive stdin. 

Tests: python -m unittest discover -s tests
