# 8. Crosscutting concepts

## Configuration
- `backend/app/config.py` defines a `Settings` class (pydantic-settings). It reads `.env` from the
  working directory and the process environment. Names are case-insensitive, and unknown names are
  ignored.
- `get_settings()` is cached with `lru_cache`. The helper `reset_settings_cache()` exists for tests,
  but the test fixtures in `backend/tests/conftest.py` do not call it (inferred from the fixtures).
- Directory settings are created when `Settings` is built.
- Secrets are not committed. `backend/.env.example` and `frontend/.env.example` hold only placeholder
  names and safe defaults. The `.gitignore` excludes `.env.*.local` and key files (see risks).

## Input validation
- Request bodies use Pydantic models with `extra="forbid"` (`backend/app/schemas/__init__.py`).
  Rules include: `top_k` from 1 to 50, `threshold` from 0 to 1, corpus `name` from 1 to 120
  characters, and `algorithm` as one of four literals.
- Uploads go through `backend/app/services/security.py`. It normalises the filename (NFKC), keeps only
  the last path part, rejects dotfiles, allows only `.pdf`, `.txt` and `.docx`, and caps size.
- The frontend checks extension and 10 MB before upload (`frontend/src/components/FileDropzone.tsx`).
  The backend check is the real one.

## Error handling
- Expected errors use `HTTPException`. Codes used: 400, 404, 409 and 413. Code also returns 422 from
  schema validation. The 415 branch in the documents router exists, but the ingest code only raises
  for an unknown extension, which was already rejected with 400.
- `backend/app/main.py` registers a catch-all handler. It logs the exception type and message, then
  returns `{"error": "internal_error", "message": "An unexpected error occurred."}` with status 500.
- The frontend `apiFetch` turns a non-2xx response into an `ApiError` with the `detail` text.
  `ErrorBoundary` shows a fallback view when rendering fails.

## Logging
- `main.py` configures `structlog` and the standard `logging` module at startup, from `LOG_LEVEL`.
  The renderer is the console renderer, not JSON, although a comment says "JSON-friendly".
- The document router does not log file content. The detect service logs the algorithm name and
  counts.

## Persistence
- Documents and corpora live in `DocumentStore` in memory. They are lost on restart. See
  [ADR-0003](../adr/0003-in-memory-document-store.md).
- Uploaded bytes are not written to disk. The `safe_join` path guard exists in `security.py` and is
  tested, but no router calls it.
- The browser stores history under the key `pd_history_v1`. The History page reads it, but no page
  writes it.

## Security
- CORS allows only listed origins, with GET, POST, DELETE and OPTIONS, and no credentials. Defaults
  are `http://localhost:5173` and `http://localhost:3000`.
- Snippets are HTML-escaped by `escape_html` in `reporting.py`. The frontend renders text nodes and
  does not use `dangerouslySetInnerHTML`.
- nginx sets `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy`.
- Not implemented, although `SECURITY.md` describes them: optional `X-API-Key` checks, rate limits,
  and MIME sniffing with `python-magic`. See [11](11-risks-and-technical-debt.md).
- The API docs page is off when `APP_ENV` is `production`.

## Testing
- Backend: pytest with `backend/tests/conftest.py`, which builds an isolated app per test.
  Unit suites live in `backend/tests/unit/`. Integration tests live in `backend/tests/integration/`.
- Frontend: Vitest with jsdom and Testing Library. Setup is in `frontend/src/tests/setup.ts`.

## Internationalisation
Not applicable: the UI has English strings only, and no i18n library is in use.
