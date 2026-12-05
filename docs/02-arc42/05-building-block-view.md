# 5. Building block view

The whole system and its containers are drawn in [C4 Level 2](../03-c4-model/02-container.md). The backend components are drawn in [C4 Level 3](../03-c4-model/03-component.md#api-server), and the frontend ones in [C4 Level 3](../03-c4-model/03-component.md#web-app). This page lists each block with its responsibility and source path.

## Level 1: whole system

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Frontend (Web App) | Five pages, shared components, fetch wrapper, upload hook, shared types | `frontend/src/` |
| Backend (API Server) | HTTP routers, services that hold the logic, Pydantic schemas, app wiring and settings | `backend/app/` |
| Deployment | Compose file, the two Dockerfiles, the nginx config | `deploy/docker-compose.dev.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf` |
| Tests | Backend pytest suites and frontend Vitest suites | `backend/tests/`, `frontend/src/**/*.test.tsx`, `frontend/src/**/*.test.ts` |
| Docs | This documentation set | `docs/` |

## Level 2: backend

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| App wiring | Application factory, CORS allowlist (GET, POST, DELETE, OPTIONS, no credentials), a catch-all exception handler, logging setup, router registration | `backend/app/main.py` |
| Settings | Environment-driven configuration with pydantic-settings; creates the upload and index directories | `backend/app/config.py` |
| Health router | `/healthz` (always `ok`) and `/readyz` (the ready flag set in the lifespan hook) | `backend/app/routers/health.py` |
| Documents router | Upload: filename and extension check, read the body, size check, extract text, store | `backend/app/routers/documents.py` |
| Corpus router | Chunk a stored document and add it to a named corpus. List corpora. | `backend/app/routers/corpus.py` |
| Analyses router | Detect: 404 for an unknown document, 409 for an empty corpus, then the report | `backend/app/routers/analyses.py` |
| Predict router | Authenticity prediction for a stored document | `backend/app/routers/predict.py` |
| Schemas | Pydantic request and response models with `extra="forbid"` | `backend/app/schemas/__init__.py` |
| Security service | Filename cleaning (NFKC, last path part, no dotfiles), extension and size checks, `safe_join` path guard, `escape_html` | `backend/app/services/security.py` |
| Ingest service | Bytes to text for TXT (with encoding fallbacks), PDF (pypdf) and DOCX (docx2txt) | `backend/app/services/ingest.py` |
| Chunking service | Sentence-aware chunks: about 200 words for queries and corpus, 400-word hard cap | `backend/app/services/chunking.py` |
| Hashing service | SHA-256 of the uploaded bytes | `backend/app/services/hashing.py` |
| Document store | Thread-safe in-memory documents and corpora. `get_store()` is a module-level singleton. | `backend/app/services/document_store.py` |
| Detect service | Chunk the query, fit the chosen algorithm on the corpus chunks, score, build the report | `backend/app/services/detect_service.py` |
| Algorithms package | Four similarity algorithms, the shared `Match` type, the `SimilarityAlgo` protocol and the registry | `backend/app/services/algorithms/` |
| Reporting service | Builds the report, escapes snippets with `escape_html`, cuts them to 240 characters | `backend/app/services/reporting.py` |
| AI-detect package | Feature extraction, perplexity scoring, the classifier with its heuristic fallback, the training script | `backend/app/services/ai_detect/` |
| Vector index | Numpy vector index with a size cap. Used only by its unit tests, not by any router. | `backend/app/services/vector_index.py` |
| db and models packages | Empty placeholders | `backend/app/db/__init__.py`, `backend/app/models/__init__.py` |

Two helpers are used only by tests: `burstiness()` in `backend/app/services/ai_detect/burstiness.py` (the features module computes burstiness itself), and the vector index above.

## Level 2: frontend

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Router | Lazy-loaded routes: `/`, `/detect`, `/predict`, `/corpus`, `/history` | `frontend/src/router.tsx` |
| App shell | Header, navigation links and the error boundary around the outlet | `frontend/src/App.tsx` |
| Pages | HomePage, DetectPage, PredictPage, CorpusPage, HistoryPage | `frontend/src/pages/` |
| Components | FileDropzone (10 MB and type limits in the browser), AlgorithmPicker, MatchHighlight, ProbBar, ScoreCard, ErrorBoundary, Spinner | `frontend/src/components/` |
| API client | `apiFetch` wrapper (`ApiError` on non-2xx) and endpoint functions | `frontend/src/api/` |
| Upload hook | `useUpload`: loading, error and data state around `uploadDocument` | `frontend/src/hooks/useUpload.ts` |
| Types | Response types that mirror the backend schemas, copied by hand | `frontend/src/types/api.ts` |

## Important interfaces between blocks

- **HTTP JSON and multipart** between the Web App and the routers. The contract is the Pydantic schemas on one side and `frontend/src/types/api.ts` on the other.
- **Function calls** between routers and services. Each router passes plain Python values, and the store and algorithms take lists of strings.
- **The `SimilarityAlgo` protocol** (`fit`, `score`) between the detect service and the four algorithms.
- **`predict_proba(text, model_path)`** between the predict router and the classifier.

**Evidence:** `backend/app/main.py`, `backend/app/routers/`, `backend/app/services/`, `backend/app/services/algorithms/`, `backend/app/services/ai_detect/`, `frontend/src/router.tsx`, `frontend/src/pages/`, `frontend/src/components/`, `frontend/src/api/`, `frontend/src/hooks/useUpload.ts`, `backend/tests/unit/test_vector_index.py`, `backend/tests/unit/test_ai_detect.py`
