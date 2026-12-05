# ADR-0006: Ship as two Docker images with nginx in front of the SPA

**Date**: 2026-10-10
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. The date is the earliest evidence: the phase table in `THINKING_PATTERN.md` dates the
hardening phase, which added CI and Docker, to 2026-10-10.

## Context
The backend is a Python service and the frontend is a static build. `deploy/docker-compose.dev.yml`
builds one image from `backend/` and one from `frontend/`. The frontend image serves the built files
with nginx, which also proxies `/api/` to the `api` service. The CI workflow builds both images and
checks `/healthz` on the API image.

## Decision
We build two images: an API image from `backend/Dockerfile` (Python 3.12 slim, multi-stage, non-root
user `app`) and a web image from `frontend/Dockerfile` (Node 20 build, nginx 1.27 Alpine runtime,
non-root user `app`). Compose runs both and sets health checks.

## Alternatives Considered
### Alternative 1: One image that runs both processes
- **Pros**: One image to publish.
- **Cons**: Two processes need a supervisor.
- **Why not**: Not stated in the repo (inferred). The root `README.md` mentions Docker but not the
  reason.

### Alternative 2: Serve the frontend from the API with FastAPI static files
- **Pros**: One process and one origin.
- **Cons**: The API code would serve the SPA.
- **Why not**: Not stated in the repo (inferred). The nginx config already handles SPA fallback and
  security headers.

## Consequences
### Positive
- The web image has security headers and an SPA fallback in `frontend/nginx.conf`.
- Each image can be rebuilt and tested on its own in CI.

### Negative
- The browser calls the API through an absolute base URL (`VITE_API_BASE_URL`), which is set at build
  time. Compose sets it at run time, so it has no effect. See
  [../architecture/07-deployment-view.md](../architecture/07-deployment-view.md).

### Risks
- The backend image copies a `scripts/` directory that is not in this repo. A build would fail until
  the line is removed or the folder is added (static reading, not built here).
