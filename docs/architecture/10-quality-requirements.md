# 10. Quality requirements

## Quality tree

```mermaid
flowchart TB
  root["Quality"]
  root --> sec["Security"]
  root --> priv["Privacy"]
  root --> func["Correctness"]
  root --> perf["Performance"]
  root --> maint["Maintainability"]
  root --> ops["Operability"]

  sec --> s1["Untrusted uploads rejected cleanly"]
  sec --> s2["Output is escaped"]
  sec --> s3["Authentication and rate limits"]
  priv --> p1["No analysis calls to third parties"]
  func --> f1["Known text gets high similarity"]
  func --> f2["Unrelated text gets low similarity"]
  perf --> pf1["Responses on large corpora"]
  maint --> m1["Lint, type check and tests in CI"]
  ops --> o1["Health probes"]
  ops --> o2["Containers with health checks"]
```

## Quality scenarios

Only measures that the code or tests show are listed. Items marked "not measured" have no evidence
in the repo.

| ID | Quality | Scenario | Measure | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| QS-01 | Security | A file larger than 10 MB is uploaded | 413 response | `test_upload_rejects_oversized` in `backend/tests/integration/test_api_flow.py` | Met (test present) |
| QS-02 | Security | A filename with path parts is uploaded | 400 response | `test_upload_rejects_path_traversal_filename` in `backend/tests/integration/test_api_flow.py` | Met (test present) |
| QS-03 | Security | Snippets contain HTML characters | Text is escaped in the report and rendered as text | `frontend/src/components/MatchHighlight.test.tsx` covers the frontend only. No backend test covers `escape_html`. | Partly met |
| QS-04 | Correctness | A near copy is compared with unrelated text | Near copy scores higher than unrelated text | `test_near_copy_scores_higher_than_unrelated` and winnowing tests in `backend/tests/unit/test_algorithms.py` | Met (test present) |
| QS-05 | Correctness | Detection runs with an empty corpus | 409 response | `test_detect_rejects_when_corpus_empty` in `backend/tests/integration/test_api_flow.py` | Met (test present) |
| QS-06 | Privacy | Analysis makes no third-party API calls | No outbound calls in analysis code | Code reading. Model downloads happen on first use. | Partly met (inferred) |
| QS-07 | Performance | Detection on a large corpus | Not measured. No benchmark in the repo. | None | Unverified |
| QS-08 | Operability | Liveness and readiness | `/healthz` returns `status: ok`. `/readyz` returns the ready flag. | `backend/tests/unit/test_health.py` | Met (test present) |
| QS-09 | Maintainability | Code quality gate | Lint, type check, tests with coverage 80% | `.github/workflows/ci.yml` | Met (CI config present) |
| QS-10 | Security | Requests need an API key when one is set | 401 or 403 without key | None. `API_KEY` is not checked. | Not met |
| QS-11 | Security | Uploads are rate limited | 10 uploads per hour per IP | None. No limiter in code. | Not met |

Coverage in `THINKING_PATTERN.md` and `.claude/tdd/plagiarism-detected-build.tdd.md` is recorded as
a past run. It was not re-run for this document.
