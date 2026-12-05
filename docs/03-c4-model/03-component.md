# C4 Level 3: Component, inside the API Server and the Web App

This page zooms into the two containers that have meaningful internal structure. The API Server has the most, so it comes first. The Web App follows.

## API Server

The Health Router (`GET /healthz`, `GET /readyz`) has no dependencies inside the server and is not drawn. The Settings class (`backend/app/config.py`) is read by most components and is not drawn either.

```mermaid
flowchart TB
    web["<b>Web App</b><br/>[Container: React SPA]"]
    hf["<b>Hugging Face Hub</b><br/>[External System]"]
    modelf[("<b>Classifier Model File</b><br/>[Container: joblib file]")]
    subgraph apiBoundary ["API Server [Container: FastAPI]"]
        docs["<b>Documents Router</b><br/>[Component: FastAPI router]<br/>Accepts uploads and stores the extracted text"]
        corpus["<b>Corpus Router</b><br/>[Component: FastAPI router]<br/>Adds documents to named corpora"]
        analyses["<b>Analyses Router</b><br/>[Component: FastAPI router]<br/>Runs detection and returns the report"]
        predict["<b>Predict Router</b><br/>[Component: FastAPI router]<br/>Returns authenticity probabilities"]
        security["<b>Security Service</b><br/>[Component: Python]<br/>Filename, extension and size checks"]
        ingest["<b>Ingest Service</b><br/>[Component: pypdf, docx2txt]<br/>Converts txt, pdf and docx to text"]
        chunking["<b>Chunking Service</b><br/>[Component: Python]<br/>Sentence-aware chunks of about 200 words"]
        store[("<b>Document Store</b><br/>[Component: in-process dict and lock]<br/>Documents and corpora, in memory")]
        detect["<b>Detect Service</b><br/>[Component: Python]<br/>Fits one algorithm on the corpus and scores the query"]
        registry["<b>Algorithm Registry</b><br/>[Component: Python dict]<br/>Maps algorithm names to classes"]
        algos["<b>Similarity Algorithms</b><br/>[Component: Jaccard, TF-IDF, embeddings, winnowing]<br/>Scores query chunks against corpus chunks"]
        reporting["<b>Reporting Service</b><br/>[Component: Python]<br/>Escapes and shortens snippets"]
        clf["<b>Authenticity Classifier</b><br/>[Component: scikit-learn pipeline or heuristic]<br/>Returns human, ai and plagiarised probabilities"]
        feats["<b>Feature Extractor</b><br/>[Component: Python, numpy]<br/>Burstiness, type-token ratio, sentence length, stopwords"]
        ppl["<b>Perplexity Scorer</b><br/>[Component: transformers, distilgpt2]<br/>Per-sentence perplexity, mean and std"]
    end

    web -->|"Uploads files using<br/>[multipart HTTP]"| docs
    web -->|"Adds a document to a corpus using<br/>[JSON HTTP]"| corpus
    web -->|"Runs detection using<br/>[JSON HTTP]"| analyses
    web -->|"Requests a verdict using<br/>[JSON HTTP]"| predict
    docs -->|"Validates name, extension and size using"| security
    docs -->|"Extracts text using"| ingest
    docs -->|"Counts chunks using"| chunking
    docs -->|"Stores the document in"| store
    corpus -->|"Reads the document from"| store
    corpus -->|"Splits the document into corpus chunks using"| chunking
    analyses -->|"Reads the document and corpus chunks from"| store
    analyses -->|"Runs detection with"| detect
    analyses -->|"Builds the report with"| reporting
    detect -->|"Splits the query into chunks using"| chunking
    detect -->|"Gets the algorithm from"| registry
    registry -->|"Creates a fresh instance of"| algos
    algos -->|"Downloads all-MiniLM-L6-v2 for embeddings from<br/>[HTTPS] (inferred)"| hf
    predict -->|"Reads the document from"| store
    predict -->|"Scores the text with"| clf
    clf -->|"Extracts features using"| feats
    clf -->|"Loads the trained model from AI_CLASSIFIER_PATH using<br/>[joblib]"| modelf
    feats -->|"Requests perplexity from, when the model loads"| ppl
    ppl -->|"Downloads distilgpt2 from<br/>[HTTPS] (inferred)"| hf

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class web,modelf,store c4container
    class docs,corpus,analyses,predict,security,ingest,chunking,detect,registry,algos,reporting,clf,feats,ppl c4component
    class hf c4external
    style apiBoundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

### Elements

| Element | Type | Technology | Responsibility | Source path |
|---------|------|------------|----------------|-------------|
| Documents Router | Component | FastAPI | `POST /api/v1/documents`: checks the name, reads the body, checks the size, extracts text, stores it (201) | `backend/app/routers/documents.py` |
| Corpus Router | Component | FastAPI | `POST /api/v1/corpus` (201) and `GET /api/v1/corpus`: chunks a stored document and adds it to a corpus | `backend/app/routers/corpus.py` |
| Analyses Router | Component | FastAPI | `POST /api/v1/analyses/detect`: 404 for an unknown document, 409 for an empty corpus | `backend/app/routers/analyses.py` |
| Predict Router | Component | FastAPI | `POST /api/v1/predict`: 404 for an unknown document, returns label, probabilities, features and model version | `backend/app/routers/predict.py` |
| Health Router | Component | FastAPI | `GET /healthz` (liveness) and `GET /readyz` (readiness flag) | `backend/app/routers/health.py` |
| Security Service | Component | Python | Keeps the last path part of a filename, allows `.pdf`, `.txt`, `.docx`, caps size, escapes HTML | `backend/app/services/security.py` |
| Ingest Service | Component | pypdf, docx2txt | Turns bytes into text by extension. A missing parser library raises `IngestError` (415). | `backend/app/services/ingest.py` |
| Chunking Service | Component | Python | Sentence-aware chunks: about 200 words for queries, 200 with a 400-word hard cap for corpora | `backend/app/services/chunking.py` |
| Document Store | Component | Python dict and `threading.Lock` | Documents and corpora in memory, keyed by `doc_` and `corpus_` IDs | `backend/app/services/document_store.py` |
| Detect Service | Component | Python | Chunks the query, calls `fit` and `score` on one algorithm | `backend/app/services/detect_service.py` |
| Algorithm Registry | Component | Python dict | Maps `jaccard`, `tfidf`, `embeddings` and `winnowing` to classes | `backend/app/services/algorithms/registry.py` |
| Similarity Algorithms | Component | scikit-learn, sentence-transformers | Four algorithms behind one protocol (see [ADR-0004](../04-adr/0004-pluggable-similarity-algorithms.md)) | `backend/app/services/algorithms/` |
| Reporting Service | Component | Python | Builds the report. Escapes snippets and cuts them to 240 characters. | `backend/app/services/reporting.py` |
| Authenticity Classifier | Component | scikit-learn or heuristic | Loads the joblib pipeline if it exists and loads. Otherwise uses `heuristic-v1`. | `backend/app/services/ai_detect/classifier.py` |
| Feature Extractor | Component | numpy | Six features: perplexity mean and std, burstiness, type-token ratio, average sentence length, stopword ratio | `backend/app/services/ai_detect/features.py` |
| Perplexity Scorer | Component | transformers, torch | Per-sentence perplexity with `distilgpt2`. Returns 50.0 and 10.0 if no sentence can be scored. | `backend/app/services/ai_detect/perplexity.py` |

### Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Web App | Documents, Corpus, Analyses and Predict Routers | Calls the endpoints under `/api/v1` | HTTP, JSON and multipart |
| Documents Router | Security Service, Ingest Service, Chunking Service, Document Store | Validates, extracts, counts chunks, stores | In-process calls |
| Analyses Router | Detect Service, Reporting Service, Document Store | Detection and report | In-process calls |
| Detect Service | Chunking Service, Algorithm Registry | Chunks the query; creates the algorithm | In-process calls |
| Similarity Algorithms | Hugging Face Hub | Embeddings model download (first use) | HTTPS (inferred) |
| Predict Router | Document Store, Authenticity Classifier | Reads the document; scores it | In-process calls |
| Authenticity Classifier | Feature Extractor, Classifier Model File | Features; trained model file | In-process; joblib |
| Perplexity Scorer | Hugging Face Hub | `distilgpt2` download (first use), revision `main` | HTTPS (inferred) |

### Training CLI (offline)

`python -m app.services.ai_detect.train` reads `backend/data/ai_train.csv` (columns `text` and `label`), extracts features, fits a `StandardScaler` and `LogisticRegression` pipeline with 5-fold cross-validation, and writes the joblib file. It is not part of the request path. `make backend-train` runs it.

## Web App

```mermaid
flowchart TB
    api["<b>API Server</b><br/>[Container: FastAPI]"]
    ls[("<b>Browser Local Storage</b><br/>[Container: localStorage]")]
    subgraph webBoundary ["Web App [Container: React SPA]"]
        shell["<b>App Shell</b><br/>[Component: React]<br/>Header, navigation and error boundary"]
        router["<b>Router</b><br/>[Component: react-router-dom 7]<br/>Lazy-loads the five pages"]
        pages["<b>Pages</b><br/>[Component: React]<br/>Home, Detect, Predict, Corpus and History"]
        comps["<b>Components</b><br/>[Component: React]<br/>Dropzone, algorithm picker, match highlight, score card, bars"]
        hook["<b>Upload Hook</b><br/>[Component: React hook]<br/>Loading, error and data state for an upload"]
        client["<b>API Client</b><br/>[Component: fetch wrapper]<br/>apiFetch and one function per endpoint"]
    end

    shell -->|"Renders the matched route through"| router
    router -->|"Renders lazily loaded"| pages
    pages -->|"Render"| comps
    pages -->|"Upload files with"| hook
    hook -->|"Uploads through"| client
    pages -->|"Calls endpoints through"| client
    client -->|"Calls /api/v1 using VITE_API_BASE_URL<br/>[HTTP, JSON and multipart]"| api
    pages -->|"History page reads pd_history_v1 from"| ls

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    class api,ls c4container
    class shell,router,pages,comps,hook,client c4component
    style webBoundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

