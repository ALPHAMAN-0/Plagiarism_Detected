# C4 deployment diagram: Docker Compose and local run

This supplementary diagram shows where the containers run. It is drawn only from deployment evidence in the repository: `deploy/docker-compose.dev.yml`, the two Dockerfiles, and the README run steps. The repository has no production hosting configuration, so production is not drawn.

## Docker Compose (development file)

```mermaid
flowchart TB
    browser(["<b>Browser</b><br/>[Person's device]"])
    hf["<b>Hugging Face Hub</b><br/>[External System]"]
    subgraph host ["Docker host [Deployment node: Docker Compose]"]
        subgraph webNode ["web service [Deployment node: nginx:1.27-alpine]"]
            webI["<b>Web App</b><br/>[Container: nginx serving the built SPA]<br/>Port 8080, /healthz, proxies /api/"]
        end
        subgraph apiNode ["api service [Deployment node: python:3.12-slim]"]
            apiI["<b>API Server</b><br/>[Container: uvicorn app.main:app]<br/>Port 8000, /healthz"]
        end
        vol[("<b>Backend data folder</b><br/>[Container: bind mount backend/data at /app/data]<br/>No uploads are written here")]
    end

    browser -->|"Opens the app on port 8080<br/>[HTTP]"| webI
    browser -->|"Calls the API on port 8000 (inferred, see risk R-07)<br/>[HTTP]"| apiI
    webI -->|"Proxies /api/ to http://api:8000<br/>[HTTP]"| apiI
    apiI -->|"Mounted volume"| vol
    apiI -->|"Downloads model weights on first use<br/>[HTTPS] (inferred)"| hf

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class webI,apiI,vol c4container
    class hf c4external
    style host fill:none,stroke:#444444
    style webNode fill:none,stroke:#444444
    style apiNode fill:none,stroke:#444444
```

| Item | Value | Source |
|------|-------|--------|
| Start command | `docker compose -f deploy/docker-compose.dev.yml up --build` | `README.md` |
| API image | Built from `backend/`, tag `pd/api:dev` | `deploy/docker-compose.dev.yml` |
| Web image | Built from `frontend/`, tag `pd/web:dev` | `deploy/docker-compose.dev.yml` |
| Published ports | 8000 (API), 8080 (web) | `deploy/docker-compose.dev.yml` |
| Start order | The web service waits for the API health check | `deploy/docker-compose.dev.yml` |
| Runtime users | Both images run as UID 1000 (`app`) | `backend/Dockerfile`, `frontend/Dockerfile` |

## Local run without Docker

```mermaid
flowchart LR
    dev(["<b>Developer</b><br/>[Person]"])
    subgraph local ["Developer machine [Deployment node: local shell]"]
        vite["<b>Vite dev server</b><br/>[Container: npm run dev]<br/>Port 5173"]
        uv["<b>Uvicorn</b><br/>[Container: uv run uvicorn app.main:app --reload]<br/>Port 8000"]
        store[("<b>Document Store</b><br/>[Component: process memory]<br/>Lost on restart")]
    end

    dev -->|"Opens http://localhost:5173<br/>[HTTP]"| vite
    vite -->|"Serves the SPA, which calls VITE_API_BASE_URL<br/>[HTTP]"| uv
    uv -->|"Holds state in"| store

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    class dev c4person
    class vite,uv c4container
    class store c4component
    style local fill:none,stroke:#444444
```

The default API base URL is `http://localhost:8000`. The Vite `/api` proxy exists in `frontend/vite.config.ts`, but the client does not use relative paths, so the proxy is not used by default (inferred).

**Evidence:** `deploy/docker-compose.dev.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `frontend/vite.config.ts`, `frontend/src/api/client.ts`, `README.md`
