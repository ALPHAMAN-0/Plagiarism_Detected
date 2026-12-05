---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Classify authenticity with lexical features and a logistic regression pipeline

## Context and Problem Statement

The predict endpoint returns a probability for each of `human`, `ai` and `plagiarised`. The README says the model uses "perplexity + burstiness + vocabulary features fed into a logistic-regression classifier". `backend/app/services/ai_detect/classifier.py` notes that perplexity from the small `distilgpt2` model is too weak on its own: it flags unusual human text as AI. The repository has no trained model file, and `.gitignore` excludes `*.joblib` under `backend/app/ml_models/`. How should the authenticity estimate be computed?

## Decision Drivers

* The estimate should be explainable: the response returns the features
* The endpoint should answer before anyone has trained a model
* The model should not depend on a third-party service

## Considered Options

* Lexical features and a scikit-learn logistic regression pipeline, with a heuristic fallback
* Perplexity alone from a language model
* Call an external LLM or detection API

## Decision Outcome

Chosen option: "Lexical features and a scikit-learn logistic regression pipeline, with a heuristic fallback", because the features are cheap and readable, the endpoint still answers before training, and no text leaves the host.

The code computes six features (`backend/app/services/ai_detect/features.py`): perplexity mean and perplexity standard deviation, burstiness, type-token ratio, average sentence length and stopword ratio. The two perplexity values come from `distilgpt2` when it loads, and otherwise from fixed defaults (50.0 and 10.0). `backend/app/services/ai_detect/train.py` trains a `StandardScaler` plus `LogisticRegression` pipeline. When no trained model file loads, the classifier uses the hand-written heuristic `heuristic-v1`, with fixed curves.

### Consequences

* Good, because the features are cheap, and the response includes them in `features`.
* Good, because if transformers or torch is missing, the perplexity fallback keeps the endpoint running.
* Good, because the heuristic gives a usable answer before any training.
* Bad, because by default the API answers with the heuristic, not a trained model.
* Bad, because the model file must be trained locally with `make backend-train`. It is not in the repository.
* Bad, because the labels come from a small CSV (`backend/data/ai_train.csv`) with `text` and `label` columns.

### Confirmation

`backend/tests/unit/test_ai_detect.py` runs `predict_proba` with no model path, so it exercises the heuristic and checks the three classes. `backend/tests/unit/test_trained_model.py` checks the trained path, but its file-exists test fails when the model is missing (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md), R-22).

## Pros and Cons of the Options

### Perplexity alone from a language model

* Good, because it is one known signal.
* Bad, because the classifier comment says it flags unfamiliar human writing as AI.

### Call an external LLM or detection API

* Good, because it may be more accurate (inferred).
* Bad, because it sends uploaded text to a third party. `SECURITY.md` says there are no external calls, so this would contradict the privacy statement (inferred from `SECURITY.md`).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `backend/app/services/ai_detect/features.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/train.py`, `backend/app/services/ai_detect/perplexity.py`, `backend/data/ai_train.csv`, `Makefile`, `.gitignore`. The earliest git evidence is 2026-10-10, the date of the commit that adds the classifier and features (`106cbbd`). Correction to the earlier record: the features are four lexical values and two perplexity values (mean and std), not five lexical values. The original reasoning was not recorded; points marked (inferred) are reconstructed.

Risks: a small training set gives weak estimates. The repository has no accuracy record for a trained model in this clone. `joblib` loads a pickle from the configured path (see R-16), and the model cache can hide a model trained after start-up (see R-21).
