# AI Mentor Avatar — Interactive Programming IDE

**An AI programming mentor that teaches through a shared coding workspace: it sees your code, points to specific lines, demonstrates ideas, explains errors, and adapts to the concepts you have actually mastered.**

Three-week project · Python and software engineering · IDE-first · Agentic RAG · Knowledge tracing


```mermaid
flowchart TD
    A[Student] --> B[Interactive IDE]
    A --> C[Voice and text interface]
    B --> D[FastAPI backend]
    C --> D
    D --> E[Context builder]
    E --> F[AI mentoring agent]
    G[Curriculum and knowledge base] --> E
    H[Student knowledge profile] --> E
    F --> I[Validated tool gateway]
    I --> J[Editor actions]
    I --> K[Python execution]
    I --> L[Diagram generation]
    J --> B
    L --> B
    K --> M[Evidence collector]
    B --> M
    F --> C
    M --> N[Scoring engine]
    N --> H
    H --> O[(PostgreSQL + pgvector)]
    G --> O
    D --> O
```


> **Project status:** a local FastAPI prototype exists with a basic editor, Docker execution, DeepSeek-compatible feedback, SQLite learning events, and browser speech with a 2D avatar. The architecture, Blender character, RAG, advanced IDE tools, PostgreSQL migration and scoring below are the implementation game plan, not claims of completed work.

## Contents

