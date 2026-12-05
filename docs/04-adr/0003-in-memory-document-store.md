---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Keep documents and corpora in process memory

## Context and Problem Statement

Uploaded documents and reference corpora are needed across several API calls: upload, then add to a corpus, then detect. `backend/app/services/document_store.py` says that for the MVP it keeps state in memory keyed by UUID, and that "a real deployment would back this with SQLite or Postgres". The settings define `DB_URL`, and the dependencies include SQLAlchemy and aiosqlite, but no code uses them. The Docker setup mounts `backend/data` as a volume.

## Decision Drivers

* No database to install or run for local use
* Simple startup and a small surface to test
* The store should stay easy to replace later

## Considered Options

* Keep documents and corpora in a process-wide, in-memory store
* SQLite through SQLAlchemy and aiosqlite
* Write uploads to disk with UUID file names

## Decision Outcome

Chosen option: "Keep documents and corpora in a process-wide, in-memory store", because it needs no database for local use, and its small method set (`add_document`, `get_document`, `add_corpus`, `list_corpora`, `all_corpus_chunks`) keeps a later replacement simple. Nothing is written to a database, and the data is lost when the process restarts.

### Consequences

* Good, because there is no database to run for local use, and startup is simple.
* Good, because the store is small and easy to replace behind its method set.
* Bad, because all documents and corpora are lost on restart.
* Bad, because memory grows with every upload, and there is no cap on documents or corpora (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md), R-01).

### Confirmation

`backend/app/services/document_store.py` is the only place that holds documents and corpora. The packages `backend/app/db/` and `backend/app/models/` are empty. The test fixtures call `reset_store()` between tests (`backend/tests/conftest.py`).

## Pros and Cons of the Options

### SQLite through SQLAlchemy and aiosqlite

* Good, because data survives restarts. The dependencies and the `DB_URL` setting are already present.
* Bad, because the schema, migrations and session handling would need to be written (inferred: the database was not wired in for the MVP).

### Write uploads to disk with UUID file names

* Good, because files survive restarts. `SECURITY.md` describes this design.
* Bad, because it needs disk cleanup and path checks on every read. It is not implemented: the code keeps the text in memory.

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `backend/app/services/document_store.py`, `backend/app/config.py`, `backend/pyproject.toml`, `deploy/docker-compose.dev.yml`, `backend/Dockerfile`. The earliest git evidence is 2026-10-10, the date of the first backend commits that add the store. The original reasoning was not recorded; points marked (inferred) are reconstructed. Risks: several API workers would each have their own store (see R-20). The Dockerfile runs one `uvicorn` process (inferred from the command, not tested).
