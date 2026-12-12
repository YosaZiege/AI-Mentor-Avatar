# Local code evaluation

Install Docker, start its daemon and run:

    docker pull python:3.12-alpine

The evaluator runs each test in a disposable non-root container with no network, a read-only filesystem, resource limits and a time limit. This is a local prototype, not a hardened multi-tenant sandbox. Do not expose the API publicly; a production worker should use stronger isolation and rate limits. Student programs can spoof stdout, so results are formative, not trustworthy grades.

The three exercises use deterministic test cases. The UI reports pass counts independently of the LLM. A passing result is evidence of correctness on these cases, not proof of conceptual mastery.