### Elements

| Element | Type | Technology | Responsibility | Source path |
|---------|------|------------|----------------|-------------|
| App Shell | Component | React | Header, navigation links and outlet for routes | `frontend/src/App.tsx` |
| Router | Component | react-router-dom 7 | Routes `/`, `/detect`, `/predict`, `/corpus`, `/history`, lazy-loaded | `frontend/src/router.tsx` |
| Pages | Component | React | DetectPage, PredictPage, CorpusPage, HistoryPage, HomePage | `frontend/src/pages/` |
| Components | Component | React | FileDropzone (10 MB and type checks), AlgorithmPicker, MatchHighlight, ProbBar, ScoreCard, ErrorBoundary, Spinner | `frontend/src/components/` |
| Upload Hook | Component | React | `useUpload`: loading, error and data state around `uploadDocument` | `frontend/src/hooks/useUpload.ts` |
| API Client | Component | fetch | `apiFetch` turns non-2xx responses into `ApiError`; endpoint functions per area | `frontend/src/api/` |

Types that mirror the backend schemas are in `frontend/src/types/api.ts`. They are copied by hand (see [ADR-0002](../04-adr/0002-fastapi-backend-react-frontend.md)).

**Evidence:** `backend/app/routers/`, `backend/app/services/`, `backend/app/services/ai_detect/`, `backend/app/services/algorithms/`, `backend/app/services/ai_detect/train.py`, `frontend/src/router.tsx`, `frontend/src/pages/`, `frontend/src/hooks/useUpload.ts`, `frontend/src/api/client.ts`
