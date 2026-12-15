# 7. Deployment view

The diagrams are in [C4 deployment](../03-c4-model/05-deployment.md). This page lists the steps and the settings. Commands are as documented in the README and the manifests. They were not run for these docs.

## Local run without Docker

| Step | Command | Source |
|------|---------|--------|
| Install the backend | `cd backend` then `uv sync --extra dev` | `Makefile` (`backend-install`), `backend/pyproject.toml` |
| Copy settings (optional) | `cp backend/.env.example backend/.env` | `README.md` |
| Run the API | `uv run uvicorn app.main:app --reload` (port 8000) | `README.md` |
| Install the frontend | `cd frontend` then `npm ci` | `Makefile` (`frontend-install`), `frontend/package-lock.json` |
| Run the frontend | `npm run dev` (Vite on port 5173) | `frontend/package.json`, `frontend/vite.config.ts` |
| Train the classifier (optional) | `make backend-train` | `Makefile`, `backend/data/ai_train.csv` |

The README's quick start is correct. Its "Development" section lists `make test`, but the Makefile has no `test` target. Use `make backend-test` and `make frontend-test`. `make verify` runs everything (see [§11](11-risks-and-technical-debt.md), R-24).

The frontend calls the API at the URL in `VITE_API_BASE_URL`, which defaults to `http://localhost:8000`. The Vite proxy for `/api` is set in `frontend/vite.config.ts`, but the client builds absolute URLs, so the proxy is not used by default (inferred).

## Docker with Compose

| Item | Value | Source |
|------|-------|--------|
| Start command | `docker compose -f deploy/docker-compose.dev.yml up --build` | `README.md` |
| Compose file | `deploy/docker-compose.dev.yml`. Builds from `../backend` and `../frontend`. | repository |
| API image | Built from `backend/`, tag `pd/api:dev` | compose file |
| Web image | Built from `frontend/`, tag `pd/web:dev` | compose file |
| Published ports | 8000 (API), 8080 (web) | compose file |
| Health checks | API `curl /healthz`; web `wget http://127.0.0.1:8080/healthz` (served by nginx). The web check uses `127.0.0.1` because `localhost` resolves to `::1` in Alpine and nginx listens on IPv4 only. | compose file, `frontend/Dockerfile`, `frontend/nginx.conf` |
| Start order | The web service waits for the API to be healthy | compose file |
| Volume | `backend/data` mounted at `/app/data`. No uploads are written to it. | compose file |

### Backend image (`backend/Dockerfile`)

- Builder stage: `python:3.12-slim`, installs `build-essential` and `libmagic1`, runs `uv sync --frozen --no-dev --no-install-project`.
- Runtime stage: `python:3.12-slim`, copies `.venv` and `app`, runs as user `app` (UID 1000), exposes 8000 and runs `uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers`.
- `backend/.dockerignore` keeps `.venv`, caches, tests, data and `.env` files out of the build context. The root `.dockerignore` does not apply, because Compose builds from `backend/` and `frontend/`.

### Web image (`frontend/Dockerfile`)

- Build stage: `node:20-alpine`, `npm ci`, `npm run build`.
- Runtime stage: `nginx:1.27-alpine`, copies `dist` and `nginx.conf`, runs as user `app` (UID 1000). To start without root, the image moves the nginx pid file to `/tmp`, drops the `user` directive and gives `app` the `/var/cache/nginx` and `/var/log/nginx` folders.
- `frontend/.dockerignore` keeps the host's `node_modules`, `dist` and `.env` files out of the build context.
- `nginx.conf` listens on 8080, serves `/healthz`, proxies `/api/` to `http://api:8000` with a 12 MB body limit and a 120 s read timeout, falls back to `index.html`, and sets `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy`.

## Environments

Only two environments are visible: a developer machine (local run) and the Compose development stack. No staging or production configuration exists. The API docs page is disabled when `APP_ENV` is `production`.

## Environment variable names

Values are not listed here. `backend/.env.example` holds the defaults, and `frontend/.env.example` holds the build-time variable.

