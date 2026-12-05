# 5. Building block view

## Level 1: whole system

```mermaid
flowchart TB
  subgraph FE ["Frontend: frontend/"]
    pages["Pages and components"]
    apiclient["API client"]
  end
  subgraph BE ["Backend: backend/app/"]
    routers["Routers"]
    services["Services"]
    schemas["Schemas"]
  end
  subgraph DEP ["Deployment: deploy/ and Dockerfiles"]
    compose["Compose file"]
    nginx["nginx config"]
  end

  pages --> apiclient
  apiclient -->|"HTTP JSON and multipart"| routers
  routers --> schemas
  routers --> services
  services --> store["In-process store"]
  compose --> nginx
  nginx -->|"proxy /api/"| routers
```

| Block | Responsibility | Source path |
| --- | --- | --- |
| Frontend | Five pages, shared components, fetch wrapper, upload hook, shared types | `frontend/src/` |
| Backend routers | HTTP endpoints for health, documents, corpus, analyses and predict | `backend/app/routers/` |
| Note on tests | Test files sit next to their components | `frontend/src/components/`, `backend/tests/` |
| Backend services | Validation, ingest, chunking, algorithms, classifier, reporting, store | `backend/app/services/` |
| Backend schemas | Pydantic request and response models | `backend/app/schemas/__init__.py` |
| App wiring | Factory, CORS, exception handler, routers, logging setup | `backend/app/main.py` |
| Settings | Environment-driven configuration | `backend/app/config.py` |
| Deployment | Compose file, Dockerfiles, nginx config | `deploy/docker-compose.dev.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf` |
| Tests | Backend pytest suites and frontend Vitest suites | `backend/tests/`, `frontend/src/**/*.test.tsx` |

## Level 2: backend

```mermaid
flowchart LR
  health["health router"]
  docs["documents router"]
  corpus["corpus router"]
  analyses["analyses router"]
  predict["predict router"]

  ingest["ingest service"]
  security["security service"]
  chunking["chunking service"]
  store["document store"]
  detect["detect service"]
  algos["algorithms package"]
  reporting["reporting service"]
  aidetect["ai_detect package"]

  docs --> security
  docs --> ingest
  docs --> chunking
  docs --> store
  corpus --> chunking
  corpus --> store
  analyses --> store
  analyses --> detect
  analyses --> reporting
  detect --> chunking
  detect --> algos
  detect --> reporting
  predict --> store
  predict --> aidetect
  ingest --> security
```

| Block | Responsibility | Source path |
| --- | --- | --- |
| health router | `/healthz` liveness and `/readyz` readiness flag | `backend/app/routers/health.py` |
| documents router | Upload, filename and size checks, text extraction, store | `backend/app/routers/documents.py` |
| corpus router | Chunk an uploaded document and add it to the corpus, list corpora | `backend/app/routers/corpus.py` |
| analyses router | Detect request validation, empty-corpus check, report | `backend/app/routers/analyses.py` |
| predict router | Authenticity prediction for a stored document | `backend/app/routers/predict.py` |
| security service | Filename cleaning, extension and size checks, path guard, HTML escaping | `backend/app/services/security.py` |
| ingest service | Bytes to text for TXT, PDF (pypdf) and DOCX (docx2txt) | `backend/app/services/ingest.py` |
| chunking service | Sentence-aware chunks for queries and corpus | `backend/app/services/chunking.py` |
| document store | Thread-safe in-memory documents and corpora | `backend/app/services/document_store.py` |
| detect service | Chunk the query, fit the algorithm on the corpus, score | `backend/app/services/detect_service.py` |
| algorithms package | Four similarity algorithms, shared types, registry | `backend/app/services/algorithms/` |
| reporting service | Builds the report and escapes snippets | `backend/app/services/reporting.py` |
| ai_detect package | Features, classifier, perplexity, training script. A separate burstiness helper is used only by tests. | `backend/app/services/ai_detect/` |
| hashing service | SHA-256 of uploaded bytes | `backend/app/services/hashing.py` |
| vector index | Numpy vector index with a size cap. Not used by the request path. | `backend/app/services/vector_index.py` |
| db and models packages | Empty placeholders | `backend/app/db/__init__.py`, `backend/app/models/__init__.py` |

## Level 2: frontend

| Block | Responsibility | Source path |
| --- | --- | --- |
| Router | Lazy-loaded routes for home, detect, predict, corpus and history | `frontend/src/router.tsx` |
| App shell | Header, navigation and error boundary | `frontend/src/App.tsx` |
| Pages | DetectPage, PredictPage, CorpusPage, HistoryPage, HomePage | `frontend/src/pages/` |
| Components | FileDropzone, AlgorithmPicker, MatchHighlight, ProbBar, ScoreCard, ErrorBoundary, Spinner | `frontend/src/components/` |
| API client | `apiFetch` wrapper and endpoint functions | `frontend/src/api/` |
| Upload hook | Upload state (loading, error, data) | `frontend/src/hooks/useUpload.ts` |
| Types | Response types that mirror the backend schemas | `frontend/src/types/api.ts` |