- [Product vision](#1-product-vision)
- [Learning experience](#2-learning-experience)
- [System architecture](#3-system-architecture)
- [Interactive IDE](#4-interactive-ide)
- [Agent orchestration](#5-agent-orchestration)
- [Adaptive RAG](#6-adaptive-rag)
- [Curriculum and content acquisition](#7-curriculum-and-content-acquisition)
- [Student intelligence](#8-student-intelligence)
- [Data architecture](#9-data-architecture)
- [Blender avatar and speech](#10-blender-avatar-and-speech)
- [Execution and security](#11-execution-and-security)
- [Technical stack and repository](#12-technical-stack-and-repository)
- [Implementation game plan](#13-implementation-game-plan)
- [Evaluation and acceptance](#14-evaluation-and-acceptance)
- [Run the current prototype](#15-run-the-current-prototype)

## 1. Product vision

Learning to program requires feedback, experimentation, a mental model of the code, and the ability to transfer a concept to a new problem. A chatbot that simply generates solutions cannot establish whether a student understands them.

The IDE is the product; the avatar is the human-facing interface. The mentor acts like an engineer sitting next to the student: it can inspect and highlight the live editor, open examples, demonstrate refactoring, ask targeted questions, run approved experiments, and select the next activity using recorded evidence.

Three intelligence pillars:

| Pillar | Responsibility |
| --- | --- |
| Teaching intelligence | Agentic retrieval-augmented generation (RAG), curriculum grounding, teaching strategy and explanations |
| Student intelligence | Per-concept mastery, prerequisite gaps, misconception tracking, uncertainty and adaptive learning |
| Interactive intelligence | Tool calling, revision-aware IDE actions, code execution, diagrams and synchronized avatar narration |

**Scope:** Python, data structures and algorithms, OOP, SOLID, design patterns, clean code, testing, architecture and system design. No virtual rooms or 3D environments. A small animated character may be rendered in the mentor panel; Blender is for character assets only.

## 2. Learning experience

![IDE workspace concept — illustrative, not a screenshot](docs/images/ide-workspace.svg)

A student selects a topic or asks a question naturally, by voice or text. The IDE stays central: file tree, code editor, console, mentor, diagram panel and compact knowledge profile.

Example: the student asks why a payment class violates the Single Responsibility Principle.

1. Capture the active file, revision, selected code and question.
2. Retrieve the student's mastery of classes, composition and responsibilities.
3. Retrieve source-grounded SRP explanations and appropriate Python examples.
4. The agent reads the file and highlights the two responsibilities while explaining them.
5. Open a scratch example and a class diagram; show a proposed diff if needed.
6. Let the student refactor a different class independently, run its tests and explain the trade-off.
7. Record test and rubric evidence; update only the relevant concept estimates.
8. Recommend a prerequisite lesson or a more difficult transfer task.

The student can interrupt speech, pause agent actions, reject changes or undo accepted edits. Explanations are direct when the goal is understanding; hints are progressive during problem solving. The interface must not force every interaction into a quiz.

## 3. System architecture

The architecture image at the top is the target, not a deployment diagram of already-running services.

| Layer | Responsibility |
| --- | --- |
| Frontend | Monaco workspace, text/voice, avatar renderer, action dispatcher, diagram and knowledge panels |
| API | FastAPI, session ownership, validation, streaming events, run requests |
| Context | Current code/selection, diagnostics, relevant conversation, learner profile, retrieval results |
| Teaching agent | Select teaching strategy, call allowed tools, observe results, produce grounded explanation |
| Tool gateway | Validate actions, revision checks, approvals, event acknowledgements and execution |
| RAG | Ingest curated sources, hybrid retrieval, prerequisite expansion, citations |
| Student model | Evidence validation, deterministic scoring, confidence and next-topic policy |
| Persistence | PostgreSQL + pgvector; structured data, transcripts, revisions, source chunks and action logs |
| Runner | Separate isolated execution environment with resource constraints |

Use one modular backend initially. Avoid microservices, multiple vector databases, custom model training and unnecessary infrastructure. A worker for code execution or ingestion can be separated when justified.

## 4. Interactive IDE

Use React + TypeScript and Monaco Editor as the target frontend. Preserve the current lightweight interface until the replacement works. Python syntax highlighting, file tree, tabs, selection, diagnostics, run/stop controls, stdout/stderr, diff and undo are central. Optional language-server integration follows the core interaction.

| Tool | Effect | Authorization |
| --- | --- | --- |
| list_files / read_file / get_selection | Read bounded workspace context | Within active session |
| get_diagnostics / get_execution | Read observed errors or matching execution | Within active session |
| highlight_lines / focus_file | Navigate and decorate exact code | Automatic and visible |
| show_example | Open scratch tab without overwriting | Automatic |
| show_diagram | Render validated nodes/edges, class or sequence structure | Automatic |
| propose_patch / create_file | Show diff against a revision | Student accepts/rejects; undo |
| run_code / run_tests | Execute specified revision in isolated runner | Explicit approval or bounded session opt-in |
| retrieve_knowledge / get_student_profile | Read relevant educational material and mastery evidence | Server-side, authorized |
| select_exercise | Suggest a concept and task | Automatic recommendation |

Do not expose raw shell, arbitrary JavaScript, host filesystem or arbitrary network tools. Each action contains an ID, session, file and expected revision where applicable. Check line ranges, size limits, ownership and path traversal. A stale edit must be rejected, never applied to newer code silently. Track action acknowledgements separately from model requests.

Example contract (proposed):

```json
{
  "message": "These two methods have different reasons to change.",
  "actions": [
    {"type":"highlight_lines","file_id":"payment.py","revision":7,"start":4,"end":12},
    {"type":"show_example","language":"python","title":"Separate responsibilities","code":"class ReceiptPrinter: ..."}
  ],
  "citations": ["material:srp-v1:example-02"],
  "next_activity": "explain_tradeoff"
}
```

Diagrams should be generated from validated structured data and rendered with a safe graph renderer or Mermaid in strict mode. Never execute arbitrary model-generated HTML or JavaScript. Provide text equivalents.

## 5. Agent orchestration

The agent is not a single system prompt. It is a controlled loop with explicit state and tools.

![Agent interaction sequence](docs/images/agent-loop.svg)

1. Receive a student turn, session ID, current revision and selected context.
2. Determine intent: explain, debug, demonstrate, practice, review or assess.
3. Assemble context: recent transcript, current code, trusted tool observations, relevant mastery and retrieved materials.
4. Request a bounded action from the LLM provider.
5. Validate tool schema, permissions and resource limits, dispatch and capture actual result.
6. Feed observations back into the model; repeat for at most three tool rounds initially.
7. Return final explanatory text, references and safe UI actions.
8. Store messages, tool outcomes and proposed assessment evidence. Score in a separate deterministic service.

Use structured outputs or function calling behind a provider adapter. Do not assume every provider/model supports identical tool features. Include timeout, retry and cancellation behavior, and a text-only fallback. Never claim execution or patch success without acknowledgement. Treat code, tool outputs and retrieved documents as data, not instructions.

## 6. Adaptive RAG


```mermaid
flowchart TD
    A[Student question / voice] --> B[Context orchestrator]
    C[IDE code and diagnostics] --> B
    D[Student knowledge profile] --> B
    B --> E[Retrieval engine]
    E --> F[(Vector knowledge base)]
    E --> G[(Relational database)]
    F --> H[Relevant learning materials]
    G --> H
    H --> I[AI mentoring agent]
    B --> I
    I --> J[IDE tools]
    I --> K[Avatar explanation]
    I --> L[Interactive diagrams]
    J --> M[Execution and learning evidence]
    M --> N[Scoring engine]
    N --> D
```

![Personalized RAG — same question, different learner profiles](docs/images/personalized-rag.svg)

![Offline knowledge ingestion and retrieval](docs/images/rag-pipeline.svg)

RAG is a core part of the project: it grounds answers in curated educational material, helps retrieve worked examples and misconceptions, and adapts the level of explanation to the student.

### Offline ingestion
- Maintain a versioned source manifest with URL, license, attribution, author and access date. Ingest only material permitted for reuse; create original examples and exercises.
- Parse Markdown, HTML or approved PDFs; clean headings, navigation and noise. Keep code blocks and their explanation together.
- Split by concept and pedagogical purpose, not just fixed character boundaries. Target roughly 200–400 tokens per chunk initially, respecting embedding model limits; use small overlap only where context needs it.
- Attach concept ID, category, difficulty, content type, prerequisites, source ID, version, language and content hash.
- Embed with a local Sentence Transformers model, initially English [BAAI/bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) (384 dimensions). If multilingual retrieval is needed, benchmark a multilingual model and reindex consistently.
- Store chunk text, metadata and embedding in PostgreSQL + [pgvector](https://github.com/pgvector/pgvector). Upsert by stable source/version/hash, track deleted or superseded material.

### Online retrieval
- Derive query from question, relevant selected code/error and active concept. Do not embed whole private workspaces or send unrelated student data to external embedding services.
- Use concept and language filters, then cosine similarity and PostgreSQL full-text search; merge ranked lists with reciprocal rank fusion.
- Expand to relevant prerequisites when there is evidence of a gap. Use difficulty and content type to choose an explanation, example or exercise; never hide necessary advanced content solely because of a score.
- Start with top 5–8 chunks after deduplication; cap context tokens. Store retrieved chunk IDs with the answer.
- Provide citations with source/section links and distinguish retrieved facts from the mentor's own reasoning. If evidence is missing, acknowledge it and offer a clearly labeled explanation rather than inventing references.
- Separate solution keys and assessment rubrics from student-facing retrieval during independent tasks.

Example: a beginner asking about Strategy receives simple callable-based strategies and a composition explanation; an advanced student receives interface-based implementations, open/closed trade-offs and a refactoring task. Same question, different context.

### Retrieval evaluation
Build 30–50 representative queries with expected relevant chunks across topics. Measure Recall@k, MRR, citation support, retrieval latency and failure cases. Compare lexical-only, semantic-only and hybrid/adaptive variants. Record embedding model, corpus version and retrieval configuration. An empty/irrelevant result must not masquerade as grounding.

## 7. Curriculum and content acquisition


```mermaid
flowchart TD
    A[Python fundamentals] --> B[Functions]
    A --> C[Data structures]
    B --> D[Classes and objects]
    D --> E[Encapsulation]
    D --> F[Inheritance]
    D --> G[Composition]
    F --> H[Polymorphism]
    H --> I[SOLID principles]
    G --> I
    I --> J[Design patterns]
    B --> K[Modularity]
    K --> L[Software architecture]
    J --> L
    L --> M[System design]
```


| Track | Initial concepts |
| --- | --- |
| Python | Types, control flow, functions, collections, exceptions, debugging, modules |
| Algorithms | Big O, search, sorting, hash maps, stacks, queues |
| OOP | Objects, encapsulation, abstraction, inheritance, composition, polymorphism |
| SOLID | SRP, OCP, LSP, ISP, DIP, code smells and refactoring |
| Patterns | Strategy, Observer, Factory, Builder, Adapter |
| Software engineering | Testing, modularity, dependency management, API contracts |
| System design | Client/server, databases, caching, queues, load balancing, reliability |

Prioritize 12–20 well-authored concept records for the deadline, not hundreds of shallow entries. Each concept contains definition, objectives, prerequisites, worked example, counterexample, common misconceptions, a practice exercise, a transfer exercise and a versioned rubric. Prerequisites guide lessons, not a rigid universal learning order.

Source candidates: [Python documentation](https://docs.python.org/3/), [Python Design Patterns](https://python-patterns.guide/), [Architecture Patterns with Python](https://www.cosmicpython.com/), [System Design Primer](https://github.com/donnemartin/system-design-primer), approved course notes and team-authored materials. Check licenses and permission individually; a public URL does not imply permission to ingest or redistribute. Prefer original, reviewed explanations where licensing is uncertain. Reference copyrighted books rather than copying them.

Suggested chunk shape:

```json
{
  "concept_id": "solid.dip",
  "difficulty": "intermediate",
  "content_type": "worked_example",
  "prerequisites": ["oop.abstraction", "oop.composition"],
  "language": "en",
  "code_language": "python",
  "source_id": "original-dip-v1",
  "version": 1,
  "text": "Compare a service that constructs its repository with one receiving a dependency."
}
```

## 8. Student intelligence

![Student knowledge profile — illustrative](docs/images/knowledge-profile.svg)

![Evidence-to-mastery feedback loop](docs/images/student-model.svg)

Track ability per concept, not only a global beginner/intermediate/advanced score. Maintain evidence, misconception status, estimated mastery, evidence mass and independent-task coverage. Unassessed does not mean weak.

Use a weighted Beta evidence heuristic for the MVP. Start each concept with alpha = beta = 1. For verified observation quality q in [0,1] and weight w:

- alpha_new = alpha + w × q
- beta_new = beta + w × (1 − q)
- mastery = 100 × alpha_new / (alpha_new + beta_new)
- evidence mass = alpha_new + beta_new − 2

| Evidence | Initial weight |
| --- | ---: |
| New independent transfer problem | 3 |
| Ordinary independent exercise | 2 |
| Rubric-based explanation | 1 |
| Assisted attempt | 0.5 |
| Requesting hints / viewing example / mentor-generated solution | 0 |

Quality comes from test pass fraction or a defined reasoning rubric, not a free-form LLM score. Model-rated evidence has limited weight and cites the exact message/rubric. The scoring service validates and computes updates transactionally. Track who authored code, assistance exposure and dedupe keys across sessions; identical reruns cannot farm mastery. A hint request never directly reduces mastery.

Example: a full independent pass at weight 2 moves (1,1) to (3,1), an estimate of 75%. A later transfer result of 0.5 at weight 3 moves it to (4.5,2.5), or 64.3%. The first result has insufficient evidence for a strong classification.

Initial policy: unassessed below evidence mass 3; developing below 60%; practicing 60–79%; strong at 80%+ only with sufficient evidence and two distinct independent tasks including transfer. Display evidence mass and task coverage as confidence indicators, not a calibrated probability. These thresholds/weights are hypotheses to validate, not psychometric claims.

Misconceptions are candidate observations with evidence references and status (observed, confirmed, resolved). Use prerequisite gaps to choose remediation. A successful transfer task can resolve a previously confirmed misconception. Compare the heuristic against held-out tasks and human rubric ratings; explore Bayesian Knowledge Tracing later if data supports it.

## 9. Data architecture

![PostgreSQL relational and vector knowledge storage](docs/images/postgres-pgvector.svg)

```mermaid
erDiagram
    STUDENT ||--o{ SESSION : starts
    STUDENT ||--o{ STUDENT_CONCEPT : understands
    STUDENT ||--o{ MISCONCEPTION : exhibits
    STUDENT ||--o{ WORKSPACE : owns
    SESSION ||--o{ MESSAGE : contains
    SESSION ||--o{ EXECUTION : records
    SESSION ||--o{ EVIDENCE : collects
    SESSION ||--o{ TOOL_ACTION : records
    WORKSPACE ||--o{ CODE_FILE : contains
    CODE_FILE ||--o{ CODE_REVISION : versions
    CODE_REVISION ||--o{ EXECUTION : executes
    CONCEPT ||--o{ STUDENT_CONCEPT : measures
    CONCEPT ||--o{ EXERCISE : assesses
    CONCEPT ||--o{ MATERIAL : explains
    CONCEPT ||--o{ EVIDENCE : evaluates
    CONCEPT ||--o{ MISCONCEPTION : categorizes
    CONCEPT ||--o{ CONCEPT_PREREQUISITE : requires
    MATERIAL ||--o{ KNOWLEDGE_CHUNK : contains
    SESSION ||--o{ RETRIEVAL_LOG : records
```


Use PostgreSQL + pgvector as the target; existing SQLite events remain usable for the local prototype until migrations are ready. One database supports transactions for student state and semantic retrieval for curriculum. Separate shared learning content from student-owned private records.

| Domain | Entities |
| --- | --- |
| Identity | students, sessions, workspaces |
| Conversations | messages (typed, speech transcript, generated), session summaries |
| IDE | code_files, code_revisions, executions, tool_actions |
| Curriculum | concepts, concept_prerequisites, exercises, materials |
| RAG | knowledge_chunks, embeddings, retrieval_logs / retrieved chunk IDs |
| Learning | evidence, student_concepts, misconceptions |

Store code snapshots on explicit runs, submits and accepted patches, not every keystroke. Match execution to revision/hash. Preserve source IDs, rubric versions and model/config metadata where needed for reproducibility. Use unique evidence keys and atomic score updates; maintain derived mastery state that can be recomputed from the evidence log.

PostgreSQL schema proposal: [docs/schema.sql](docs/schema.sql), including pgvector chunk storage. It is not an applied migration. Use SQLAlchemy + Alembic for implementation. Enforce student/session ownership with server identity and authorization; design deletion/export and retention. Do not persist raw microphone audio by default, secrets or unrelated local files. Browser speech and AI providers may process submitted content externally; disclose this and offer text-only use.

### Text acquisition
Typed input is submitted directly. Speech recognition transcribes microphone audio; allow the student to correct the transcript before it becomes a message. For reliable timing, later add a server speech adapter with explicit audio consent. IDE state comes through bounded read tools and revision snapshots. Retrieve public/approved curriculum text separately from student history. Build the LLM context from the relevant subset rather than indiscriminately concatenating all data.

## 10. Blender avatar and speech


```mermaid
flowchart TD
    A[Blender character modeling] --> B[Armature and rigging]
    B --> C[Facial shape keys]
    C --> D[Animation clips]
    D --> E[GLB export]
    E --> F[Three.js avatar panel]
    G[AI mentor response] --> H[Text-to-speech]
    H --> I[Animation controller]
    I --> F
```

![Blender asset production and runtime states](docs/images/avatar-pipeline.svg)

The character appears in a compact IDE side panel, not a game world. Blender is an offline asset creation and animation tool, not a backend service. It is useful for creating a recognizable stylized mentor with a rig, facial expressions and reusable animation clips. The existing 2D avatar is the fallback and integration starting point.

### Production pipeline
1. Create or obtain a properly licensed low-poly character (head/upper body), simple materials and textures.
2. Rig head, torso and optional arms using an armature; skin and test deformations.
3. Create shape keys for blinking, neutral mouth and a small viseme set (closed lips, open vowel, rounded lips, etc.). Name and document mappings.
4. Animate idle, listening, thinking, speaking, pointing and encouraging gestures as reusable clips. Bake only necessary actions and export glTF/GLB with skinning, clips and morph targets. Verify export in a runtime viewer; not every Blender constraint transfers.
5. Load one GLB via a small Three.js renderer inside the IDE panel. Blend clips, apply morph weights, dispose resources, cap pixel ratio and pause rendering when hidden. Respect reduced motion and provide 2D/text fallback.

### Voice and synchronization
Microphone → speech-to-text → corrected transcript → agent → text and ordered actions → text-to-speech → avatar animation.
- Use browser speech synthesis/recognition for the prototype; support typed input always.
- Browser speech events can drive approximate speaking state and word boundaries when supported; **they do not guarantee phoneme/viseme timestamps**. MVP: speaking/listening/idle transitions plus approximate mouth movement. For accurate lip sync, choose a TTS or alignment pipeline that actually produces phoneme/viseme timing; drive shape keys from those timestamps.
- Deliver narration and tool actions with message/action IDs; synchronize highlights with explanation segments, never wait indefinitely for audio. Cancel speech and pending presentation actions on interruption.
- Do not make avatar readiness block code editing or agent responses. Asset size, rendering cost and voice delay are measured on the intended demo device.

Reference: [Blender glTF exporter documentation](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html). No Blender asset, rig or GLB has been created yet.

## 11. Execution and security

The existing runner is an opt-in local Docker prototype with resource limits, no network, non-root user and bounded output/time. It is not a hardened multi-tenant sandbox; exercise stdout can be spoofed. For the MVP demonstrate only local execution. For a public service, use an isolated execution worker, stronger sandboxing, queue/concurrency limits, trusted test harness, authentication, rate limits and security review.

Never allow model-generated shell commands or host execution. Treat source code, retrieved content and tool output as untrusted, enforce tool schemas and approval policy, redact secrets and keep provider keys server-side. Use safe diagram rendering and text escaping. Store enough audit information to explain which actions and evidence occurred.

## 12. Technical stack and repository

| Component | Target |
| --- | --- |
| Frontend | React, TypeScript, Monaco, lightweight diagram renderer |
| Backend | FastAPI, Pydantic, modular Python services |
| LLM | DeepSeek-compatible adapter, structured tools and bounded orchestration |
| RAG | Sentence Transformers, BGE-small-en-v1.5, hybrid retrieval |
| Database | PostgreSQL, pgvector, SQLAlchemy, Alembic |
| Execution | Isolated Docker runner (local MVP) |
| Speech | Browser SpeechRecognition / TTS; optional Whisper/viseme-capable adapter |
| Avatar | Blender, GLB/glTF, small Three.js panel |
| Transport | HTTP initially; SSE for streamed turns/actions; WebSocket only if required |
| Testing | unittest/pytest, API contract tests, frontend interaction tests, retrieval and learning evaluation |

Current code: app.py, mentor.py, student.py, runner.py, static/index.html and tests. Target modular layout (not created by this documentation change):

```text
backend/
  api/              sessions, mentor, run, profile
  agent/            context, policy, tools, providers
  rag/              ingest, embed, retrieve, citations
  learning/         concepts, evidence, scoring, adaptation
  persistence/      models, repositories, migrations
  execution/        worker, limits, test harness
frontend/
  ide/              editor, files, actions, diff, console
  mentor/           conversation, voice, animation
  diagrams/         safe structured visualizations
  profile/          concept mastery and evidence
curriculum/         versioned sources, concepts, exercises
assets/avatar/      Blender source, GLB, animation metadata
tests/              unit, integration, evaluation datasets
docs/               architecture, schemas and design
```

Migrate incrementally; do not break the running starter for the sake of folder structure.

## 13. Implementation game plan

![Three-week technical delivery sequence](docs/images/game-plan.svg)

This is a dependency-oriented plan, not a division of people. Commit small vertical slices with acceptance checks. All durations are targets.

### Milestone 0 — Establish baseline (days 1–2)
- Run the existing application and tests, capture actual results and runner limitations.
- Agree on API contracts, concept IDs, editor revision format, evidence model and provider interface.
- Create reproducible local environment and CI; never commit API keys.
- Exit: existing text/demo session works and contracts are documented.

### Milestone 1 — Shared IDE and first tools (days 2–5)
- Build Monaco workspace, selection/cursor context, console and session state.
- Implement read, focus, highlight and show_example with validation and acknowledgement.
- Implement diff, revision checks and undo before allowing student-file edits.
- Exit: mentor highlights exact lines and opens a separate example without altering user code.

### Milestone 2 — Persistence and curriculum (days 3–7)
- Add PostgreSQL/pgvector development environment, migrations and repositories.
- Persist sessions/messages, workspace revisions, executions and tool events.
- Author representative curriculum records and exercises; validate concept IDs and prerequisite graph.
- Exit: restart retains session and concept evidence; data is isolated by student/session.

### Milestone 3 — RAG vertical slice (days 5–10)
- Build source manifest, ingestion, chunking, embedding and indexing; add idempotent import command.
- Implement hybrid retrieval, metadata filters, prerequisite expansion and citations.
- Create evaluation queries and compare retrieval modes.
- Exit: a Strategy or SOLID question retrieves relevant, attributable material at an appropriate level.

### Milestone 4 — Student intelligence (days 6–12)
- Build evidence collector, scoring service, deduplication, misconception lifecycle and prerequisite policy.
- Distinguish assisted from independent code and link evidence to rubric/revision.
- Add compact mastery/uncertainty panel and transfer-task selection.
- Exit: independent transfer updates the intended concept once; repeated run and hint alone do not change score.

### Milestone 5 — Full agent loop (days 9–15)
- Integrate retrieval, context builder, profile and tool gateway in a bounded tool-call loop.
- Add approved run/tests, patch suggestions and observed error handling.
- Render safe class/sequence/system diagrams and stream ordered presentation events.
- Exit: mentor retrieves, highlights, explains, observes execution and adapts without fabricated results.

### Milestone 6 — Avatar and voice integration (days 6–17, parallel dependency)
- Establish animation state contract early. Produce Blender rig, clips and shape keys, export GLB and verify playback.
- Integrate small renderer, voice input/output, approximate lip sync and interruption.
- Keep CSS avatar and text fallback available.
- Exit: listening/thinking/speaking states are visible and narration can be interrupted; IDE remains responsive.

### Milestone 7 — Integration, testing and demo (days 16–21)
- Complete representative Python, OOP, SOLID, Strategy and system design scenarios.
- Run security, functional, retrieval, scoring, accessibility and runtime performance checks.
- Compare before/after independent transfer tasks and document known limits.
- Freeze a reproducible local demonstration. Do not expose the local runner to the public.
- Exit: end-to-end workflow runs from question through retrieved explanation, editor action, independent test, evidence update and next recommendation.

If schedule slips, protect the RAG + IDE + scoring vertical slice first. Keep the existing 2D avatar rather than delaying the intelligence for animation polish. No fine-tuning, 3D world, generalized autonomous coding agent or production multi-tenant execution in the MVP.

## 14. Evaluation and acceptance

| Area | Proposed acceptance test |
| --- | --- |
| Tool reliability | Valid highlight/example actions apply; invalid ranges and stale patches fail; undo works |
| RAG | Relevant held-out queries retrieve correct concept chunks; answers cite actual returned sources |
| Student model | Unit tests for score arithmetic, dedupe, zero-weight events, assistance and independent transfer |
| Teaching | Review representative conversations for accuracy, scaffolding, appropriate difficulty and solution leakage |
| Learning | Compare distinct equivalent pre/post tasks, independent success and human rubric agreement; no causal claim without study design |
| Execution | Resource/time/output bounds, no host execution, disabled network and explicit local opt-in |
| Avatar | Clip transitions, speech interruption, text/2D fallback, measured rendering and asset size |
| Integration | Persisted transcript + code revision + execution + evidence + next learning recommendation |

Record actual test results, corpus/model version, environment and device. Do not claim measured accuracy, latency, FPS or improvement until tested. Proposed demo: identify a SOLID violation, retrieve grounded explanation, highlight code, show a class diagram, propose a refactor, then assess a different student-authored implementation.

## 15. Run the current prototype

Requires Python 3.11+. Docker is optional unless executing code.

```bash
git clone https://github.com/YosaZiege/AI-Mentor-Avatar.git
cd AI-Mentor-Avatar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Optional local execution
docker pull python:3.12-alpine
export MENTOR_ENABLE_DOCKER=1

# Optional real AI responses; scripted demo works without a key
export LLM_API_KEY="your-key"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. Optional LLM_BASE_URL and LLM_MODEL configure the provider. Existing SQLite file is mentor.sqlite3 (MENTOR_DB override).

```bash
python -m unittest discover -s tests
```

Current limitations: no authentication, no interactive stdin, local-only runner, scripted fallback, three beginner exercises, browser-dependent speech and 2D avatar. New architecture is not installed by these commands. See [execution limits](docs/EXECUTION.md), [technical design](docs/IDE_MENTOR.md), [schema proposal](docs/schema.sql) and [roadmap](docs/ROADMAP.md).

**RAG is what the mentor knows. Knowledge tracing is what it knows about the student. Tool calling is what it can do. The IDE is where those three systems meet.**
