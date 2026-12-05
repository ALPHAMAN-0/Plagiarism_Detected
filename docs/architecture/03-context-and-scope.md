# 3. Context and scope

## Business context

| Partner | Input to the system | Output from the system |
| --- | --- | --- |
| End user | Documents to check, a corpus name, the chosen algorithm | Matches with similarity scores, authenticity probabilities |
| Repository maintainers | Code, configuration, trained model file | Releases and CI results |
| Hugging Face Hub | Model files for `distilgpt2` and `all-MiniLM-L6-v2` on first use | Model weights |

## Technical context

```mermaid
flowchart LR
  user["End user in a browser"]
  spa["React single-page app"]
  api["FastAPI backend under /api/v1"]
  store["In-process document and corpus store"]
  model["Optional trained joblib file"]
  hf["Hugging Face Hub"]

  user -->|"HTTPS or HTTP"| spa
  spa -->|"JSON and multipart over HTTP"| api
  api --> store
  api -->|"read at predict time"| model
  api -->|"first use only"| hf
```

## Interfaces

| Interface | Protocol | Where defined |
| --- | --- | --- |
| Upload a document | HTTP POST multipart to `/api/v1/documents` | `backend/app/routers/documents.py` |
| Corpus | HTTP POST and GET on `/api/v1/corpus` | `backend/app/routers/corpus.py` |
| Detect | HTTP POST JSON to `/api/v1/analyses/detect` | `backend/app/routers/analyses.py` |
| Predict | HTTP POST JSON to `/api/v1/predict` | `backend/app/routers/predict.py` |
| Probes | HTTP GET on `/healthz` and `/readyz` | `backend/app/routers/health.py` |
| API docs | Swagger UI on `/api/docs`, off in production | `backend/app/main.py` |
| Model downloads | Hugging Face Hub, through the transformers and sentence-transformers libraries | `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` |
| Trained model file | Local path from `AI_CLASSIFIER_PATH`, loaded with joblib | `backend/app/services/ai_detect/classifier.py` |

## Scope
In scope: upload, corpus management, detection, prediction, and the frontend pages for them.

Out of scope in code: user accounts, saved history on the server, background jobs, and a database.
The History page reads browser storage, but nothing writes to it yet. See
[11-risks-and-technical-debt.md](11-risks-and-technical-debt.md).
