# ADR-0003: Keep documents and corpora in process memory

**Date**: 2026-10-10
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. The date is the earliest evidence: the phase table in `THINKING_PATTERN.md` dates the
detect and reporting phase to 2026-10-10.

## Context
Uploaded documents and reference corpora are needed across several API calls: upload, then
add to corpus, then detect. `backend/app/services/document_store.py` says that for the MVP it keeps
state in memory keyed by UUID, and that "a real deployment would back this with SQLite or
Postgres". The settings also define `DB_URL` and the dependencies include SQLAlchemy and
aiosqlite, but no code uses them. The Docker setup mounts `backend/data` as a volume.

## Decision
We keep documents and corpus entries in a thread-safe, process-wide `DocumentStore` singleton.
Nothing is written to a database. Data is lost when the process restarts.

## Alternatives Considered
### Alternative 1: SQLite through SQLAlchemy and aiosqlite
- **Pros**: Data survives restarts. The dependencies and the `DB_URL` setting are already present.
- **Cons**: The schema, migrations and session handling would need to be written.
- **Why not**: The code says the store is an MVP. The database was not wired in (inferred).

### Alternative 2: Write uploads to disk with UUID file names
- **Pros**: Files survive restarts. `SECURITY.md` describes this design.
- **Cons**: Needs disk cleanup and path checks on every read.
- **Why not**: Not implemented. `SECURITY.md` describes it, but the code keeps the text in memory.

## Consequences
### Positive
- No database to run for local use. Startup is simple.
- The store is easy to replace behind its small method set (`add_document`, `get_document`,
  `add_corpus`, `list_corpora`, `all_corpus_chunks`).

### Negative
- All documents and corpora are lost on restart.
- Memory grows with every upload. There is no cap on documents or corpora.

### Risks
- Memory exhaustion on a long-running server. See
  [../architecture/11-risks-and-technical-debt.md](../architecture/11-risks-and-technical-debt.md).
- Multiple API workers would each have their own store. The Dockerfile runs a single `uvicorn` process (inferred from the command, not tested).
