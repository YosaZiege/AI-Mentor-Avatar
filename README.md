# AI Mentor Avatar

A three-week team project: a Socratic Python programming mentor with a speaking avatar, code editor, progressive hints and evidence-based learning feedback.

## Run

Requires Python 3.11+.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000. Demo mode works without credentials. For real AI responses, export `LLM_API_KEY`, optionally `LLM_BASE_URL` (default https://api.deepseek.com) and `LLM_MODEL` (default deepseek-chat). Never commit keys.

Run `python -m unittest discover -s tests`.

## Scope

Beginner Python, browser speech synthesis, structured mentoring feedback. Optional local Docker evaluation runs three deterministic tests per exercise; see [execution setup and limitations](docs/EXECUTION.md). Student progress is session-local. See docs/ROADMAP.md for team work and isolated execution plans.
