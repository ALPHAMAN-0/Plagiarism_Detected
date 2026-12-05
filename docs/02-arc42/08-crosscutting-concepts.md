# 8. Crosscutting concepts

These concepts apply across the code. Each one lists how it works and where.

## Configuration

- `backend/app/config.py` defines a `Settings` class (pydantic-settings). It reads `.env` from the working directory and the process environment. Names are case-insensitive, and unknown names are ignored.
- `get_settings()` is cached with `lru_cache`. `reset_settings_cache()` exists for tests, but the fixtures in `backend/tests/conftest.py` reset only the document store (inferred from the fixtures).
- The directory settings are created when `Settings` is built.
- The frontend reads one build-time variable, `VITE_API_BASE_URL`, through `import.meta.env`.
- Secrets are not committed in the current tree. `backend/.env.example` and `frontend/.env.example` hold names and safe defaults only. The `.gitignore` has no `.env` entry (see [§11](11-risks-and-technical-debt.md), R-10 and R-23).

## Input validation

- Request bodies use Pydantic models with `extra="forbid"` (`backend/app/schemas/__init__.py`). Rules: `top_k` 1 to 50, `threshold` 0 to 1, corpus `name` 1 to 120 characters, and `algorithm` one of four literals.
- Uploads go through `backend/app/services/security.py`. `safe_filename` normalises the name (NFKC), keeps only the last path part, rejects dotfiles, replaces characters outside `[\w.-]`, and rejects an empty result. `validate_extension` allows `.pdf`, `.txt` and `.docx` only. `validate_size` caps the size.
- The frontend checks the extension and the 10 MB limit before upload (`frontend/src/components/FileDropzone.tsx`). The backend check is the real one.
- The MIME check that `SECURITY.md` describes (`python-magic`) is not in the code (R-03).

## Error handling

- Expected errors raise `HTTPException`. The codes in use are **400** (filename, extension), **404** (unknown document), **409** (empty corpus), **413** (size), **415** (a parser library is missing), **422** (schema validation, unknown algorithm, or a corpus document with no text).
- `backend/app/main.py` registers a catch-all handler for `Exception`. It logs the exception type and message, and returns `{"error": "internal_error", "message": "An unexpected error occurred."}` with status **500**. No traceback reaches the response.
- The frontend `apiFetch` turns a non-2xx response into an `ApiError` with the `detail` text. `ErrorBoundary` shows a fallback view when rendering fails.

## Logging

- `main.py` configures `structlog` and the standard `logging` module at startup, from `LOG_LEVEL`. The renderer is the console renderer, not JSON, although a comment says "JSON-friendly".
- The documents router does not log file content. The detect service logs the algorithm name and the counts. The classifier logs load and predict failures as warnings.

## Persistence

- Documents and corpora live in `DocumentStore` in memory. They are lost on restart. See [ADR-0003](../04-adr/0003-in-memory-document-store.md).
- Uploaded bytes are not written to disk. The `safe_join` path guard exists in `security.py` and is tested. Only `vector_index.py` calls it, and no router uses the vector index.
- The browser stores history under the key `pd_history_v1`. The History page reads it, but no code writes it.

## Security

- CORS allows only listed origins, with GET, POST, DELETE and OPTIONS, and no credentials. The defaults are `http://localhost:5173` and `http://localhost:3000`.
- Snippets are HTML-escaped by `escape_html` in `backend/app/services/security.py` and cut to 240 characters in `reporting.py`. The frontend renders text nodes and does not use `dangerouslySetInnerHTML`. No backend test covers `escape_html` (see [RTM](../05-rtm/README.md#non-functional-requirements), NFR-01).
- nginx sets `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy`.
- Not implemented, although `SECURITY.md` describes them: optional `X-API-Key` checks, rate limits, and MIME sniffing with `python-magic` (see [RTM](../05-rtm/README.md#non-functional-requirements), NFR-07 and NFR-08).
- The API docs page is off when `APP_ENV` is `production`.
- The trained model is loaded with `joblib`, which reads a pickle. The path comes from settings, not from a request, so the input does not reach the loader (see R-16).

## Testing

- Backend: pytest with `backend/tests/conftest.py`. It builds an app per test and resets the document store. Unit suites live in `backend/tests/unit/`. Integration tests live in `backend/tests/integration/`.
- Frontend: Vitest with jsdom and Testing Library. Setup is in `frontend/src/tests/setup.ts`.
- Coverage numbers come from CI only. This documentation set did not run the tests.

## Internationalisation

Not applicable: the UI has English strings only, and no i18n library is in use.

**Evidence:** `backend/app/config.py`, `backend/app/schemas/__init__.py`, `backend/app/services/security.py`, `backend/app/services/ingest.py`, `backend/app/services/reporting.py`, `backend/app/services/document_store.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/main.py`, `backend/app/routers/documents.py`, `backend/tests/conftest.py`, `frontend/src/components/FileDropzone.tsx`, `frontend/src/pages/HistoryPage.tsx`, `frontend/src/tests/setup.ts`
