# ADR-0005: Classify authenticity with lexical features and a logistic regression pipeline

**Date**: 2026-10-10
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. The date is the earliest evidence: the phase table in `THINKING_PATTERN.md` dates the
heuristic rewrite and the trained classifier to 2026-10-10.

## Context
The predict endpoint returns a probability for `human`, `ai` or `plagiarised`. The README says the
model uses "perplexity + burstiness + vocabulary features fed into a logistic-regression classifier".
`backend/app/services/ai_detect/classifier.py` also notes that perplexity from the small `distilgpt2`
model is too weak alone. It mislabels unusual human text as AI. The repo has no trained model file.
`.gitignore` excludes `*.joblib` under `backend/app/ml_models/`.

## Decision
We compute six features (`backend/app/services/ai_detect/features.py`). Five are lexical: burstiness,
type-token ratio, average sentence length, stopword ratio and the perplexity placeholders. The
perplexity values come from `distilgpt2` when it loads. We train a scikit-learn `StandardScaler`
plus `LogisticRegression` pipeline with `backend/app/services/ai_detect/train.py`. When no trained
model file exists, we use a hand-written heuristic (`heuristic-v1`) with fixed curves.

## Alternatives Considered
### Alternative 1: Perplexity alone from a language model
- **Pros**: A single known signal.
- **Cons**: The classifier comment says it flags unfamiliar human writing as AI.
- **Why not**: The code states this in `classifier.py` and `features.py`.

### Alternative 2: Call an external LLM or detection API
- **Pros**: Possibly more accurate.
- **Cons**: Sends uploaded text to a third party. `SECURITY.md` says there are no external calls.
- **Why not**: Not stated as a reason in the repo. It conflicts with the privacy statement in
  `SECURITY.md` (inferred).

## Consequences
### Positive
- Features are cheap and can be read. The response includes them in `features`.
- If transformers or torch is missing, the perplexity fallback keeps the endpoint running.
- The heuristic gives a usable answer before any training.

### Negative
- By default the API answers with the heuristic, not a trained model.
- The model file must be trained locally with `make backend-train`. It is not in the repo.
- Labels come from a small CSV (`backend/data/ai_train.csv`) with `text` and `label` columns.

### Risks
- A small training set gives weak estimates. The repo has no accuracy record for a trained model in
  this clone.
- `joblib` loads a pickle from the configured path. The security policy says the path is project
  controlled. Code does not enforce that.
