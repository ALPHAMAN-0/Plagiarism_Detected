# Requirements Traceability Matrix

The requirements come from four kinds of source, in this order of trust: the README feature list and quick start; the security policy in `SECURITY.md`; the test-driven build plan in `.claude/tdd/plagiarism-detected-build.tdd.md`; and behaviour that the code clearly implements (rows marked `Inferred from code`). The matrix was traced against the code at commit `e28a478`, on 2026-12-06. Rows describe the code, not whether the tests pass: this matrix never runs them.

**Status legend:** `Implemented` (code exists and does what the requirement says) · `Partial` (some of it exists) · `Not implemented` (stated but missing in code) · `Unverified` (code exists, but reading it cannot tell whether it works) · `Removed` (dropped, kept for history).

Paths are relative to the repository root. Design links point to the arc42 sections (`§`) and to the ADRs.

## Functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| FR-01 | A user uploads a TXT, PDF or DOCX file and gets a document ID, size and chunk count. | `README.md` | [§5](../02-arc42/05-building-block-view.md), [§6](../02-arc42/06-runtime-view.md), [ADR-0003](../04-adr/0003-in-memory-document-store.md) | `backend/app/routers/documents.py`, `backend/app/services/ingest.py` | `backend/tests/integration/test_api_flow.py` (TXT upload), `backend/tests/unit/test_ingest.py` (TXT decoding and extension list). No test extracts text from a real PDF or DOCX. | Implemented |
| FR-02 | Uploads are checked for extension, size (10 MB) and unsafe filenames, and rejected with 400 or 413. | `SECURITY.md` | [§8](../02-arc42/08-crosscutting-concepts.md#input-validation) | `backend/app/routers/documents.py`, `backend/app/services/security.py` | `backend/tests/unit/test_ingest.py`, `backend/tests/integration/test_api_flow.py` (oversized and path traversal) | Implemented |
| FR-03 | A user adds an uploaded document to a named reference corpus, and lists the corpora. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§5](../02-arc42/05-building-block-view.md), [ADR-0003](../04-adr/0003-in-memory-document-store.md) | `backend/app/routers/corpus.py`, `backend/app/services/document_store.py`, `backend/app/services/chunking.py` | `backend/tests/integration/test_api_flow.py`, `backend/tests/unit/test_chunking.py` | Implemented |
| FR-04 | A user checks a document against the corpus with one of four algorithms: Jaccard, TF-IDF, embeddings or winnowing. | `README.md` | [§4](../02-arc42/04-solution-strategy.md), [§5](../02-arc42/05-building-block-view.md), [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md) | `backend/app/routers/analyses.py`, `backend/app/services/detect_service.py`, `backend/app/services/algorithms/registry.py`, `backend/app/services/algorithms/jaccard.py`, `backend/app/services/algorithms/tfidf.py`, `backend/app/services/algorithms/embeddings.py`, `backend/app/services/algorithms/winnowing.py` | `backend/tests/unit/test_algorithms.py`, `backend/tests/integration/test_api_flow.py` | Implemented |
| FR-05 | Detection returns ranked matches with a chunk index, a corpus index, a similarity value, a snippet and a summary. `top_k` and `threshold` are honoured. | `README.md` | [§6](../02-arc42/06-runtime-view.md), [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md) | `backend/app/services/algorithms/base.py`, `backend/app/services/reporting.py`, `backend/app/schemas/__init__.py` | `backend/tests/unit/test_algorithms.py` (match objects, threshold filter) | Implemented |
| FR-06 | Detection returns 404 for an unknown document, 409 for an empty corpus and 422 for an unknown algorithm. | `Inferred from code` | [§6](../02-arc42/06-runtime-view.md) | `backend/app/routers/analyses.py`, `backend/app/schemas/__init__.py` | `backend/tests/integration/test_api_flow.py` (`test_detect_rejects_unknown_document`, `test_detect_rejects_unknown_algorithm`, `test_detect_rejects_when_corpus_empty`) | Implemented |
| FR-07 | Prediction returns probabilities for `human`, `ai` and `plagiarised`, the label, the features and the model version. | `README.md` | [§6](../02-arc42/06-runtime-view.md), [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md) | `backend/app/routers/predict.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/features.py` | `backend/tests/unit/test_ai_detect.py`, `backend/tests/integration/test_api_flow.py` (`test_predict_returns_three_class_probabilities`) | Implemented |
| FR-08 | A maintainer trains the three-class classifier from a labelled CSV and writes a joblib file. | `Makefile` | [§7](../02-arc42/07-deployment-view.md), [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md) | `backend/app/services/ai_detect/train.py`, `backend/data/ai_train.csv` | `backend/tests/unit/test_trained_model.py` (the other tests skip until the joblib file exists; the file-exists test fails until then, see [§11](../02-arc42/11-risks-and-technical-debt.md) R-22) | Partial |
| FR-09 | The API has liveness (`/healthz`) and readiness (`/readyz`) endpoints. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§7](../02-arc42/07-deployment-view.md) | `backend/app/routers/health.py` | `backend/tests/unit/test_health.py` | Implemented |
| FR-10 | The Detect page lets a user upload a file, pick an algorithm, run detection and see the score and matches. | `README.md` | [§5](../02-arc42/05-building-block-view.md), [§6](../02-arc42/06-runtime-view.md) | `frontend/src/pages/DetectPage.tsx`, `frontend/src/components/AlgorithmPicker.tsx`, `frontend/src/components/ScoreCard.tsx`, `frontend/src/components/MatchHighlight.tsx`, `frontend/src/api/analyses.ts` | None (no automated test for the page). Component tests exist in `frontend/src/components/AlgorithmPicker.test.tsx` and `frontend/src/components/MatchHighlight.test.tsx`. | Implemented |
| FR-11 | The Predict page lets a user upload a file and see the verdict, probability bars and features. | `README.md` | [§5](../02-arc42/05-building-block-view.md), [§6](../02-arc42/06-runtime-view.md) | `frontend/src/pages/PredictPage.tsx`, `frontend/src/components/ProbBar.tsx`, `frontend/src/components/ScoreCard.tsx`, `frontend/src/api/predict.ts` | None (no automated test for the page). Component tests exist in `frontend/src/components/ProbBar.test.tsx` and `frontend/src/components/ScoreCard.test.tsx`. | Implemented |
| FR-12 | The Corpus page lets a user upload a file, give it a name and add it to the corpus. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§5](../02-arc42/05-building-block-view.md) | `frontend/src/pages/CorpusPage.tsx`, `frontend/src/api/predict.ts` | None (no automated test) | Implemented |
| FR-13 | The History page lists past analyses that were saved in browser storage. | `THINKING_PATTERN.md` | [§5](../02-arc42/05-building-block-view.md), [§11](../02-arc42/11-risks-and-technical-debt.md) | `frontend/src/pages/HistoryPage.tsx` | None (no automated test). No code writes the storage key `pd_history_v1`. | Partial |
| FR-14 | The browser rejects unsupported file types and files over 10 MB before upload. | `Inferred from code` | [§8](../02-arc42/08-crosscutting-concepts.md#input-validation) | `frontend/src/components/FileDropzone.tsx` | `frontend/src/components/FileDropzone.test.tsx` | Implemented |
| FR-15 | Adding a document to a corpus returns 404 for an unknown document and 422 when the document has no extractable text. | `Inferred from code` | [§6](../02-arc42/06-runtime-view.md), [§5](../02-arc42/05-building-block-view.md) | `backend/app/routers/corpus.py` | None (no automated test for these two responses) | Implemented |
| FR-16 | Prediction falls back to the heuristic classifier (`heuristic-v1`) when no trained model file exists or loads. | `Inferred from code` | [§6](../02-arc42/06-runtime-view.md), [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md) | `backend/app/services/ai_detect/classifier.py` | `backend/tests/unit/test_ai_detect.py` (calls `predict_proba` with an empty model path) | Implemented |
| FR-17 | Each match in a detection report shows a snippet of at most 240 characters. | `Inferred from code` | [§8](../02-arc42/08-crosscutting-concepts.md#security), [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md) | `backend/app/services/reporting.py`, `backend/app/services/algorithms/jaccard.py` | None (no automated test) | Implemented |

## Non-functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| NFR-01 | Report snippets are HTML-escaped on the backend. The frontend renders them as text and never as HTML. | `SECURITY.md` | [§8](../02-arc42/08-crosscutting-concepts.md#security), [§10](../02-arc42/10-quality-requirements.md) | `backend/app/services/reporting.py`, `backend/app/services/security.py`, `frontend/src/components/MatchHighlight.tsx` | `frontend/src/components/MatchHighlight.test.tsx` (frontend only). No backend test covers `escape_html`. | Implemented |
| NFR-02 | Uploaded text stays on the host. Analysis calls no third-party API. | `SECURITY.md` | [§3](../02-arc42/03-context-and-scope.md), [§2](../02-arc42/02-architecture-constraints.md), [ADR-0005](../04-adr/0005-lexical-authenticity-classifier.md), [ADR-0007](../04-adr/0007-load-language-models-from-hugging-face-hub.md) | `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` | None (no automated test). The two model files are downloaded from Hugging Face on first use. | Partial |
| NFR-03 | Winnowing stays fast on large texts. | `README.md` | [§10](../02-arc42/10-quality-requirements.md) | `backend/app/services/algorithms/winnowing.py` | None (no automated test, no benchmark) | Unverified |
| NFR-04 | Lint, type check, tests with an 80% coverage gate and a frontend build run in CI. | `.github/workflows/ci.yml` | [§7](../02-arc42/07-deployment-view.md), [§10](../02-arc42/10-quality-requirements.md) | `backend/pyproject.toml`, `frontend/package.json` | `.github/workflows/ci.yml` (a gate, not a test file) | Implemented |
| NFR-05 | The app runs as two containers with health checks and non-root users. Compose starts the stack. | `deploy/docker-compose.dev.yml` | [§7](../02-arc42/07-deployment-view.md), [ADR-0006](../04-adr/0006-two-container-docker-deployment.md) | `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `deploy/docker-compose.dev.yml` | `.github/workflows/ci.yml` (compose smoke job checks the API `/healthz` only) | Partial |
| NFR-06 | Dependencies and secrets are scanned in CI. | `SECURITY.md` | [§7](../02-arc42/07-deployment-view.md), [§11](../02-arc42/11-risks-and-technical-debt.md) | `.github/workflows/security.yml` | None (no automated test). Bandit, pip-audit and npm audit end with `|| true`. | Partial |
| NFR-07 | When `API_KEY` is set, requests must send a valid `X-API-Key` header. | `SECURITY.md` | [§8](../02-arc42/08-crosscutting-concepts.md#security), [§11](../02-arc42/11-risks-and-technical-debt.md) | `backend/app/config.py` (setting only). `backend/app/main.py` allows the header in CORS but does not check it. | None | Not implemented |
| NFR-08 | Uploads are limited to 10 per hour per IP, and analysis requests to 60 per minute per IP. | `SECURITY.md` | [§8](../02-arc42/08-crosscutting-concepts.md#security), [§11](../02-arc42/11-risks-and-technical-debt.md) | `backend/app/config.py` (settings only). No limiter is in `backend/app/main.py`. | None | Not implemented |
| NFR-09 | The API documentation page (`/api/docs`) is off when `APP_ENV` is `production`. | `Inferred from code` | [§8](../02-arc42/08-crosscutting-concepts.md#security), [§3](../02-arc42/03-context-and-scope.md) | `backend/app/main.py` | None (no automated test) | Implemented |

## Coverage summary

| Measure | Count |
|---------|-------|
| Requirements | 26 (17 FR, 9 NFR) |
| Verification names a test file or a CI file | 16 (13 FR, 3 NFR) |
| Verification names an actual test file | 14 (13 FR, 1 NFR) |
| Implemented / Partial / Not implemented / Unverified / Removed | 18 / 5 / 2 / 1 / 0 |

Of the 16 rows that name a test or CI file, FR-10 and FR-11 name component tests only, and NFR-04 and NFR-05 name CI files, not test files. The counts are a reading of the Verification column. They say nothing about whether the tests pass, and the coverage percentage comes only from CI.

## Gaps

### Requirements without an automated test

- FR-10 Detect page, FR-11 Predict page, FR-12 Corpus page, FR-13 History page.
- FR-15 (corpus 404 and 422), FR-17 (snippet length), NFR-09 (API docs off in production).
- NFR-02 privacy, NFR-03 performance, NFR-04 quality gates (a CI gate, not a test), NFR-05 containers, NFR-06 scanning, NFR-07 API key, NFR-08 rate limits.
- FR-01 has no test that extracts text from a real PDF or DOCX file.
- NFR-01 has no backend test for `escape_html`.

### Documented features missing from the code

- FR-13: the History page reads browser storage that nothing writes to.
- NFR-07: optional `X-API-Key` checks. The setting exists and the CORS header is allowed, but no check runs.
- NFR-08: rate limits for uploads and analysis.
- `SECURITY.md` says uploads are checked with `python-magic` MIME sniffing. The dependency is listed, but no code imports it.
- `SECURITY.md` says uploaded files are stored on disk with UUID names under the uploads folder. Uploads are kept in memory instead. The path guard `safe_join` exists and is tested, but no router calls it.
- `SECURITY.md` says CI runs pip-audit and npm audit on every push as a blocking check. Both run with `|| true`, so they never fail the job.

### Stated but not verifiable by reading

- FR-08: the file-exists test in `backend/tests/unit/test_trained_model.py` fails on a clean checkout, because CI does not train the model (inferred, see [§11](../02-arc42/11-risks-and-technical-debt.md) R-22).
- NFR-03: winnowing speed on large texts is not measured.

Details and suggested fixes are in [arc42 §11](../02-arc42/11-risks-and-technical-debt.md).
