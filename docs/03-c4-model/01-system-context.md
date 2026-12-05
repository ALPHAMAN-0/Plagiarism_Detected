# C4 Level 1: System Context, Plagiarism_Detected

This diagram shows the system as one box, the people who use it and the external system it calls. It is for everyone, including people who have never seen the code.

```mermaid
flowchart TB
    user(["<b>End user</b><br/>[Person]<br/>Uploads a document and reads the matches or the verdict"])
    maint(["<b>Maintainer</b><br/>[Person]<br/>Trains the classifier and maintains the code"])
    sys["<b>Plagiarism_Detected</b><br/>[Software System]<br/>Checks documents against reference corpora and estimates whether a text is human, AI or plagiarised"]
    hf["<b>Hugging Face Hub</b><br/>[External System]<br/>Serves the distilgpt2 and all-MiniLM-L6-v2 model files"]

    user -->|"Uploads files and reads results using<br/>[HTTP, browser]"| sys
    maint -->|"Trains the classifier from a CSV using<br/>[Python CLI]"| sys
    sys -->|"Downloads model weights on first use using<br/>[HTTPS] (inferred)"| hf

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class user,maint c4person
    class sys c4system
    class hf c4external
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| End user | Person | Browser | Uploads `.txt`, `.pdf` or `.docx` files, picks an algorithm and reads matches, scores and probabilities. |
| Maintainer | Person | Python CLI, uv, npm | Trains the classifier with `make backend-train` and changes the code and docs. |
| Plagiarism_Detected | Software system | React, FastAPI, scikit-learn, sentence-transformers | Stores uploads and corpora in memory, runs similarity checks and the authenticity prediction. |
| Hugging Face Hub | External system | Model hosting | Supplies the `distilgpt2` and `all-MiniLM-L6-v2` model files the first time they are used. |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| End user | Plagiarism_Detected | Uploads files and reads results | HTTP in the browser |
| Maintainer | Plagiarism_Detected | Trains the classifier from `backend/data/ai_train.csv` | Python CLI (`app.services.ai_detect.train`) |
| Plagiarism_Detected | Hugging Face Hub | Downloads model weights on first use | HTTPS (inferred) |

The system has no user accounts, no login and no database. The optional `X-API-Key` is read from settings but not checked (see [arc42 §11](../02-arc42/11-risks-and-technical-debt.md)).

**Evidence:** `backend/app/routers/documents.py`, `backend/app/routers/predict.py`, `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/embeddings.py`, `backend/app/services/ai_detect/train.py`, `Makefile`
