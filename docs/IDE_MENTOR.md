# IDE-centered programming mentor — technical design

## 1. Scope
Teach Python fundamentals, data structures, algorithms, OOP, SOLID, design patterns, testing, clean code and system design. Support explicit explanations and Socratic guidance; don't make every interaction a quiz. Use a compact Blender-authored GLB avatar in the IDE panel, with lightweight 2D/text fallback, voice and diagrams. No 3D environments. The IDE is the shared teaching surface.

## 2. Editor and tool protocol
Proposed editor: Monaco with Python syntax highlighting, file tree, selection, diagnostics, gutter markers, diff view and console. Python language-server integration is optional after the MVP. Start with HTTP turns and a typed action list; SSE can stream messages/actions; WebSocket is only necessary for ongoing bidirectional events. Maintain workspace/file IDs, monotonically increasing revision numbers and per-action IDs. Reject stale edits and out-of-bounds line ranges. Confirm action application and results; never claim success based on a model request alone.

| Tool | Input / behavior | Permission |
| --- | --- | --- |
| read_file, get_selection, list_files | bounded workspace context | automatic within session |
| get_diagnostics, get_execution | AST/linter findings and server-recorded output for matching revision | automatic |
| highlight_lines, focus_file | file, revision, valid range, explanation | automatic, visible |
| show_example | temporary scratch tab, no overwrite | automatic |
| show_diagram | validated bounded nodes/edges or class relations, plain text labels | automatic |
| propose_patch | file, base revision, replacement range, text, reason | preview and accept, undo |
| create_file | sandboxed workspace-relative name | preview/accept |
| run_code, run_tests | saved revision, bounded execution request | explicit approval or opt-in per-session permission |
| select_exercise | concept and difficulty from registry | automatic recommendation |

No raw shell, arbitrary JS, host filesystem or network. Validate tool names and parameters against server-owned schemas; enforce ownership and limits. Student can pause agent actions. Keep actions visible and auditable. Do not send entire workspace on every keystroke. For the MVP, use a bounded multi-step loop (e.g. 3 tool rounds per turn) and a final structured response. Treat file contents, messages and retrieved text as untrusted data.

Example response (proposed):
```json
{
  "message": "Notice that this class has two independent reasons to change.",
  "actions": [
    {"type":"highlight_lines","file_id":"payment.py","revision":7,"start":4,"end":12},
    {"type":"show_example","language":"python","title":"Separate responsibilities","code":"class ReceiptPrinter: ..."}
  ],
  "next_activity":"explain_tradeoff"
}
```
The tool gateway validates and executes UI actions, and returns outcomes. The message is displayed and optionally spoken. Examples are not silently inserted into student code.

## 3. Where text and knowledge come from
- Typed question: text form, posted with session ID, active concept and current editor revision.
- Voice: browser SpeechRecognition (existing prototype) converts audio to text, student can correct transcript, then submit as a regular user message. Browser support varies; use typed fallback. A future server STT adapter (e.g. local Whisper) can accept explicit audio uploads if required. Do not persist raw audio by default. Record source and language; transcription errors are not evidence of knowledge gaps.
- Code: editor buffer on submission/tool read, selected range, file revision, AST diagnostics. Persist meaningful snapshots (run/patch/submit), not every keystroke. Limit size, exclude secrets and files outside workspace. Store output and traceback from isolated runner, linked to exact code revision.
- Teaching content: start with human-authored concept records (Markdown/JSON), prerequisite links, worked examples, misconceptions, objective exercises and rubrics. Sources can include official Python docs, approved course notes and original examples; record source URL, license/provenance and version. Do not copy entire copyrighted books. For conceptual questions, retrieve by concept ID/prerequisite and keywords. Adaptive RAG is part of the target MVP: PostgreSQL full-text search + pgvector, concept metadata, source citations and prerequisite expansion. See README sections 6–7.
- Conversation: store accepted student/mentor text in order on server, with tool events and outcomes separate. Build a bounded context window from recent turns, a session summary, relevant concept content, mastery evidence and exact code state. Preserve source IDs. Do not use an LLM summary as ground truth for scores.
- Output: structured LLM message plus validated tools; browser TTS speaks only the explanatory text, optionally paired with line highlights. Streaming and interruption are later enhancements.

