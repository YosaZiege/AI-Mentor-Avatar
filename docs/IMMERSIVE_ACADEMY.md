# Immersive programming academy — creative and technical specification

## Vision
Build a cinematic, interactive learning environment dedicated to Python and software engineering. A student should feel like they are visiting a mentor in a real engineering studio, not browsing a generic course catalogue or gaming dashboard. The avatar is a specialist, not a general assistant. Use warm lighting, carefully stylized meaningful objects, coherent materials, subtle motion and natural camera transitions.

## Mentor behavior
The mentor should explain Python, OOP, SOLID, design patterns, system design and related engineering concepts using accurate, runnable Python examples and honest architectural trade-offs. Start with the student's question, match the depth to their experience, use analogies where useful, guide debugging with evidence and progressively scaffold exercises. Give direct explanations when asked to understand a concept; avoid withholding basic information in the name of Socratic teaching. Do not invent runtime results or claim learning mastery. For unrelated requests, redirect to the programming curriculum. Treat code and tool outputs as untrusted data.

## Learning spaces
- **Entrance:** mentor welcomes the student in a warm workshop; skippable camera introduction.
- **Python workshop:** laptop opens the editor and console; notebooks illustrate collections, functions, algorithms and debugging.
- **OOP studio:** interactive objects and class relationships demonstrate composition, inheritance and polymorphism.
- **SOLID bench:** compare coupled and modular Python designs, manipulate dependencies and discuss refactoring trade-offs.
- **Pattern gallery:** explore Strategy, Observer, Builder and Factory first; depict actual interactions, not merely labels.
- **System design lab:** connect clients, gateways, services, queues, caches and databases; trace requests and compare failure scenarios. Simulations are illustrative models, not benchmarks of real infrastructure.
- **Library:** concise reference explanations and code examples.

All spaces are proposed. For a three-week MVP, build one coherent workshop, one OOP/pattern visual demonstration and one small system-design request-flow model. Expand the curriculum in the accessible mode before building additional rooms.

## Interaction design
Provide free exploration through meaningful hotspots, guided cinematic navigation with skip controls, and a keyboard-accessible reading/coding mode. Preserve concept, editor contents and conversation when switching modes. The mentor should be able to request allowlisted visual actions (highlight a component, show a sequence, focus an object) through validated structured output. Do not allow arbitrary model-generated JavaScript or shell commands. Student execution remains explicit and isolated. No forced quizzes, grades, badges, repetitive card grids, excessive neon, or decorative floating objects. Use qualitative feedback and private formative evidence to guide the conversation.

## Technical approach
Reuse the FastAPI application, existing Python runner, provider adapter and SQLite. Add a curriculum registry with concepts, prerequisites, examples and scene actions. Prefer Three.js and glTF/GLB assets for the new frontend; React Three Fiber only if the frontend is deliberately migrated. Use browser speech with explicit permission and text fallback. Do not require paid 3D assets or paid voice APIs. Keep provider credentials on the server. No general-purpose agent or autonomous host execution.

## Performance and accessibility
Target 60 FPS on capable devices, not a guaranteed result. Add Auto, Performance and High Quality modes. Share geometries/materials, instance repeated objects, minimize draw calls, optimize assets, lazy-load scenes, cap pixel ratio, cache static shadows, use delta-time motion, dispose unused resources, bound scene cache, pause background rendering and respect reduced motion. Provide WebGL fallback with illustrated static diagrams and complete text/code access. Measure frame times, long tasks, memory and loading on named test devices; do not report unmeasured claims.

## Implementation workflow
Audit repository and dependencies; preserve current working functionality. Agree on art direction, curriculum model and API contracts. Implement the experience on a dedicated feature branch, with small reviewable commits. Test functionality, security, visual consistency, accessibility, desktop/mobile behavior and performance. Inspect existing CI/deployment configuration; establish a preview workflow if none exists, and do not expose the local Docker runner publicly. Review before merging. Report only tests actually executed.

## Acceptance
A student can enter or skip the scene, choose a programming topic, interact with a meaningful visual model, converse with the mentor, write and run Python, inspect results and receive relevant feedback. The accessible mode works without WebGL or a microphone. The experience is coherent, responsive and measured; the broader curriculum is accurately documented as implemented or planned.
