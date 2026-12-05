# Requirements traceability matrix

Last reviewed: 2026-12-05.

## 1. Sources and legend

**Where the requirements came from.** The list is built from four sources:

- `README.md`: the two features and the quick start.
- `SECURITY.md`: input validation, output handling, authentication and rate limits.
- `.claude/tdd/plagiarism-detected-build.tdd.md`: the four user journeys and the test plan.
- `THINKING_PATTERN.md` and the code: other behaviour. Rows marked `Inferred from code` are the
  author's reading of the code.

**Status legend.**

| Status | Meaning |
| --- | --- |
| `Implemented` | The code does what the source says. Tests or code reading show it. |
| `Partial` | Some of the requirement is in code. The rest is missing or needs a manual step. |
| `Not implemented` | Described in a source, but missing in the code. |
| `Unverified` | Cannot be checked by reading the code. No test or benchmark exists. |

**Design links** point to the arc42 section (`§`) and the ADR. **Implementation** and
**Verification** paths are relative to the repo root.

## 2. Requirements

### Functional requirements

| ID | Requirement | Source | Design (arc42 / ADR) | Implementation | Verification | Status |
|----|-------------|--------|----------------------|----------------|--------------|--------|
| FR-01 | A user uploads a `.txt`, `.pdf` or `.docx` file and gets a document ID, size and chunk count. | `README.md` | [§5](../architecture/05-building-block-view.md), [§6](../architecture/06-runtime-view.md), [ADR-0003](../adr/0003-in-memory-document-store.md) | `backend/app/routers/documents.py`, `backend/app/services/ingest.py` | `backend/tests/integration/test_api_flow.py` (upload of `.txt`), `backend/tests/unit/test_ingest.py` (`.txt` decoding and extension list). No test extracts text from a real PDF or DOCX. | Implemented |
| FR-02 | Uploads are checked for extension, size (10 MB) and unsafe filenames, and rejected with 400 or 413. | `SECURITY.md` | [§8](../architecture/08-crosscutting-concepts.md) | `backend/app/routers/documents.py`, `backend/app/services/security.py` | `backend/tests/unit/test_ingest.py`, `backend/tests/integration/test_api_flow.py` (oversized and path traversal) | Implemented |
| FR-03 | A user adds an uploaded document to a named reference corpus, and lists the corpora. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§5](../architecture/05-building-block-view.md), [ADR-0003](../adr/0003-in-memory-document-store.md) | `backend/app/routers/corpus.py`, `backend/app/services/document_store.py`, `backend/app/services/chunking.py` | `backend/tests/integration/test_api_flow.py`, `backend/tests/unit/test_chunking.py` | Implemented |
| FR-04 | A user checks a document against the corpus with one of four algorithms: Jaccard, TF-IDF, embeddings or winnowing. | `README.md` | [§4](../architecture/04-solution-strategy.md), [§5](../architecture/05-building-block-view.md), [ADR-0004](../adr/0004-pluggable-similarity-algorithms.md) | `backend/app/routers/analyses.py`, `backend/app/services/detect_service.py`, `backend/app/services/algorithms/registry.py`, `backend/app/services/algorithms/jaccard.py`, `backend/app/services/algorithms/tfidf.py`, `backend/app/services/algorithms/embeddings.py`, `backend/app/services/algorithms/winnowing.py` | `backend/tests/unit/test_algorithms.py`, `backend/tests/integration/test_api_flow.py` | Implemented |
| FR-05 | Detection returns ranked matches with a chunk index, a corpus index, a similarity value, a snippet and a summary. `top_k` and `threshold` are honoured. | `README.md` | [§6](../architecture/06-runtime-view.md), [ADR-0004](../adr/0004-pluggable-similarity-algorithms.md) | `backend/app/services/algorithms/base.py`, `backend/app/services/reporting.py`, `backend/app/schemas/__init__.py` | `backend/tests/unit/test_algorithms.py` (match objects, threshold filter) | Implemented |
| FR-06 | Detection returns 404 for an unknown document, 409 for an empty corpus and 422 for an unknown algorithm. | `Inferred from code` | [§6](../architecture/06-runtime-view.md) | `backend/app/routers/analyses.py`, `backend/app/schemas/__init__.py` | `backend/tests/integration/test_api_flow.py` (`test_detect_rejects_unknown_document`, `test_detect_rejects_unknown_algorithm`, `test_detect_rejects_when_corpus_empty`) | Implemented |
| FR-07 | Prediction returns probabilities for `human`, `ai` and `plagiarised`, the label, the features and the model version. | `README.md` | [§6](../architecture/06-runtime-view.md), [ADR-0005](../adr/0005-lexical-authenticity-classifier.md) | `backend/app/routers/predict.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/features.py` | `backend/tests/unit/test_ai_detect.py`, `backend/tests/integration/test_api_flow.py` (`test_predict_returns_three_class_probabilities`) | Implemented |
| FR-08 | A maintainer trains the three-class classifier from a labelled CSV and writes a joblib file. | `Makefile` | [§7](../architecture/07-deployment-view.md), [ADR-0005](../adr/0005-lexical-authenticity-classifier.md) | `backend/app/services/ai_detect/train.py`, `backend/data/ai_train.csv` | `backend/tests/unit/test_trained_model.py` (skips until the joblib file exists) | Partial |
| FR-09 | The API has liveness (`/healthz`) and readiness (`/readyz`) endpoints. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§7](../architecture/07-deployment-view.md) | `backend/app/routers/health.py` | `backend/tests/unit/test_health.py` | Implemented |
| FR-10 | The Detect page lets a user upload a file, pick an algorithm, run detection and see the score and matches. | `README.md` | [§5](../architecture/05-building-block-view.md), [§6](../architecture/06-runtime-view.md) | `frontend/src/pages/DetectPage.tsx`, `frontend/src/components/AlgorithmPicker.tsx`, `frontend/src/components/ScoreCard.tsx`, `frontend/src/components/MatchHighlight.tsx`, `frontend/src/api/analyses.ts` | None (no automated test for the page). Component tests exist in `frontend/src/components/AlgorithmPicker.test.tsx` and `frontend/src/components/MatchHighlight.test.tsx`. | Implemented |
| FR-11 | The Predict page lets a user upload a file and see the verdict, probability bars and features. | `README.md` | [§5](../architecture/05-building-block-view.md), [§6](../architecture/06-runtime-view.md) | `frontend/src/pages/PredictPage.tsx`, `frontend/src/components/ProbBar.tsx`, `frontend/src/components/ScoreCard.tsx`, `frontend/src/api/predict.ts` | None (no automated test for the page). Component tests exist in `frontend/src/components/ProbBar.test.tsx` and `frontend/src/components/ScoreCard.test.tsx`. | Implemented |
| FR-12 | The Corpus page lets a user upload a file, give it a name and add it to the corpus. | `.claude/tdd/plagiarism-detected-build.tdd.md` | [§5](../architecture/05-building-block-view.md) | `frontend/src/pages/CorpusPage.tsx`, `frontend/src/api/predict.ts` | None (no automated test) | Implemented |
| FR-13 | The History page lists past analyses that were saved in browser storage. | `THINKING_PATTERN.md` | [§5](../architecture/05-building-block-view.md), [§11](../architecture/11-risks-and-technical-debt.md) | `frontend/src/pages/HistoryPage.tsx` | None (no automated test). No code writes the storage key `pd_history_v1`. | Partial |
| FR-14 | The browser rejects unsupported file types and files over 10 MB before upload. | `Inferred from code` | [§8](../architecture/08-crosscutting-concepts.md) | `frontend/src/components/FileDropzone.tsx` | `frontend/src/components/FileDropzone.test.tsx` | Implemented |

