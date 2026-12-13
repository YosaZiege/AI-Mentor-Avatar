# AI Mentor Avatar

**An immersive AI programming academy — learn Python and software engineering through conversation, code and interactive 3D environments.**

A three-week, four-person project to build a specialized programming mentor, not a general-purpose assistant. The mentor should teach students to reason about code, make design decisions, diagnose errors and explain trade-offs rather than simply provide solutions.

![Architecture of the AI Mentor Avatar: current prototype and proposed immersive learning architecture](docs/images/architecture.svg)

## The experience

Imagine entering a warmly lit engineering studio. An animated mentor welcomes you, asks what you want to understand and guides you to an appropriate learning environment. You can speak, type, manipulate meaningful objects and experiment with real Python code. A conventional accessible workspace remains available throughout.

| Learning environment (planned) | What students explore |
| --- | --- |
| Python workshop | Variables, functions, collections, algorithms, exceptions, debugging and tests |
| Object-oriented studio | Objects, class relationships, encapsulation, abstraction, inheritance, polymorphism and composition |
| SOLID refactoring bench | Single responsibility, open/closed, Liskov substitution, interface segregation and dependency inversion |
| Design pattern gallery | Builder, Factory, Strategy, Observer, Adapter and other patterns in realistic Python scenarios |
| System design laboratory | APIs, databases, caching, queues, load balancing, scalability, reliability and architectural trade-offs |
| Software engineering library | Clean code, modularity, testing, architectural styles and practical engineering references |

These are proposed spaces and curriculum tracks, not features already shipped. The current application includes exercises for loops, conditions and lists.

## Core learning loop

1. Choose a concept or ask a programming question.
2. The mentor establishes the context and explains the concept with a concrete example.
3. Explore a visual model or experiment in the Python coding workspace.
4. Run the code or inspect an architectural scenario.
5. The mentor interprets the observed result and asks a focused question or provides an appropriate scaffold.
6. Revise the code or design and explain the reasoning.

Learning should feel like working alongside a knowledgeable engineer. No mandatory quizzes, visible mastery scores, gamified grades or assessment-heavy screens are part of the proposed immersive experience. The existing learning-evidence prototype remains useful internally to inform teaching; its current dashboard is not the target UI.

## Architecture

The diagram above distinguishes the **existing prototype** (solid borders) from **planned components** (dashed borders). The FastAPI backend, Python runner, SQLite evidence model and OpenAI-compatible LLM adapter form the foundation. The planned 3D environment and curriculum layer will reuse these interfaces instead of replacing the application.

- **Frontend:** current HTML/CSS/JS workspace, editor, console, browser speech and 2D avatar. Planned Three.js/WebGL scenes with contextual hotspots, cinematic camera transitions and an accessible reading/coding mode.
- **Mentoring engine:** structured Socratic feedback using the current exercise, code, conversation, execution evidence and student profile. Planned concept-aware explanations and visual actions from a validated allowlist.
- **Execution:** opt-in, local Docker Python runner; run scripts or deterministic exercise tests. The latest execution result is matched to the current code hash. The current mentor reads results, but does not autonomously execute code.
- **Evidence:** SQLite stores attempts, hints, possible misconceptions and test outcomes. These are formative signals, not validated mastery grades.
- **Curriculum:** three starter Python exercises exist today. Broader Python, OOP, SOLID, patterns and system design content, simulations and concept graph are planned.

## Status

| Capability | State |
| --- | --- |
| FastAPI backend, DeepSeek-compatible adapter, scripted demo | Implemented prototype |
| Python editor, console and isolated local execution | Implemented prototype |
| SQLite student evidence and rule-based adaptive strategy | Implemented prototype |
| 2D avatar, browser speech input and output | Implemented prototype |
| Broader programming curriculum and design simulations | Planned |
| Interactive 3D environments and 3D mentor | Planned |
| Hybrid navigation, quality controls and measured performance | Planned |
| Production-grade isolation, authentication and deployment | Planned |

Implementation status describes repository code, not a verified runtime or successful performance test.

## Run locally

Requires Python 3.11+. Docker is optional unless running code.

```bash
git clone https://github.com/YosaZiege/AI-Mentor-Avatar.git
cd AI-Mentor-Avatar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Optional: enable local Python execution
docker pull python:3.12-alpine
export MENTOR_ENABLE_DOCKER=1

# Optional: enable AI responses instead of scripted demo hints
export LLM_API_KEY="your-key"
# export LLM_BASE_URL="https://api.deepseek.com"
# export LLM_MODEL="deepseek-chat"

uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. Never commit API keys. Browser microphone transcription requires support and permission; browser speech services may process audio externally. AI mode sends relevant code and conversation context to the configured provider.

```bash
python -m unittest discover -s tests
```

Local development only: no authentication or interactive stdin; Docker is not a hardened public sandbox. Test output can be spoofed. SQLite persists browser-profile evidence in `mentor.sqlite3` (override `MENTOR_DB`). See [execution limits](docs/EXECUTION.md).

## Design and development

- [Immersive academy — creative and technical specification](docs/IMMERSIVE_ACADEMY.md)
- [Three-week delivery roadmap and team ownership](docs/ROADMAP.md)
- [Architecture illustration (SVG)](docs/images/architecture.svg)

The avatar is the face of the experience. **The core of the project is teaching software engineering through explanations, executable examples and interactive models that make abstract ideas tangible.**
