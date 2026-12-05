# 7. Deployment view

## Local run without Docker

| Step | Command | Source |
| --- | --- | --- |
| Install backend | `cd backend` then `uv sync --extra dev` | `Makefile`, `backend/pyproject.toml` |
| Copy settings (optional) | `cp backend/.env.example backend/.env` | `README.md` |
| Run API | `uv run uvicorn app.main:app --reload` (port 8000) | `README.md`, `backend/app/config.py` |
| Install frontend | `cd frontend` then `npm ci` | `Makefile`, `frontend/package-lock.json` |
| Run frontend | `npm run dev` (Vite on port 5173) | `frontend/package.json`, `frontend/vite.config.ts` |
| Train the classifier (optional) | `make backend-train` | `Makefile`, `backend/data/ai_train.csv` |

Open the Vite URL in a browser. The frontend calls the API at the URL in `VITE_API_BASE_URL`, which
defaults to `http://localhost:8000`. The Vite proxy for `/api` is set in `frontend/vite.config.ts`,
but the client does not use relative paths, so the proxy is not used by default (inferred).

## Docker with Compose

```mermaid
flowchart LR
  browser["Browser"]
  subgraph compose ["docker compose dev file"]
    web["web: nginx on port 8080"]
    api["api: uvicorn on port 8000"]
  end
  vol["backend/data mounted at /app/data"]

  browser -->|"port 8080"| web
  browser -->|"port 8000 for direct API calls"| api
  web -->|"proxy /api/"| api
  api --> vol
```

| Item | Value | Source |
| --- | --- | --- |
| Compose file | `deploy/docker-compose.dev.yml` | repo |
| API image | Built from `backend/`, tag `pd/api:dev` | compose file |
| Web image | Built from `frontend/`, tag `pd/web:dev` | compose file |
| Published ports | 8000 (API), 8080 (web) | compose file |
| Health checks | API `curl /healthz`, web `wget /healthz` | compose file, `frontend/nginx.conf` |
| Start order | Web waits for the API to be healthy | compose file |
| Volume | `backend/data` to `/app/data` | compose file |

Start command: `docker compose -f deploy/docker-compose.dev.yml up --build` (from `README.md`).

### Backend image (`backend/Dockerfile`)
- Builder stage: `python:3.12-slim`, `uv sync --frozen --no-dev --no-install-project`.
- Runtime stage: `python:3.12-slim`, copies `.venv`, `app` and `scripts`, runs as user `app`
  (UID 1000), exposes 8000 and runs `uvicorn app.main:app --proxy-headers`.
- The `scripts` folder is copied, but it is not in this repo. See the risks in 11.

### Web image (`frontend/Dockerfile`)
- Build stage: `node:20-alpine`, `npm ci`, `npm run build`.
- Runtime stage: `nginx:1.27-alpine`, copies `dist` and `nginx.conf`, runs as user `app` (UID 1000).
- `nginx.conf` listens on 8080, serves `/healthz`, proxies `/api/` to `http://api:8000` with a 12 MB
  body limit, falls back to `index.html`, and sets security headers.

## Environment variable names

Values are not listed here. Copy `backend/.env.example` for the full set of defaults.

| Variable | Read by | Used by code path |
| --- | --- | --- |
| `APP_NAME`, `APP_VERSION`, `APP_ENV` | `Settings` | Title and version of the API, production switch for `/api/docs` |
| `LOG_LEVEL` | `Settings` | Logging level at startup |
| `API_HOST`, `API_PORT` | `Settings` | Defined only. The run command sets host and port itself. |
| `ALLOWED_ORIGINS` | `Settings` | CORS allowlist |
| `UPLOADS_DIR`, `INDEXES_DIR`, `ML_MODELS_DIR` | `Settings` | Directories are created at start. Not used for storage. |
| `DB_URL` | `Settings` | Defined only. No database code. |
| `MAX_UPLOAD_BYTES` | `Settings` | Upload size limit |
| `ALLOWED_MIME_PREFIXES`, `ALLOWED_EXTENSIONS` | `Settings` | Defined only. Extensions are fixed in `security.py`. |
| `API_KEY` | `Settings` | Defined only. Not checked on requests. |
| `RATE_LIMIT_PER_MINUTE`, `UPLOAD_RATE_LIMIT_PER_HOUR` | `Settings` | Defined only. No rate limiter. |
| `AI_CLASSIFIER_PATH` | `Settings` | Trained model path for predict |
| `EMBEDDING_MODEL_NAME`, `PERPLEXITY_MODEL_NAME` | `Settings` | Defined only. Model names are fixed in code. |
| `DEFAULT_NGRAM_SIZE`, `DEFAULT_TOP_K_MATCHES`, `DEFAULT_SIMILARITY_THRESHOLD` | `Settings` | Defined only. Not read by the algorithms or routers. |
| `VITE_API_BASE_URL` | Vite, at build time | API base URL in the browser |

Compose also sets `PD_ENV`, `PD_CORS_ALLOW_ORIGINS`, `PD_UPLOADS_DIR`, `PD_INDEXES_DIR` and
`PD_MAX_UPLOAD_MB`. Settings have no prefix, so these names are not read. See the risks in 11.

## Continuous integration
| Workflow | Jobs | Notes |
| --- | --- | --- |
| `.github/workflows/ci.yml` | backend (Python 3.11 and 3.12), frontend, compose smoke | Backend runs ruff, mypy and pytest with coverage 80%. Frontend runs lint, `tsc`, Vitest and build. Compose smoke builds both images and checks `/healthz`. |
| `.github/workflows/security.yml` | gitleaks, bandit, pip-audit, npm audit | Bandit, pip-audit and npm audit end with `|| true`, so they do not fail the run. |
| `.github/dependabot.yml` | Dependency update config | Read by GitHub, not by code. |