### Non-functional requirements

| ID | Requirement | Source | Design (arc42 / ADR) | Implementation | Verification | Status |
|----|-------------|--------|----------------------|----------------|--------------|--------|
| NFR-01 | Report snippets are HTML-escaped on the backend. The frontend renders them as text and never as HTML. | `SECURITY.md` | [§8](../architecture/08-crosscutting-concepts.md), [§10](../architecture/10-quality-requirements.md) | `backend/app/services/reporting.py`, `backend/app/services/security.py`, `frontend/src/components/MatchHighlight.tsx` | `frontend/src/components/MatchHighlight.test.tsx` (frontend only). No backend test covers `escape_html`. | Implemented |
| NFR-02 | Uploaded text stays on the host. Analysis calls no third-party API. | `SECURITY.md` | [§3](../architecture/03-context-and-scope.md), [§2](../architecture/02-architecture-constraints.md), [ADR-0005](../adr/0005-lexical-authenticity-classifier.md) | `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py` | None (no automated test). The two model files are downloaded from Hugging Face on first use. | Partial |
| NFR-03 | Winnowing stays fast on large texts. | `README.md` | [§10](../architecture/10-quality-requirements.md) | `backend/app/services/algorithms/winnowing.py` | None (no automated test, no benchmark) | Unverified |
| NFR-04 | Lint, type check, tests with an 80% coverage gate and a frontend build run in CI. | `.github/workflows/ci.yml` | [§7](../architecture/07-deployment-view.md), [§10](../architecture/10-quality-requirements.md) | `backend/pyproject.toml`, `frontend/package.json` | `.github/workflows/ci.yml` (a gate, not a test file) | Implemented |
| NFR-05 | The app runs as two containers with health checks and non-root users. Compose starts the stack. | `deploy/docker-compose.dev.yml` | [§7](../architecture/07-deployment-view.md), [ADR-0006](../adr/0006-two-container-docker-deployment.md) | `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `deploy/docker-compose.dev.yml` | `.github/workflows/ci.yml` (compose smoke job checks `/healthz`) | Partial |
| NFR-06 | Dependencies and secrets are scanned in CI. | `SECURITY.md` | [§7](../architecture/07-deployment-view.md), [§11](../architecture/11-risks-and-technical-debt.md) | `.github/workflows/security.yml` | None (no automated test). Bandit, pip-audit and npm audit end with `|| true`. | Partial |
| NFR-07 | When `API_KEY` is set, requests must send a valid `X-API-Key` header. | `SECURITY.md` | [§8](../architecture/08-crosscutting-concepts.md), [§11](../architecture/11-risks-and-technical-debt.md) | `backend/app/config.py` (setting only). `backend/app/main.py` allows the header in CORS but does not check it. | None | Not implemented |
| NFR-08 | Uploads are limited to 10 per hour per IP, and analysis requests to 60 per minute per IP. | `SECURITY.md` | [§8](../architecture/08-crosscutting-concepts.md), [§11](../architecture/11-risks-and-technical-debt.md) | `backend/app/config.py` (settings only). No limiter is in `backend/app/main.py`. | None | Not implemented |

## 3. Coverage summary

- Requirements: 22 in total, 14 functional (FR) and 8 non-functional (NFR).
- Automated tests: 11 requirements have a test file in the Verification column. These are 10 FR
  and 1 NFR (NFR-01, frontend part only). FR-08 has a test that skips until a trained model file
  exists. FR-10, FR-11 and FR-12 have component tests but no page tests.
- Status: 12 FR and 2 NFR are `Implemented`. 5 are `Partial` (FR-08, FR-13, NFR-02, NFR-05, NFR-06).
  2 are `Not implemented` (NFR-07, NFR-08). 1 is `Unverified` (NFR-03).

## 4. Gaps

### Requirements without an automated test
- FR-10 Detect page, FR-11 Predict page, FR-12 Corpus page, FR-13 History page.
- NFR-02 privacy, NFR-03 performance, NFR-04 quality gates (a CI gate, not a test), NFR-05 containers,
  NFR-06 scanning, NFR-07 API key, NFR-08 rate limits.
- FR-01 has no test that extracts text from a real PDF or DOCX file.
- NFR-01 has no backend test for `escape_html`.

### Documented features missing from the code
- FR-13: the History page reads browser storage that nothing writes to.
- NFR-07: optional `X-API-Key` checks.
- NFR-08: rate limits for uploads and analysis.
- `SECURITY.md` says uploads are checked with `python-magic` MIME sniffing. The dependency is listed,
  but no code imports it.
- `SECURITY.md` says uploaded files are stored on disk with UUID names under the uploads folder.
  Uploads are kept in memory instead. The path guard `safe_join` exists and is tested, but no router
  calls it.
- `SECURITY.md` says CI runs pip-audit and npm audit on every push as a blocking check. Both run with
  `|| true`, so they never fail the job.

Details and suggested fixes are in [../architecture/11-risks-and-technical-debt.md](../architecture/11-risks-and-technical-debt.md).
