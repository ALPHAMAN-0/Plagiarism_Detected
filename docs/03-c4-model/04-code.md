# C4 Level 4: Code, in-memory domain model

This is the only domain model in the code. There is no ORM and no database schema: the `db` and `models` packages are empty. The classes below are Python dataclasses in the store and in the similarity and reporting services. The diagram shows only the fields the code defines.

```mermaid
classDiagram
    class DocumentStore {
        +dict _docs
        +dict _corphora
        +add_document()
        +get_document()
        +add_corpus()
        +all_corpus_chunks()
    }
    class StoredDocument {
        +str document_id
        +str filename
        +str text
        +str sha256
        +int size
    }
    class CorpusEntry {
        +str corpus_id
        +str name
        +list chunks
    }
    class FeatureVector {
        +float perplexity_mean
        +float perplexity_std
        +float burstiness
        +float type_token_ratio
        +float avg_sentence_length
        +float stopword_ratio
    }
    class Match {
        +int source_ref
        +float similarity
        +str snippet
        +int chunk_index
    }
    class Report {
        +str document_id
        +str algorithm
        +list matches
        +dict summary
    }
    class ReportMatch {
        +int chunk_index
        +int source_ref
        +float similarity
        +str snippet
    }
    DocumentStore "1" o-- "0..*" StoredDocument : holds
    DocumentStore "1" o-- "0..*" CorpusEntry : holds
    Match ..> ReportMatch : converted to by build_report
    Report "1" *-- "0..*" ReportMatch : contains
```

## Notes

- `StoredDocument` and `CorpusEntry` are created in `DocumentStore` (`backend/app/services/document_store.py`). IDs have the form `doc_` plus 12 hex characters, and `corpus_` plus 12 hex characters.
- `Match` is frozen. Its `similarity` is clamped to [0, 1] in `__post_init__`.
- `ReportMatch` holds the HTML-escaped snippet (`escape_html`), cut to 240 characters.
- `FeatureVector` is frozen. `predict` returns its `to_dict()` form in the `features` field.
- The Pydantic response models (`DetectResponse`, `PredictResponse` and others) are the API contract, not the domain model. They are in `backend/app/schemas/__init__.py`.

**Evidence:** `backend/app/services/document_store.py`, `backend/app/services/algorithms/base.py`, `backend/app/services/reporting.py`, `backend/app/services/ai_detect/features.py`, `backend/app/schemas/__init__.py`, `backend/app/db/__init__.py`, `backend/app/models/__init__.py`