| Variable | Purpose | Required |
|----------|---------|----------|
| `APP_NAME`, `APP_VERSION` | Title and version of the API | No (defaults in code) |
| `APP_ENV` | `development`, `test` or `production`. `production` turns off `/api/docs`. | No |
| `LOG_LEVEL` | Logging level at startup | No |
| `ALLOWED_ORIGINS` | CORS allowlist, comma separated | No (defaults to local ports 5173 and 3000) |
| `API_HOST`, `API_PORT` | Defined only. The run command sets host and port itself. | No |
| `UPLOADS_DIR`, `INDEXES_DIR`, `ML_MODELS_DIR` | Directories created at start. Not used for storage. | No |
| `DB_URL` | Defined only. No database code exists. | No |
| `MAX_UPLOAD_BYTES` | Upload size limit in bytes (default 10485760) | No |
| `ALLOWED_MIME_PREFIXES`, `ALLOWED_EXTENSIONS` | Defined only. Extensions are fixed in `security.py`. | No |
| `API_KEY` | Defined only. Not checked on requests. | No |
| `RATE_LIMIT_PER_MINUTE`, `UPLOAD_RATE_LIMIT_PER_HOUR` | Defined only. No rate limiter exists. | No |
| `AI_CLASSIFIER_PATH` | Trained model path for predict (default `./app/ml_models/ai_classifier.joblib`) | No |
| `EMBEDDING_MODEL_NAME`, `PERPLEXITY_MODEL_NAME` | Defined only. The model names are fixed in code. | No |
| `DEFAULT_NGRAM_SIZE`, `DEFAULT_TOP_K_MATCHES`, `DEFAULT_SIMILARITY_THRESHOLD` | Defined only. Not read by the algorithms or routers. | No |
| `VITE_API_BASE_URL` | API base URL in the browser. Read at build time by Vite. Compose sets it at run time, where it has no effect. | No (default `http://localhost:8000`) |

Compose sets `APP_ENV`, `ALLOWED_ORIGINS`, `UPLOADS_DIR`, `INDEXES_DIR` and `MAX_UPLOAD_BYTES`, the same names as `backend/.env.example`. Its `ALLOWED_ORIGINS` adds `http://localhost:8080`, so the web image can call the API on port 8000. List settings (`ALLOWED_ORIGINS`, `ALLOWED_MIME_PREFIXES`, `ALLOWED_EXTENSIONS`) accept a comma-separated value or a JSON list.

## Continuous integration

| Workflow | Jobs | What runs |
|----------|------|-----------|
| `.github/workflows/ci.yml` | backend (Python 3.11 and 3.12) | `uv sync --extra dev`, `ruff check app tests`, `ruff format --check`, `mypy app`, trains the classifier (`python -m app.services.ai_detect.train`), `pytest` with `--cov-fail-under=80` |
| `.github/workflows/ci.yml` | frontend | `npm ci`, `npm run lint`, `npx tsc --noEmit`, `npx vitest run --coverage`, `npm run build` |
| `.github/workflows/ci.yml` | compose smoke | Builds the API image and the web image. Runs the API image alone and checks `/healthz`. It does not start Compose and does not check the web image. |
| `.github/workflows/security.yml` | gitleaks | Secret scan of the full history with `gitleaks/gitleaks-action` (blocking). Reviewed findings that are not secrets are pinned by fingerprint in `.gitleaksignore` (see R-23). |
| `.github/workflows/security.yml` | bandit, pip-audit, npm audit | Scans. bandit runs with `--exit-zero` and uploads SARIF to code scanning. pip-audit and npm audit end with `|| true`. None of the three fails the job on findings. |
| `.github/dependabot.yml` | Dependency update config | Read by GitHub, not by code |

**Evidence:** `README.md`, `Makefile`, `deploy/docker-compose.dev.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `frontend/vite.config.ts`, `backend/.env.example`, `frontend/.env.example`, `backend/app/config.py`, `backend/app/main.py`, `.github/workflows/ci.yml`, `.github/workflows/security.yml`, `.github/dependabot.yml`
