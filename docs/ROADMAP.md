# Three-week roadmap

Week 1: deliver the tutoring vertical slice, validate structured feedback, prototype speech input and agree on API contracts.
Week 2: integrate an isolated execution provider (no host execution), exercise tests, and persistent evidence-based student modeling.
Week 3: integrate avatar improvements, evaluate tutoring quality, test end-to-end, document and demo.

## Ownership
- Member 1: mentor prompt, provider adapters, structured output validation and evaluation.
- Member 2: exercise tests, learning evidence, persistence and mastery model.
- Member 3: avatar animation, speech input/output and accessibility.
- Member 4: frontend, isolated execution integration, API and deployment.

## Acceptance criteria
- Tutor guides rather than immediately solves ten representative mistakes.
- Execution has network disabled, resource limits and isolated disposable environments.
- Mastery updates require evidence from tests or follow-up questions, not an LLM guess.
- Avatar supports text fallback and explicit voice opt-in.
- Compare hint quality, solution leakage and student independent success on a fixed evaluation set.

## Current limitations
The starter uses syntax inspection only, a CSS avatar with approximate mouth movement and browser TTS, no microphone or database. Demo hints are scripted. The API is for local development, not public deployment; add authentication, rate limiting and privacy controls before hosting. AI mode sends submitted code and conversation context to the configured provider.
