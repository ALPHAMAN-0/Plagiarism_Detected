# C4 model: architecture diagrams

The C4 model (https://c4model.com, by Simon Brown) shows the architecture as a set of maps at different zoom levels, like Google Maps. Each level answers a different question for a different reader.

| Level | Diagram | Page | Shows | Audience |
|-------|---------|------|-------|----------|
| 1 | System Context | [01-system-context.md](01-system-context.md) | The system as one box, its users and the external systems it talks to | Everyone |
| 2 | Container | [02-container.md](02-container.md) | The runnable parts (web app, API server, model file, browser storage) and how they talk | Technical people |
| 3 | Component | [03-component.md](03-component.md) | The main parts inside the API server and the web app | Developers |
| 4 | Code | [04-code.md](04-code.md) | The in-memory domain model (dataclasses) | Developers |
| + | Deployment | [05-deployment.md](05-deployment.md) | Where the containers run: Docker Compose and a local run | Developers, operators |

A "container" in C4 is anything that runs or stores data separately. It is not the same as a Docker container.

## Legend

```mermaid
flowchart LR
    p(["<b>Person</b>"])
    s["<b>Software system</b><br/>this one"]
    c["<b>Container</b>"]
    k["<b>Component</b>"]
    x["<b>External system</b>"]
    d[("<b>Data store</b>")]
    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class p c4person
    class s c4system
    class c,d c4container
    class k c4component
    class x c4external
```

## Notation rules

1. **Every element** shows its name, its type in brackets, its technology (for containers and components) and a one-line responsibility.
2. **Every arrow** points one way and has a label: a verb phrase plus the protocol or technology.
3. **Every diagram** has a heading that says its level and scope.
4. **At most about 15–20 elements** per diagram. Larger areas are split.
5. **Same names everywhere:** in all levels, in arc42, in ADRs and in the RTM. The names are listed in [arc42 §3](../02-arc42/03-context-and-scope.md) and [arc42 §5](../02-arc42/05-building-block-view.md).
6. **Only what exists.** Every element and arrow is backed by code or config. Platform behaviour that the code relies on (for example the browser running the bundle) is marked `(inferred)`.

## Names used in every level

| Name | Kind | Level |
|------|------|-------|
| End user | Person (role) | 1 |
| Maintainer | Person (role) | 1 |
| Plagiarism_Detected | Software system | 1 |
| Hugging Face Hub | External system | 1 |
| Web App | Container: React single-page app, served by nginx in Compose | 2 |
| API Server | Container: FastAPI on Python 3.12 | 2 |
| Classifier Model File | Container: joblib file at `AI_CLASSIFIER_PATH` | 2 |
| Browser Local Storage | Container: `localStorage` in the browser | 2 |
| Documents Router, Corpus Router, Analyses Router, Predict Router, Health Router | Components of the API Server | 3 |
| Security Service, Ingest Service, Chunking Service, Document Store, Detect Service, Algorithm Registry, Similarity Algorithms, Reporting Service, Authenticity Classifier, Feature Extractor, Perplexity Scorer | Components of the API Server | 3 |
| Router, App Shell, Pages, Components, Upload Hook, API Client | Components of the Web App | 3 |

**Evidence:** `backend/app/main.py`, `backend/app/routers/`, `backend/app/services/`, `frontend/src/`, `frontend/nginx.conf`, `deploy/docker-compose.dev.yml`
