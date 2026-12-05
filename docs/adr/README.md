# Architecture Decision Records

ADRs use the Nygard format from [adr.github.io](https://adr.github.io/). The
blank template is [template.md](template.md). Records 0002 to 0006 were
backfilled from the code, so their dates are the earliest evidence in the repo.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | accepted | 2026-12-05 |
| [0002](0002-fastapi-backend-react-frontend.md) | Use FastAPI for the backend and React with Vite for the frontend | accepted | 2026-10-10 |
| [0003](0003-in-memory-document-store.md) | Keep documents and corpora in process memory | accepted | 2026-10-10 |
| [0004](0004-pluggable-similarity-algorithms.md) | Expose similarity algorithms through one protocol and registry | accepted | 2026-10-10 |
| [0005](0005-lexical-authenticity-classifier.md) | Classify authenticity with lexical features and a logistic regression pipeline | accepted | 2026-10-10 |
| [0006](0006-two-container-docker-deployment.md) | Ship as two Docker images with nginx in front of the SPA | accepted | 2026-10-10 |
