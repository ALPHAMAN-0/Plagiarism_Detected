# 3. Context and scope

The system has no user accounts. Its partners are the people who use the browser pages, the maintainers, and the Hugging Face Hub that serves model files.

## Business context

| Partner | Input to the system | Output from the system |
|---------|---------------------|------------------------|
| End user | Documents to check, a corpus name, the chosen algorithm, the document to classify | Matches with similarity scores, authenticity probabilities and features |
| Maintainer | Code, configuration, the labelled CSV (`backend/data/ai_train.csv`), the trained model file | Releases, CI results, the trained joblib file |
| Hugging Face Hub | Requests for `distilgpt2` and `all-MiniLM-L6-v2` on first use | Model files |

The [C4 Level 1 diagram](../03-c4-model/01-system-context.md) shows the same partners.

## Technical context

| Interface | Protocol / format | Channel | Where defined |
|-----------|-------------------|---------|---------------|
| Upload a document | HTTP POST, multipart, to `/api/v1/documents` | Browser to API Server | `backend/app/routers/documents.py` |
| Corpus | HTTP POST and GET on `/api/v1/corpus` | Browser to API Server | `backend/app/routers/corpus.py` |
| Detect | HTTP POST, JSON, to `/api/v1/analyses/detect` | Browser to API Server | `backend/app/routers/analyses.py` |
| Predict | HTTP POST, JSON, to `/api/v1/predict` | Browser to API Server | `backend/app/routers/predict.py` |
| Probes | HTTP GET on `/healthz` and `/readyz` | Any HTTP client | `backend/app/routers/health.py` |
| API docs | Swagger UI on `/api/docs`, off when `APP_ENV` is `production` | Browser | `backend/app/main.py` |
| Web API base URL | `VITE_API_BASE_URL`, default `http://localhost:8000` | Build-time setting in the browser bundle | `frontend/src/api/client.ts` |
| Model downloads | Hugging Face Hub through transformers and sentence-transformers | API Server to Hugging Face Hub | `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` |
| Trained model file | Local path from `AI_CLASSIFIER_PATH`, loaded with joblib | API Server to local disk | `backend/app/services/ai_detect/classifier.py` |

Environment variable names are listed in [§7](07-deployment-view.md). Values are not written in these docs.

## Scope

In scope: upload, corpus management, detection, authenticity prediction, the health probes, and the five browser pages that use them.

Out of scope in code: user accounts and login, saved history on the server, background jobs, and a database. The History page reads browser storage, but no code writes to it (see [§11](11-risks-and-technical-debt.md), R-11).

Not applicable: production hosting, monitoring and backups. The repository has no configuration for them.

**Evidence:** `backend/app/routers/`, `backend/app/main.py`, `backend/app/config.py`, `frontend/src/api/client.ts`, `frontend/src/pages/HistoryPage.tsx`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/algorithms/embeddings.py`, `backend/app/services/ai_detect/perplexity.py`
