# 4. Solution strategy

| Area | Choice | Why | Decision record |
| --- | --- | --- | --- |
| Backend | FastAPI with Pydantic v2 schemas. Schemas forbid unknown fields. | Typed request and response shapes, generated docs | [ADR-0002](../adr/0002-fastapi-backend-react-frontend.md) |
| Frontend | React 18, Vite and TypeScript single-page app | Component pages, fast dev server, typed API client | [ADR-0002](../adr/0002-fastapi-backend-react-frontend.md) |
| Data | In-process `DocumentStore`, no database | MVP; simple local run | [ADR-0003](../adr/0003-in-memory-document-store.md) |
| Similarity | One protocol and registry for four algorithms | One request field selects the method | [ADR-0004](../adr/0004-pluggable-similarity-algorithms.md) |
| Authenticity | Lexical features and a logistic regression pipeline, with a heuristic fallback | Interpretable features, works before training | [ADR-0005](../adr/0005-lexical-authenticity-classifier.md) |
| Deployment | Two Docker images. nginx serves the SPA and proxies `/api/`. | Separate build and runtime for each part | [ADR-0006](../adr/0006-two-container-docker-deployment.md) |
| Error handling | Known errors become HTTP status codes. Anything else returns a generic 500 body. | Do not leak stack traces | No ADR yet. See [08](08-crosscutting-concepts.md). |
| Text handling | Sentence-aware chunks of about 200 words for queries. Snippets are truncated to 240 characters and HTML-escaped. | Keeps results readable and output safe | No ADR yet. See [05](05-building-block-view.md). |
| Repo layout | `backend/`, `frontend/`, `deploy/`, `.github/` at the top | Two toolchains in one repo | No ADR yet (inferred from the layout). |

## Structure of the code
- The backend has three layers. Routers handle HTTP. Services hold the logic. Schemas define the
  shapes. `app/db` and `app/models` exist as empty packages.
- The frontend has pages for routes, components for UI, `api/` for fetch calls, and one hook for
  uploads.
