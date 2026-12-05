# arc42: architecture of Plagiarism_Detected

This folder follows the [arc42](https://arc42.org) template, one file per section.

Plagiarism_Detected is a two-part web app. A React single-page app uploads a document to a FastAPI service. The service keeps uploads and reference corpora in process memory, compares a document with a corpus using one of four similarity algorithms, and estimates whether a text is human-written, AI-generated or plagiarised. There is no database in the request path. The app runs locally with `uv` and `npm`, or with two Docker images behind Compose.

| § | File | Summary for this project |
|---|------|--------------------------|
| 1 | [01-introduction-and-goals.md](01-introduction-and-goals.md) | Purpose, key features, quality goals (security, correctness, privacy) and stakeholders by role |
| 2 | [02-architecture-constraints.md](02-architecture-constraints.md) | Python 3.11 to 3.12, Node 20, FastAPI and React versions from the lock files, 10 MB upload limit, MIT licence, lint and test conventions |
| 3 | [03-context-and-scope.md](03-context-and-scope.md) | End user and Hugging Face Hub as partners, the HTTP interfaces, the in-memory store, and what is out of scope |
| 4 | [04-solution-strategy.md](04-solution-strategy.md) | FastAPI and React, in-memory store, pluggable algorithms, joblib classifier with a heuristic fallback, two images behind nginx |
| 5 | [05-building-block-view.md](05-building-block-view.md) | Backend routers and services, frontend pages and components, and their source paths |
| 6 | [06-runtime-view.md](06-runtime-view.md) | Upload, detect and predict flows, with failure paths |
| 7 | [07-deployment-view.md](07-deployment-view.md) | Local run, Docker Compose, CI workflows and the environment variable names |
| 8 | [08-crosscutting-concepts.md](08-crosscutting-concepts.md) | Configuration, input validation, error handling, logging, persistence, security and testing |
| 9 | [09-architecture-decisions.md](09-architecture-decisions.md) | Index of all seven ADRs |
| 10 | [10-quality-requirements.md](10-quality-requirements.md) | Quality tree and the measured or test-backed quality scenarios |
| 11 | [11-risks-and-technical-debt.md](11-risks-and-technical-debt.md) | Risks seen in the code, configuration and history, with mitigations |
| 12 | [12-glossary.md](12-glossary.md) | Domain terms, algorithm names and the acronyms used in these docs |

## Quick tour

For a ten-minute overview, read §1, §3, §4 and §5. Then open [C4 Level 2](../03-c4-model/02-container.md) to see the containers.

Decisions are in [../04-adr/README.md](../04-adr/README.md). Requirements are in [../05-rtm/README.md](../05-rtm/README.md).

**Evidence:** `README.md`, `backend/pyproject.toml`, `frontend/package.json`, `backend/app/main.py`, `deploy/docker-compose.dev.yml`
