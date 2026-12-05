# 2. Architecture constraints

The constraints below come from the manifests, lock files, CI configuration and the code. Versions are the locked versions.

## Technical constraints

| Constraint | Value | Source |
|------------|-------|--------|
| Python version | 3.11 and 3.12 in CI; `>=3.11,<3.14` in package metadata; the backend image uses 3.12 | `backend/pyproject.toml`, `.github/workflows/ci.yml`, `backend/Dockerfile` |
| Backend package manager | `uv`, with a committed `backend/uv.lock` | `backend/pyproject.toml`, `backend/uv.lock` |
| Backend framework | FastAPI 0.143.0, Pydantic 2.14.0, pydantic-settings 2.15.0 | `backend/uv.lock` |
| ML libraries | scikit-learn 1.9.1, sentence-transformers 6.1.0, transformers 5.19.0, numpy 2.4.6, joblib 1.6.0 | `backend/uv.lock` |
| Document parsers | pypdf 6.20.0, docx2txt 0.9 | `backend/uv.lock` |
| Frontend runtime | Node 20 in CI and in the web image build; npm with `frontend/package-lock.json` | `.github/workflows/ci.yml`, `frontend/Dockerfile` |
| Frontend framework | React 18.3.1, Vite 6.4.4, TypeScript 5.9.3, react-router-dom 7.18.4, Vitest 5.0.3 | `frontend/package-lock.json` |
| Web server in the web image | nginx 1.27 (Alpine) | `frontend/Dockerfile` |
| Data store | No database in the request path. Process memory only. | `backend/app/services/document_store.py`, `backend/app/db/__init__.py` (empty) |
| Upload size | 10 MB per file (`MAX_UPLOAD_BYTES`, default 10485760). The web image also limits the body to 12 MB. | `backend/app/config.py`, `frontend/nginx.conf` |
| Accepted file types | `.txt`, `.pdf`, `.docx` | `backend/app/services/security.py`, `frontend/src/components/FileDropzone.tsx` |
| ML models | A trained joblib file is optional. Without it the heuristic `heuristic-v1` answers. `distilgpt2` and `all-MiniLM-L6-v2` are downloaded from Hugging Face on first use. | `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` |
| Network | Analysis code calls no API. The first-time model download is the only outbound call found (inferred). | `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` |
| Configuration | Environment variables, and an optional `.env` in the working directory, read by pydantic-settings | `backend/app/config.py` |

## Organisational constraints

| Constraint | Source |
|------------|--------|
| MIT licence | `LICENSE`, `README.md` |
| One repository holds the backend, frontend, deployment files and docs | Repository layout |
| CI runs on pushes and pull requests to `main` | `.github/workflows/ci.yml`, `.github/workflows/security.yml` |
| Security reports go to GitHub Security Advisories, not public issues | `SECURITY.md` |
| Build phases follow a red, green, refactor commit style | `THINKING_PATTERN.md`, git history |

## Conventions

| Convention | Value | Source |
|------------|-------|--------|
| Python lint | ruff, line length 100, rule sets E, F, W, I, N, UP, B, C4, S, RUF. CI runs `ruff check app tests` and `ruff format --check`. | `backend/pyproject.toml`, `.github/workflows/ci.yml` |
| Python types | mypy, not strict (`disallow_untyped_defs = false`). CI runs `mypy app`. | `backend/pyproject.toml`, `.github/workflows/ci.yml` |
| Python test coverage | `pyproject.toml` sets `fail_under = 85`. The CI command passes `--cov-fail-under=80`, which takes precedence (inferred from pytest-cov behaviour). See [§11](11-risks-and-technical-debt.md). | `backend/pyproject.toml`, `.github/workflows/ci.yml` |
| Frontend lint | ESLint with the security and React hooks plugins; `tsc --noEmit` | `frontend/package.json`, `frontend/.eslintrc.cjs` |
| Test runners | pytest (backend), Vitest with jsdom and Testing Library (frontend) | `backend/pyproject.toml`, `frontend/vite.config.ts` |
| API paths | `/api/v1/...` for business endpoints; `/healthz` and `/readyz` for probes | `backend/app/routers/` |
| Editor settings | UTF-8, LF, final newline; 4 spaces in Python, 2 elsewhere, tabs in the Makefile | `.editorconfig` |
| Language of the UI | English only. No i18n library is used. | `frontend/src/` |

**Evidence:** `backend/pyproject.toml`, `backend/uv.lock`, `frontend/package-lock.json`, `frontend/package.json`, `.github/workflows/ci.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `backend/app/config.py`, `.editorconfig`, `LICENSE`
