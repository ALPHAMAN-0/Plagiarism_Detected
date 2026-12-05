# 4. Solution strategy

The strategy is an MVP split into a Python API and a React app, with state kept in memory and similarity algorithms chosen per request. Each row links to the decision that records it.

| Goal or problem | Approach | Decision |
|-----------------|----------|----------|
| Typed request and response shapes, generated API docs | FastAPI with Pydantic v2 schemas. Request models forbid unknown fields (`extra="forbid"`). | [ADR-0002](../04-adr/0002-fastapi-backend-react-frontend.md) |
| Component pages with client-side state | React 18, Vite and TypeScript single-page app. Lazy-loaded routes. | [ADR-0002](../04-adr/0002-fastapi-backend-react-frontend.md) |
| Simple local run, no database to install | A process-wide, thread-safe `DocumentStore` in memory. Data is lost on restart. | [ADR-0003](../04-adr/0003-in-memory-document-store.md) |
| Four ways to compare text, one request field | One `SimilarityAlgo` protocol (`fit`, `score`) and one registry of four algorithms | [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md) |
| Explainable authenticity estimate that works before training | Six features and a scikit-learn logistic regression pipeline, with a heuristic fallback (`heuristic-v1`) when no model file exists | [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md) |
| Keep uploaded text off third-party services | Analysis calls no inference API. Language models are fetched from Hugging Face on first use. | [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md), [ADR-0007](../04-adr/0007-load-language-models-from-hugging-face-hub.md) |
| Separate build and runtime for each part | Two Docker images. nginx serves the SPA with security headers and proxies `/api/`. | [ADR-0006](../04-adr/0006-two-container-docker-deployment.md) |
| Errors do not leak internals | Known errors become HTTP status codes. Anything else returns a generic 500 body. | No ADR yet. See [§8](08-crosscutting-concepts.md). |
| Readable, safe snippets | Sentence-aware chunks of about 200 words for queries and corpus. Snippets are cut to 240 characters and HTML-escaped. | No ADR yet. See [§5](05-building-block-view.md). |
| Two toolchains in one repository | `backend/`, `frontend/`, `deploy/` and `.github/` at the top level | No ADR yet (inferred from the layout). |

## Structure of the code

- The backend has three layers. Routers handle HTTP. Services hold the logic. Schemas define the request and response shapes. `app/db` and `app/models` exist as empty packages.
- The frontend has pages for routes, components for UI, `api/` for fetch calls, one hook for uploads, and `types/` for response types.
- Tests sit next to their code in the frontend and in `backend/tests/` in the backend.

The building blocks are described in [§5](05-building-block-view.md) and drawn in [C4 Level 2](../03-c4-model/02-container.md) and [Level 3](../03-c4-model/03-component.md).

**Evidence:** `backend/app/schemas/__init__.py`, `backend/app/services/algorithms/registry.py`, `backend/app/services/algorithms/base.py`, `backend/app/services/document_store.py`, `backend/app/services/ai_detect/classifier.py`, `frontend/nginx.conf`, `deploy/docker-compose.dev.yml`, `frontend/src/router.tsx`
