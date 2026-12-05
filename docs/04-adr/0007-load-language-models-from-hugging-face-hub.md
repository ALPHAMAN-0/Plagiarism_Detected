---
status: accepted
date: 2026-10-10
decision-makers: project maintainers
---

# Load language models from the Hugging Face Hub on first use

## Context and Problem Statement

The authenticity prediction uses perplexity from `distilgpt2`, and the embeddings algorithm uses `all-MiniLM-L6-v2`. Both are pretrained models that the code loads by name. The app must also keep uploaded text away from third-party services (see [ADR-0005](0005-lexical-authenticity-classifier.md)). How should the model files reach the running app?

## Decision Drivers

* Uploaded text must not be sent to an external inference service
* The repository and the images should stay small, because model weights are large (inferred)
* The app should start without the weights

## Considered Options

* Download the models from the Hugging Face Hub on first use
* Bundle the model weights in the repository or the image
* Call an external inference API

## Decision Outcome

Chosen option: "Download the models from the Hugging Face Hub on first use", because only the model files leave the host, the weights stay out of the repository, and the app starts without them. The perplexity model falls back to fixed values when it cannot load, and the embeddings model loads only when the embeddings algorithm runs.

### Consequences

* Good, because only model files are downloaded. Uploaded text stays on the host.
* Good, because the app starts and serves the lexical features without the weights.
* Bad, because the first request that needs a model waits for the download, and needs network access.
* Bad, because `distilgpt2` is loaded with `revision="main"`, a moving branch, and the embeddings model has no revision. Upstream changes therefore reach the app (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md), R-09).
* Bad, because `EMBEDDING_MODEL_NAME` and `PERPLEXITY_MODEL_NAME` are defined but have no effect. The names are fixed in code.

### Confirmation

`backend/app/services/ai_detect/perplexity.py` (`_load_model`) and `backend/app/services/algorithms/embeddings.py` (`get_model` and `EmbeddingAlgo`) are the only places that load these models. Review checks that no other code sends text to an inference API. No automated test covers the download. The RTM marks NFR-02 as Partial.

## Pros and Cons of the Options

### Download the models from the Hugging Face Hub on first use

* Good, because it keeps uploaded text on the host and keeps the weights out of the repository.
* Bad, because the first run needs network access, and the model revision is not pinned everywhere.

### Bundle the model weights in the repository or the image

* Good, because the first request needs no network.
* Bad, because the weights are large and make the repository and the images big (inferred).

### Call an external inference API

* Good, because it may be more accurate (inferred).
* Bad, because uploaded text leaves the host, which conflicts with the privacy statement in `SECURITY.md` (inferred).

## More Information

Written on 2026-12-06 from the code. This decision had no record in the first set of ADRs. Evidence: `backend/app/services/ai_detect/perplexity.py` (added in `106cbbd`, 2026-10-10), `backend/app/services/algorithms/embeddings.py` (added in `62aea3e`, 2026-10-10), `backend/app/config.py`, `SECURITY.md`. The original reasoning was not recorded; points marked (inferred) are reconstructed.
