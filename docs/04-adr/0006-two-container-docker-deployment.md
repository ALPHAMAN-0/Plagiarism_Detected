---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Ship as two Docker images with nginx in front of the SPA

## Context and Problem Statement

The backend is a Python service and the frontend is a static build. `deploy/docker-compose.dev.yml` builds one image from `backend/` and one from `frontend/`. The frontend image serves the built files with nginx, which also proxies `/api/` to the `api` service. The CI workflow builds both images and checks `/healthz` on the API image. How should the two parts be packaged and run?

## Decision Drivers

* Each part has its own build toolchain (Python and Node)
* Each part should be rebuilt and tested on its own
* The browser should get security headers and a single-page fallback

## Considered Options

* Two images: an API image and a web image, with nginx in the web image
* One image that runs both processes
* Serve the frontend from the API with FastAPI static files

## Decision Outcome

Chosen option: "Two images: an API image and a web image, with nginx in the web image", because each part is built with its own toolchain and tested on its own in CI, and nginx already gives the SPA fallback and the security headers.

We build two images: an API image from `backend/Dockerfile` (Python 3.12 slim, multi-stage, non-root user `app`) and a web image from `frontend/Dockerfile` (Node 20 build, nginx 1.27 Alpine runtime, non-root user `app`). Compose runs both and sets health checks.

### Consequences

* Good, because the web image has security headers and an SPA fallback in `frontend/nginx.conf`.
* Good, because each image can be rebuilt and tested on its own in CI.
* Bad, because the browser calls the API through an absolute base URL (`VITE_API_BASE_URL`), which is set at build time. Compose sets it at run time, so it has no effect (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md), R-07).
* Bad, because the backend image copies a `scripts/` directory that is not in this repository, so the build fails until the line is removed (R-05). Fixed on 2026-12-15: the line was removed.

### Confirmation

`deploy/docker-compose.dev.yml` defines the health checks and the start order. The compose smoke job in `.github/workflows/ci.yml` builds both images and checks `/healthz` on the API image. It does not start the stack or check the web image.

## Pros and Cons of the Options

### One image that runs both processes

* Good, because there is one image to publish.
* Bad, because two processes need a supervisor (inferred: the reason is not in the repository).

### Serve the frontend from the API with FastAPI static files

* Good, because it is one process and one origin.
* Bad, because the API code would serve the SPA, and the nginx config already handles the fallback and the headers (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `deploy/docker-compose.dev.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `.github/workflows/ci.yml`. The earliest git evidence is 2026-10-10, the date of the commit that adds the Dockerfiles and compose file (`1df25c6`). The original reasoning was not recorded; points marked (inferred) are reconstructed.
