# 6. Runtime view

Three scenarios cover the main flows. Each one starts in the frontend. Paths are relative to the
repo root.

## Scenario 1: upload a document

The upload runs in `backend/app/routers/documents.py`. The file body is read in full before the size
check runs.

```mermaid
sequenceDiagram
  participant U as User
  participant F as Frontend
  participant D as Documents router
  participant S as Security service
  participant I as Ingest service
  participant M as Document store

  U->>F: drop a file on FileDropzone
  F->>F: check extension and 10 MB limit
  F->>D: POST /api/v1/documents multipart
  D->>S: safe_filename and validate_extension
  D->>D: read body and validate_size
  D->>I: extract_text by extension
  I-->>D: plain text
  D->>M: add_document with sha256
  M-->>D: document_id
  D-->>F: 201 with document_id, sizes and chunk count
  F-->>U: show file name and chunk count
```

Failure paths: a bad name or extension returns 400. A file over the limit returns 413. A corrupt PDF or
DOCX is not caught by the router, so it gets the generic 500 body (inferred from
`backend/app/services/ingest.py`, which only wraps missing libraries). Plain text never fails to
decode, because it falls back to replacement characters.

## Scenario 2: detect plagiarism

Detection runs in `backend/app/routers/analyses.py` and `backend/app/services/detect_service.py`.
The algorithm is fitted on the whole corpus on every request.

```mermaid
sequenceDiagram
  participant U as User
  participant F as Frontend
  participant A as Analyses router
  participant M as Document store
  participant X as Detect service
  participant G as Algorithm
  participant R as Reporting

  U->>F: pick algorithm and run detection
  F->>A: POST /api/v1/analyses/detect JSON
  A->>M: get_document by document_id
  A->>M: all_corpus_chunks
  alt corpus is empty
    A-->>F: 409 conflict
  else corpus has chunks
    A->>X: run_detection with query text and chunks
    X->>X: chunk_text into about 200 word chunks
    X->>G: get_algo then fit on corpus chunks
    X->>G: score query chunks with top_k and threshold
    G-->>X: list of matches
    X->>R: build_report with escaped snippets
    R-->>A: report
    A-->>F: 200 with matches and summary
    F-->>U: show score card and matches
  end
```

Unknown document IDs return 404. Unknown algorithm names are rejected by the request schema (422).

## Scenario 3: predict authenticity

Prediction runs in `backend/app/routers/predict.py` and
`backend/app/services/ai_detect/classifier.py`.

```mermaid
sequenceDiagram
  participant U as User
  participant F as Frontend
  participant P as Predict router
  participant M as Document store
  participant E as Feature extraction
  participant C as Classifier

  U->>F: press Predict
  F->>P: POST /api/v1/predict JSON with document_id
  P->>M: get_document
  P->>E: extract_features on the text
  E->>E: lexical features then perplexity if the model loads
  P->>C: predict_proba with AI_CLASSIFIER_PATH
  alt trained joblib file loads
    C->>C: model predict_proba
  else no file or load error
    C->>C: heuristic-v1 curves
  end
  C-->>P: label, probabilities, features, model version
  P-->>F: 200 JSON
  F-->>U: verdict and probability bars
```

If the perplexity model cannot load, the perplexity values fall back to fixed defaults (50.0 and 10.0).
The response still returns.

Not applicable: no runtime scenario for the History page, because no code writes its data (see
[11-risks-and-technical-debt.md](11-risks-and-technical-debt.md)).