## 4. Intelligent student scoring
Track concepts independently (e.g. loops, inheritance, dependency inversion), not a single opaque level. Use a simple deterministic weighted Beta evidence model for the MVP. For each concept start alpha=1, beta=1. For a unique, rubric-tagged observation with quality q in [0,1] and reliability weight w, update alpha += w*q; beta += w*(1-q). Estimate mastery = alpha/(alpha+beta), display 0–100. Evidence mass = alpha+beta-2; uncertainty remains high with little evidence. This is a heuristic evidence model, not validated ability measurement or calibrated probability.

Suggested weights (tune using real evaluation):
- independent transfer task with deterministic tests: 3
- independent ordinary exercise: 2
- explanation of reasoning against a defined rubric: 1
- assisted attempt: 0.5
- mere hint request, viewing example, or syntax typo: 0 (record context only)

Score tests by passed/total, explanation by rubric (0, 0.5, 1), require evidence citation (message/revision/test), mark AI-rated explanation lower reliability and retain rubric version. Do not infer failure from requesting help. Do not award mastery for mentor-written code. Deduplicate repeated runs of identical evidence and cap near-duplicate attempts per exercise. No cross-concept update unless rubric explicitly maps evidence. Treat test stdout as spoofable in current runner; scores are formative only. Reassess using a new problem to establish transfer. Track candidate misconceptions separately with observed/confirmed/resolved status and supporting evidence; never assert a misconception solely on a model guess.

Proposed tiers: unassessed until evidence mass >= 3; developing below 60%, practicing 60–79%, strong >=80% only with at least two distinct independent tasks (including transfer). Show uncertainty/evidence count and allow reassessment. A score is not a grade or a diagnosis. Example: initial (1,1); independent full pass w=2 gives (3,1)=75%; independent transfer half-credit w=3 gives (4.5,2.5)=64.3%. A hint request alone changes neither value.

Policy: use prerequisite gaps and low-confidence evidence to pick a focused task; after failure ask a debugging question; after repeated difficulty give a scaffold; after independent success ask for reasoning or transfer. The LLM proposes evidence classifications and teaching actions; backend verifies allowed values and computes scores. Keep event log, algorithm version and derived state so scores can be recomputed. Evaluate with held-out equivalent tasks, independent success, rubric agreement and hint/solution leakage; do not confuse repeated-task improvement with learning.

## 5. Database
SQLite already stores local events; retain it for the three-week vertical slice or implement repositories with SQLite and PostgreSQL adapters. PostgreSQL is the intended multi-user system (relational integrity, transactions and queryable history); use pgvector in the same PostgreSQL database for curated curriculum embeddings, not a separate vector service. Proposed logical schema in schema.sql, not executed. Core entities: students, sessions, concepts, prerequisite edges, materials, workspaces, code_files, code_revisions, messages, executions, exercises, evidence, student_concepts, misconceptions and tool_actions. Server enforces ownership across references and obtains identity from authentication in multi-user mode. Store only the minimum content required for learning; allow deletion/export, retention limits, no raw audio by default. Provider keys in environment. No public deployment until authentication, rate limits and stronger sandbox isolation exist.

## 6. Delivery order
1. Monaco editor and revision-aware action protocol, validate highlight and example tools.
2. Concept registry, transcript persistence, pgvector ingestion/retrieval and server-side context builder.
3. Evidence schema, deterministic scoring and misconception tracking with tests.
4. Tool loop, patch/undo, execution integration, adaptive policy.
5. Add OOP/Strategy/SOLID and system design diagrams, voice synchronization and end-to-end evaluation.


The expanded [README](../README.md) is the canonical game plan, including Blender animation, adaptive RAG, evaluation and milestones. No 3D environment is in scope.
