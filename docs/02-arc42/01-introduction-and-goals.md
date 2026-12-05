# 1. Introduction and goals

The system lets a user check an uploaded document against reference corpora and get an authenticity estimate for the same document. It is an MVP. The README describes two features. The `THINKING_PATTERN.md` phase log plans later work (phases 10 to 16, including an i18n pass and community files). The i18n work is not in the code: the UI is English only.

## Requirements overview

| # | Feature | Summary |
|---|---------|---------|
| 1 | Upload | Upload a `.txt`, `.pdf` or `.docx` file of up to 10 MB. The API returns a document ID, a SHA-256 and a chunk count. ([FR-01](../05-rtm/README.md#functional-requirements)) |
| 2 | Corpus | Add an uploaded document to a named corpus, and list the corpora. ([FR-03](../05-rtm/README.md#functional-requirements)) |
| 3 | Plagiarism detection | Check a document with Jaccard, TF-IDF, embeddings or winnowing. The result lists matches with a similarity, a corpus index and a snippet. ([FR-04](../05-rtm/README.md#functional-requirements), [FR-05](../05-rtm/README.md#functional-requirements)) |
| 4 | Authenticity prediction | Return probabilities for `human`, `ai` and `plagiarised`, the label, six features and the model version. ([FR-07](../05-rtm/README.md#functional-requirements)) |
| 5 | Web pages | Detect, Predict, Corpus and History pages in the browser. ([FR-10](../05-rtm/README.md#functional-requirements) to [FR-13](../05-rtm/README.md#functional-requirements)) |
| 6 | Health probes | `/healthz` for liveness and `/readyz` for readiness. ([FR-09](../05-rtm/README.md#functional-requirements)) |

The full list of requirements, with their status and tests, is in the [RTM](../05-rtm/README.md).

## Quality goals

| Priority | Quality goal (ISO 25010) | Motivation | Related requirements |
|----------|--------------------------|------------|----------------------|
| 1 | Security | Uploads come from anonymous users. The API checks extension, size and filename, and escapes report snippets. `SECURITY.md` names these as the main risks. | [FR-02](../05-rtm/README.md#functional-requirements), [NFR-01](../05-rtm/README.md#non-functional-requirements), [NFR-06](../05-rtm/README.md#non-functional-requirements) |
| 2 | Functional correctness | Each match carries a chunk index, a corpus index, a similarity value and a snippet, so a reader can see why a text was flagged. Tests cover near copies and unrelated text. | [FR-04](../05-rtm/README.md#functional-requirements), [FR-05](../05-rtm/README.md#functional-requirements) |
| 3 | Privacy (security sub-characteristic) | Uploaded text should stay on the host. `SECURITY.md` says analysis calls no third-party API. The only outbound calls are model downloads on first use (inferred from the code). | [NFR-02](../05-rtm/README.md#non-functional-requirements) |
| 4 | Maintainability | Lint, type checks and tests with an 80% coverage gate run in CI for both halves of the app. | [NFR-04](../05-rtm/README.md#non-functional-requirements) |
| 5 | Portability (deployability) | The app runs locally and in two Docker images with health checks and non-root users. | [NFR-05](../05-rtm/README.md#non-functional-requirements) |

Motivation for priorities 2 to 5 is inferred from the code and the README where the repository does not state it.

## Stakeholders

| Role | Expectation |
|------|-------------|
| End user | Get a fast, understandable result for an uploaded file, and keep the uploaded text private. |
| Maintainer | Keep the code, tests, CI and docs working. Accept or change decisions. Train the classifier. |
| Operator | Run the stack with Docker Compose or locally, and set environment variables. |
| Security reporter | Reports a vulnerability privately through GitHub Security Advisories, as `SECURITY.md` describes. |

The project is MIT licensed (see `LICENSE`).

**Evidence:** `README.md`, `SECURITY.md`, `THINKING_PATTERN.md`, `LICENSE`, `backend/app/routers/`, `backend/app/services/security.py`, `backend/app/services/reporting.py`, `backend/tests/integration/test_api_flow.py`
