# 10. Quality requirements

This page lists the quality goals as scenarios. Only measures that the code or the tests show are listed. A scenario with no measure in the repository says `Target not defined`.

## Quality tree

```mermaid
flowchart LR
  root["Quality"]
  root --> sec["Security"]
  root --> priv["Privacy"]
  root --> func["Functional correctness"]
  root --> perf["Performance efficiency"]
  root --> maint["Maintainability"]
  root --> ops["Operability"]

  sec --> QS01["QS-01 large upload rejected"]
  sec --> QS02["QS-02 path in filename rejected"]
  sec --> QS03["QS-03 snippets escaped"]
  sec --> QS10["QS-10 API key enforced"]
  sec --> QS11["QS-11 uploads rate limited"]
  priv --> QS06["QS-06 no third-party calls in analysis"]
  func --> QS04["QS-04 near copy outranks unrelated text"]
  func --> QS05["QS-05 empty corpus rejected"]
  perf --> QS07["QS-07 detection speed on large corpora"]
  maint --> QS09["QS-09 lint, types and tests gate"]
  ops --> QS08["QS-08 health probes answer"]
```

## Quality scenarios

| ID | Quality | Scenario | Measure | Related requirement | Status |
|----|---------|----------|---------|---------------------|--------|
| QS-01 | Security | A file larger than 10 MB is uploaded | 413 response (`test_upload_rejects_oversized`, `backend/tests/integration/test_api_flow.py`) | [FR-02](../05-rtm/README.md#functional-requirements) | Met (test present) |
| QS-02 | Security | A filename with path parts is uploaded | 400 response (`test_upload_rejects_path_traversal_filename`, same file) | [FR-02](../05-rtm/README.md#functional-requirements) | Met (test present) |
| QS-03 | Security | Snippets contain HTML characters | Text is escaped in the report and rendered as text. `frontend/src/components/MatchHighlight.test.tsx` covers the frontend only. No backend test covers `escape_html`. | [NFR-01](../05-rtm/README.md#non-functional-requirements) | Partly met |
| QS-04 | Functional correctness | A near copy is compared with unrelated text | The near copy scores higher (`test_near_copy_scores_higher_than_unrelated`, `test_winnowing_near_copy_ranks_above_unrelated`, `backend/tests/unit/test_algorithms.py`) | [FR-05](../05-rtm/README.md#functional-requirements) | Met (test present) |
| QS-05 | Functional correctness | Detection runs with an empty corpus | 409 response (`test_detect_rejects_when_corpus_empty`, `backend/tests/integration/test_api_flow.py`) | [FR-06](../05-rtm/README.md#functional-requirements) | Met (test present) |
| QS-06 | Privacy | Analysis makes no third-party API calls | No outbound calls in the analysis code. Model downloads happen on first use. | [NFR-02](../05-rtm/README.md#non-functional-requirements) | Partly met (inferred) |
| QS-07 | Performance efficiency | Detection on a large corpus | Not measured. No benchmark in the repository. | [NFR-03](../05-rtm/README.md#non-functional-requirements) | Target not defined. Unverified |
| QS-08 | Operability | Liveness and readiness | `/healthz` returns `status: ok`. `/readyz` returns the ready flag. (`backend/tests/unit/test_health.py`) | [FR-09](../05-rtm/README.md#functional-requirements) | Met (test present) |
| QS-09 | Maintainability | Code quality gate | Ruff, mypy, pytest with an 80% coverage gate in CI (`.github/workflows/ci.yml`). The CI gate is a configuration, not a test. | [NFR-04](../05-rtm/README.md#non-functional-requirements) | Met (CI config present) |
| QS-10 | Security | Requests need an API key when one is set | 401 or 403 without a key. `API_KEY` is read but not checked. | [NFR-07](../05-rtm/README.md#non-functional-requirements) | Not met |
| QS-11 | Security | Uploads are rate limited | 10 uploads per hour per IP, as in `SECURITY.md`. No limiter in the code. | [NFR-08](../05-rtm/README.md#non-functional-requirements) | Not met |

The coverage figures in `THINKING_PATTERN.md` and `.claude/tdd/plagiarism-detected-build.tdd.md` are a past run. They were not re-run for these docs.

**Evidence:** `backend/tests/integration/test_api_flow.py`, `backend/tests/unit/test_algorithms.py`, `backend/tests/unit/test_health.py`, `frontend/src/components/MatchHighlight.test.tsx`, `.github/workflows/ci.yml`, `SECURITY.md`, `backend/app/config.py`
