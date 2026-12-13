# AI Mentor Avatar

**An intelligent, interactive Python IDE with a programming mentor that can see, explain and manipulate code — and adapt to what the student actually understands.**

A four-person, three-week project focused on Python and software engineering. The avatar is a voice/text interface to a specialized teaching agent, not the core product. No 3D environments are in scope.

![IDE-centered architecture: implemented foundation and planned intelligence](docs/images/architecture.svg)

## Product vision
- Shared IDE: the mentor reads the current file, selection, cursor, diagnostics and execution results; it can highlight lines, navigate files, display examples, suggest patches and run approved code.
- Conversational teaching: ask questions by text or voice, receive explanations synchronized with editor actions, experiment and explain the reasoning.
- Student intelligence: maintain per-concept mastery estimates, uncertainty, evidence, misconceptions and prerequisite gaps; choose the next teaching activity accordingly.
- Visual explanations: use lightweight class, sequence and system architecture diagrams when they clarify concepts.
- Curriculum: Python, algorithms, OOP, SOLID, design patterns, system design and software engineering. The mentor is not a general-purpose assistant.

## Current versus planned
| Component | Current repository | Target |
| --- | --- | --- |
| IDE | Single textarea, console, manual execution | Monaco editor, file tree, revisions, diagnostics and mentor action protocol |
| Mentor | Structured LLM feedback, rule-based strategies, three starter exercises | Tool-calling teaching agent with concept-aware orchestration |
| Student model | SQLite event history, hints, attempts, first/latest test score | Evidence-weighted mastery per concept, uncertainty and targeted misconception tracking |
| Curriculum | Loops, conditions, lists | Versioned concept graph, rubrics, worked examples and transfer tasks |
| Voice | Browser speech recognition/synthesis, 2D avatar | Transcript-aware dialogue and synchronized actions |
| Data | Local browser UUID, SQLite, client-supplied chat history | Server-owned sessions/messages, code revisions, evidence and tool logs; PostgreSQL target |
| Diagrams | Not implemented | Validated structured diagrams in a dedicated panel |

## How learning works
1. A student asks a question or starts a coding/design task.
2. The frontend supplies the editor revision, relevant code and question or speech transcript.
3. The backend retrieves the concept material, student evidence and recent conversation.
4. The teaching agent selects an explanation or action: highlight, demonstrate, ask, propose a patch, inspect or request execution.
5. A validated action gateway delivers safe editor commands. Edits are reviewable and reversible; execution is isolated.
6. Record actual tool results, independent attempts and reasoning evidence. Update mastery with a deterministic scoring service, then select the next task.

## Intelligence and persistence
The detailed [IDE mentor design](docs/IDE_MENTOR.md) defines the agent tools, speech/text acquisition, knowledge sources, scoring method, database model and data flow. [Proposed PostgreSQL schema](docs/schema.sql) is a design artifact, not an applied migration. Keep SQLite for the local MVP; introduce PostgreSQL for authenticated multi-user sessions. No vector database is required for the first curated curriculum.

## Run the existing prototype
Python 3.11+, optional Docker.

```bash
git clone https://github.com/YosaZiege/AI-Mentor-Avatar.git
cd AI-Mentor-Avatar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Optional local execution
docker pull python:3.12-alpine
export MENTOR_ENABLE_DOCKER=1

# Optional AI mode (scripted demo otherwise)
export LLM_API_KEY="your-key"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. Optional LLM_BASE_URL and LLM_MODEL configure the provider (DeepSeek defaults). Never commit keys. AI mode sends relevant code and conversation to the configured provider. Browser speech services may process audio externally. Local development only: no authentication, no interactive stdin, and Docker is not a hardened public sandbox. Test output can be spoofed. Existing SQLite data is in mentor.sqlite3 (MENTOR_DB override). See [execution limits](docs/EXECUTION.md).

```bash
python -m unittest discover -s tests
```

## Planning documents
- [IDE mentor, student model and data architecture](docs/IDE_MENTOR.md)
- [Proposed relational schema](docs/schema.sql)
- [Three-week roadmap](docs/ROADMAP.md)
- [Architecture image](docs/images/architecture.svg)

Implemented means code exists in the repository, not that runtime tests have been verified. This specification is the next implementation direction.
