# C4 Level 2: Container, Plagiarism_Detected

This diagram zooms into the system box. It shows the four runnable parts and the external system, and how they talk. The in-process document store is not a container: it lives inside the API Server and is shown at [Level 3](03-component.md).

```mermaid
flowchart TB
    user(["<b>End user</b><br/>[Person]"])
    maint(["<b>Maintainer</b><br/>[Person]"])
    subgraph boundary ["Plagiarism_Detected [Software System]"]
        web["<b>Web App</b><br/>[Container: React 18, Vite, TypeScript]<br/>Upload, detect, predict, corpus and history pages"]
        api["<b>API Server</b><br/>[Container: FastAPI on Python 3.12, uvicorn]<br/>Upload, corpus, similarity and authenticity endpoints"]
        model[("<b>Classifier Model File</b><br/>[Container: joblib file]<br/>Trained pipeline, read from AI_CLASSIFIER_PATH")]
        ls[("<b>Browser Local Storage</b><br/>[Container: localStorage]<br/>History entries under pd_history_v1, read only")]
    end
    hf["<b>Hugging Face Hub</b><br/>[External System]<br/>Model files for distilgpt2 and all-MiniLM-L6-v2"]

    user -->|"Uses in a browser<br/>[HTTP]"| web
    web -->|"Calls /api/v1 with JSON and multipart<br/>[HTTP]"| api
    web -->|"Reads history entries<br/>[localStorage API]"| ls
    api -->|"Reads the trained model at predict time<br/>[joblib file]"| model
    api -->|"Downloads model weights on first use<br/>[HTTPS] (inferred)"| hf
    maint -->|"Writes the trained model with make backend-train<br/>[Python CLI]"| model

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class user,maint c4person
    class web,api c4container
    class model,ls c4container
    class hf c4external
    style boundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| End user | Person | Browser | Uses the pages of the Web App. |
| Maintainer | Person | Python CLI | Trains the classifier and writes the model file. |
| Web App | Container (SPA) | React 18, Vite, TypeScript; served by nginx 1.27 in the web image | Shows five pages and calls the API. Runs in the browser. |
| API Server | Container (service) | FastAPI, Pydantic v2, uvicorn, Python 3.12 in the image | Validates uploads, extracts text, keeps documents and corpora in memory, runs detection and prediction. |
| Classifier Model File | Container (file) | joblib pickle | Optional trained scikit-learn pipeline. Absent in a clean checkout. |
| Browser Local Storage | Container (browser store) | `localStorage` | Holds the history key `pd_history_v1`. The History page reads it, but no code writes it. |
| Hugging Face Hub | External system | Model hosting | Supplies the two model files on first use. |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| End user | Web App | Uses the pages | HTTP in the browser |
| Web App | API Server | Uploads files, corpus, detect and predict requests. The base URL comes from `VITE_API_BASE_URL`, which defaults to `http://localhost:8000`. | HTTP, JSON and multipart |
| Web App | Browser Local Storage | Reads past entries on the History page | `localStorage` |
| API Server | Classifier Model File | Loads the trained model with `joblib`, once per path, when predict runs | Local file, path from `AI_CLASSIFIER_PATH` |
| API Server | Hugging Face Hub | Downloads `distilgpt2` (predict) and `all-MiniLM-L6-v2` (embeddings) on first use. See [ADR-0007](../04-adr/0007-load-language-models-from-hugging-face-hub.md). | HTTPS (inferred) |
| Maintainer | Classifier Model File | Runs `make backend-train`, which writes `app/ml_models/ai_classifier.joblib` | Python CLI |

In Docker Compose, nginx in the web image also proxies `/api/` to the API Server. The browser then reaches the API through port 8080. See [Deployment](05-deployment.md).

**Evidence:** `frontend/src/api/client.ts`, `frontend/src/pages/HistoryPage.tsx`, `backend/app/services/ai_detect/classifier.py`, `backend/app/config.py`, `backend/app/services/ai_detect/train.py`, `frontend/nginx.conf`, `Makefile`
