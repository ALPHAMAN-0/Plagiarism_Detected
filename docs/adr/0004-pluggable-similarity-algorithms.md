# ADR-0004: Expose similarity algorithms through one protocol and registry

**Date**: 2026-10-10
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. The date is the earliest evidence: the phase table in `THINKING_PATTERN.md` dates the
algorithms phase to 2026-10-10.

## Context
The README lists four ways to compare a document with a corpus: n-gram Jaccard, TF-IDF with cosine,
sentence-transformer embeddings with cosine, and winnowing. Each has different costs and catches
different kinds of copying. The user picks one per request. `THINKING_PATTERN.md` says the
algorithms should be audited one by one.

## Decision
Each algorithm implements the `SimilarityAlgo` protocol in `backend/app/services/algorithms/base.py`
(`fit` and `score`). A dictionary in `backend/app/services/algorithms/registry.py` maps the names
`jaccard`, `tfidf`, `embeddings` and `winnowing` to classes. `get_algo` returns a new instance for each
request. The request schema accepts only those four names.

## Alternatives Considered
### Alternative 1: One if-else chain in the detect service
- **Pros**: Fewer files.
- **Cons**: Each new algorithm changes the same function.
- **Why not**: Not stated in the repo (inferred). The registry docstring says "Adding a new algorithm
  = one line here + one module".

### Alternative 2: Use one algorithm only
- **Pros**: Simpler API and tests.
- **Cons**: Exact copies, paraphrases and semantic matches need different methods.
- **Why not**: The README lists four separate catches (inferred from the README table).

## Consequences
### Positive
- A new algorithm needs one module and one registry entry.
- Shared result type `Match` and shared snippet shortening keep the report format the same for every
  algorithm.

### Negative
- `fit` runs on every detect request, because the corpus is not cached between requests. Embeddings
  re-encode the whole corpus each time.

### Risks
- Cost grows with corpus size for every request. See the risks in
  [../architecture/11-risks-and-technical-debt.md](../architecture/11-risks-and-technical-debt.md).
- The embeddings model is downloaded on first use. Its name is not read from settings, so
  `EMBEDDING_MODEL_NAME` has no effect.
