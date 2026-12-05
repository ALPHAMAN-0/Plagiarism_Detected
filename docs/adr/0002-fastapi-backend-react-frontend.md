# ADR-0002: Use FastAPI for the backend and React with Vite for the frontend

**Date**: 2026-10-10
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. The date is the earliest evidence: the phase table in `THINKING_PATTERN.md` dates the
scaffold, health endpoint and frontend phases to 2026-10-10.

## Context
The app needs a JSON API for file uploads and text analysis, and a browser UI for the same
flows. The analysis code uses Python libraries: scikit-learn, sentence-transformers, transformers
and pypdf. The UI is a set of pages, so a component framework fits it. `README.md` states the
stack as "FastAPI + React + scikit-learn + sentence-transformers".

## Decision
We use FastAPI with Pydantic v2 schemas for the backend under `backend/app/`. We use React 18 with
Vite and TypeScript for the single-page frontend under `frontend/src/`.

## Alternatives Considered
### Alternative 1: Flask or Django for the backend
- **Pros**: Both are common in Python web work.
- **Cons**: Request and response validation would need extra libraries. Pydantic models give
  typed schemas with `extra="forbid"` in `backend/app/schemas/__init__.py`.
- **Why not**: Not stated in the repo (inferred). FastAPI gives typed schemas and generated
  OpenAPI docs at `/api/docs` in one step.

### Alternative 2: Server-rendered Python UI
- **Pros**: One language and one deployable.
- **Cons**: The UI has five pages with client-side state, file drop and polling.
- **Why not**: Not stated in the repo (inferred).

## Consequences
### Positive
- Request and response shapes are checked by Pydantic on the backend and typed in
  `frontend/src/types/api.ts`.
- The ML libraries are used directly from Python.

### Negative
- Two languages and two toolchains (uv and npm) to keep in step.
- Frontend types are copied by hand from the backend schemas. A change in one side needs a change
  in the other.

### Risks
- The types can drift. There is no generated client.
