# 2. Architecture constraints

## Technical constraints

| Constraint | Value | Source |
| --- | --- | --- |
| Python version | 3.11 to 3.12 in CI; `>=3.11,<3.14` in package metadata; Docker image uses 3.12 | `backend/pyproject.toml`, `.github/workflows/ci.yml`, `backend/Dockerfile` |
| Backend package manager | `uv`, with a committed `backend/uv.lock` | `backend/pyproject.toml`, `Makefile` |
| Frontend runtime | Node 20 in CI and in the frontend image; npm with `frontend/package-lock.json` | `.github/workflows/ci.yml`, `frontend/Dockerfile` |
| Backend framework | FastAPI 0.143.0, Pydantic 2.14.0 (locked versions) | `backend/uv.lock` |
| Frontend framework | React 18.3.1, Vite 6.4.4, TypeScript 5.9.3, react-router-dom 7.18.4 (locked versions) | `frontend/package-lock.json` |
| Data store | No database in the request path. Process memory only. | `backend/app/services/document_store.py` |
| Upload size | 10 MB per file (`MAX_UPLOAD_BYTES`, default 10485760) | `backend/app/config.py` |
| Accepted file types | `.txt`, `.pdf`, `.docx` | `backend/app/services/security.py` |
| ML models | Heuristic fallback when no trained file exists. `distilgpt2` and `all-MiniLM-L6-v2` are downloaded from Hugging Face on first use (inferred from the model names and loaders). | `backend/app/services/ai_detect/classifier.py`, `backend/app/services/algorithms/embeddings.py` |
| Network | Analysis does not call APIs, except the first-time model download (inferred). | `SECURITY.md`, `backend/app/services/ai_detect/perplexity.py` |
| Configuration | Environment variables and an optional `.env` file via pydantic-settings | `backend/app/config.py` |

## Organisational constraints

| Constraint | Source |
| --- | --- |
| MIT license | `LICENSE`, `README.md` |
| One repository holds backend, frontend, deploy files and docs | Repo layout |
| CI runs on pushes and pull requests to `main` | `.github/workflows/ci.yml`, `.github/workflows/security.yml` |
| Security reports go to GitHub Security Advisories, not public issues | `SECURITY.md` |
| Build phases follow a red, green, refactor commit style | `THINKING_PATTERN.md` |

## Conventions

| Convention | Value | Source |
| --- | --- | --- |
| Python lint | ruff, line length 100, rule sets E, F, W, I, N, UP, B, C4, S, RUF | `backend/pyproject.toml` |
| Python types | mypy, not strict (`disallow_untyped_defs = false`) | `backend/pyproject.toml` |
| Frontend lint | ESLint with security and React hooks plugins | `frontend/package.json`, `frontend/.eslintrc.cjs` |
| Test runners | pytest (80% coverage gate in CI), Vitest with jsdom | `.github/workflows/ci.yml`, `frontend/vite.config.ts` |
| API paths | `/api/v1/...` for business endpoints, `/healthz` and `/readyz` for probes | `backend/app/routers/` |
| Language of the UI | English only | `frontend/src/` (no i18n library found) |
