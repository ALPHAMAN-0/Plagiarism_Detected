---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Use FastAPI for the backend and React with Vite for the frontend

## Context and Problem Statement

The app needs a JSON API for file uploads and text analysis, and a browser UI for the same flows. The analysis code uses Python libraries: scikit-learn, sentence-transformers, transformers and pypdf. The UI is a set of five pages with client-side state. `README.md` states the stack as "FastAPI + React + scikit-learn + sentence-transformers".

## Decision Drivers

* The analysis libraries are Python, so the backend should be Python
* Request and response shapes should be typed and checked
* The UI is a set of pages with client-side state

## Considered Options

* FastAPI with Pydantic v2 for the backend, and React 18 with Vite and TypeScript for the frontend
* Flask or Django for the backend
* A server-rendered Python UI

## Decision Outcome

Chosen option: "FastAPI with Pydantic v2 for the backend, and React 18 with Vite and TypeScript for the frontend", because it keeps the analysis code in Python, gives typed schemas for every request and response, and suits a set of pages with client-side state. The backend lives under `backend/app/` and the frontend under `frontend/src/`.

### Consequences

* Good, because request and response shapes are checked by Pydantic on the backend and typed in `frontend/src/types/api.ts`.
* Good, because the ML libraries are used directly from Python.
* Bad, because two languages and two toolchains (uv and npm) must be kept in step.
* Bad, because the frontend types are copied by hand from the backend schemas, so they can drift.

### Confirmation

`backend/app/schemas/__init__.py` forbids unknown fields on every request and response model. `frontend/src/types/api.ts` mirrors those shapes by hand. CI runs both halves (`.github/workflows/ci.yml`), but no check compares the two type sets.

## Pros and Cons of the Options

### Flask or Django for the backend

* Good, because both are common Python web frameworks.
* Bad, because request and response validation would need extra libraries. Pydantic models give typed schemas with `extra="forbid"` (inferred).
* Bad, because FastAPI generates OpenAPI docs at `/api/docs` in one step (inferred).

### A server-rendered Python UI

* Good, because it is one language and one deployable.
* Bad, because the UI has five pages with client-side state, which fits a component framework better (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `backend/pyproject.toml`, `backend/app/schemas/__init__.py`, `frontend/package.json`, `frontend/src/types/api.ts`, `README.md`. The earliest git evidence is 2026-10-10, the date of the first backend and frontend commits. The original reasoning was not recorded; points marked (inferred) are reconstructed.
