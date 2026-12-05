# 6. Runtime view

Three scenarios cover the main flows. Each starts in the browser. A fourth flow, the History page, has no runtime scenario because nothing writes its data. The participant names are the same as in [C4 Level 2 and 3](../03-c4-model/03-component.md).

## Scenario 1: upload a document

The upload runs in `backend/app/routers/documents.py`. The extension and the filename are checked before the body is read. The size is checked only after the whole body is in memory.

```mermaid
sequenceDiagram
  participant U as End user
  participant W as Web App
  participant D as Documents Router
  participant S as Security Service
  participant I as Ingest Service
  participant M as Document Store

  U->>W: drops a file on the dropzone
  W->>W: checks extension and 10 MB limit
  W->>D: POST /api/v1/documents, multipart
  D->>S: safe_filename and validate_extension
  D->>D: await read body, then validate_size
  D->>I: extract_text by extension
  I-->>D: plain text
  D->>M: add_document with sha256
  M-->>D: document_id
  D-->>W: 201 with document_id, filename, sha256, size, text_length, chunks
  W-->>U: shows the file name and the chunk count
```

Failure paths:

- A missing filename, a bad name or an unsupported extension returns **400**.
- A body over `MAX_UPLOAD_BYTES` returns **413**. The whole body has been read by then.
- A parser library that cannot be imported raises `IngestError`, which returns **415**.
- A corrupt PDF or DOCX is not caught by the router, so it gets the generic **500** body. The PDF parser catches errors per page only. Errors while the reader opens the file are not caught (from reading `backend/app/services/ingest.py`).
- Plain text never fails to decode. It tries UTF-8, then `utf-8-sig`, `latin-1` and `cp1252`, then UTF-8 with replacement characters.

## Scenario 2: detect plagiarism

Detection runs in `backend/app/routers/analyses.py` and `backend/app/services/detect_service.py`. The algorithm is fitted on the whole corpus on every request.

```mermaid
sequenceDiagram
  participant U as End user
  participant W as Web App
  participant A as Analyses Router
  participant M as Document Store
  participant X as Detect Service
  participant C as Chunking Service
  participant G as Similarity Algorithms
  participant R as Reporting Service

  U->>W: picks an algorithm and runs detection
  W->>A: POST /api/v1/analyses/detect, JSON
  A->>M: get_document by document_id
  A->>M: all_corpus_chunks
  alt corpus is empty
    A-->>W: 409 Conflict
  else corpus has chunks
    A->>X: run_detection with query text and corpus chunks
    X->>C: chunk_text, target about 200 words
    X->>G: get_algo(name), then fit on corpus chunks
    X->>G: score query chunks with top_k and threshold
    G-->>X: list of Match
    X->>R: build_report, escape and cut snippets
    R-->>A: report
    A-->>W: 200 with document_id, algorithm, matches and summary
    W-->>U: shows the score card and highlighted matches
  end
```

Notable points:

- An unknown `document_id` returns **404** before the corpus is checked.
- An unknown algorithm name is rejected by the request schema (**422**).
- `top_k` must be 1 to 50 and `threshold` 0 to 1 (schema). Matches below the threshold are dropped.
- The report `summary` holds `top_similarity`, `num_matches` and `max_chunk_index`.
- With the embeddings algorithm, the whole corpus is encoded again on every request (see [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md)).

## Scenario 3: predict authenticity

Prediction runs in `backend/app/routers/predict.py` and `backend/app/services/ai_detect/classifier.py`.

```mermaid
sequenceDiagram
  participant U as End user
  participant W as Web App
  participant P as Predict Router
  participant M as Document Store
  participant F as Feature Extractor
  participant N as Perplexity Scorer
  participant C as Authenticity Classifier

  U->>W: presses Predict
  W->>P: POST /api/v1/predict, JSON with document_id
  P->>M: get_document (404 if unknown)
  P->>F: extract_features on the text
  F->>F: four lexical features
  F->>N: mean_perplexity, when the model loads
  N-->>F: mean and std, or defaults 50.0 and 10.0
  P->>C: predict_proba with AI_CLASSIFIER_PATH
  alt trained joblib file exists and loads
    C->>C: pipeline predict_proba on six features
  else no file, or a load or predict error
    C->>C: heuristic-v1 curves
  end
  C-->>P: label, probabilities, features, model version
  P-->>W: 200 JSON
  W-->>U: verdict and probability bars
```

Notable points:

- The response always has three probabilities that sum to about 1. The label is the largest one.
- `model_version` is `joblib-<file mtime>` for a trained model, and `heuristic-v1` otherwise.
- The model is loaded through `lru_cache` keyed by path. The cache also keeps a "no file" result, so a model trained after the first call is not used until the process restarts (see [§11](11-risks-and-technical-debt.md), R-21).
- If the perplexity model cannot load, the perplexity values fall back to fixed defaults (50.0 and 10.0). The response still returns.

## Flow without a runtime scenario: History

The History page reads `pd_history_v1` from browser storage and shows the entries. No code in `frontend/src` writes that key, so the page is always empty. Not applicable: there is no server-side flow.

**Evidence:** `backend/app/routers/documents.py`, `backend/app/routers/analyses.py`, `backend/app/routers/predict.py`, `backend/app/services/ingest.py`, `backend/app/services/detect_service.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/features.py`, `backend/app/services/ai_detect/perplexity.py`, `backend/app/schemas/__init__.py`, `frontend/src/pages/HistoryPage.tsx`
