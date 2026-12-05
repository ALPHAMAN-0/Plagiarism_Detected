---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Expose similarity algorithms through one protocol and registry

## Context and Problem Statement

The README lists four ways to compare a document with a corpus: n-gram Jaccard, TF-IDF with cosine, sentence-transformer embeddings with cosine, and winnowing. Each one has different costs and catches different kinds of copying. The user picks one per request. `THINKING_PATTERN.md` says the algorithms should be audited one by one. How should the four methods be exposed to the detect service?

## Decision Drivers

* One request field selects the method
* A new algorithm should need one module and one registry entry
* The report format should be the same for every algorithm

## Considered Options

* One protocol (`fit`, `score`) and one registry of four algorithms
* One if-else chain in the detect service
* Use one algorithm only

## Decision Outcome

Chosen option: "One protocol (`fit`, `score`) and one registry of four algorithms", because a new method then needs one module and one registry line, and the four methods keep the same result type and snippet handling.

Each algorithm implements the `SimilarityAlgo` protocol in `backend/app/services/algorithms/base.py`, with `fit` and `score`. The dictionary in `backend/app/services/algorithms/registry.py` maps the names `jaccard`, `tfidf`, `embeddings` and `winnowing` to classes. `get_algo` returns a new instance for each request. The request schema accepts only those four names.

### Consequences

* Good, because a new algorithm needs one module and one registry entry.
* Good, because the shared `Match` type and the snippet shortening keep the report format the same for every algorithm.
* Bad, because `fit` runs on every detect request. The corpus is not cached between requests, and embeddings re-encode the whole corpus each time (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md), R-04).
* Bad, because `EMBEDDING_MODEL_NAME` has no effect. The embeddings model name is fixed in code.

### Confirmation

`backend/tests/unit/test_algorithms.py` checks the registry (`test_registry_contains_all_algorithms`), the unknown-name error, the match objects and the threshold filter. The request schema in `backend/app/schemas/__init__.py` fixes the four names.

## Pros and Cons of the Options

### One if-else chain in the detect service

* Good, because it needs fewer files.
* Bad, because each new algorithm changes the same function (the registry docstring makes this point: "Adding a new algorithm = one line here + one module").

### Use one algorithm only

* Good, because the API and the tests are simpler.
* Bad, because exact copies, paraphrases and semantic matches need different methods. The README lists four separate catches (inferred from the README table).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `backend/app/services/algorithms/base.py`, `backend/app/services/algorithms/registry.py`, `backend/app/services/algorithms/jaccard.py`, `backend/app/services/algorithms/tfidf.py`, `backend/app/services/algorithms/embeddings.py`, `backend/app/services/algorithms/winnowing.py`, `README.md`. The earliest git evidence is 2026-10-10, the date of the commit that adds the four algorithms (`62aea3e`). The original reasoning was not recorded; points marked (inferred) are reconstructed.
