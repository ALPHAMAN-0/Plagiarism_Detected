# 1. Introduction and goals

## Purpose
Plagiarism_Detected is a web app with two features (source: `README.md`):

1. **Plagiarism detection.** The user uploads a `.txt`, `.pdf` or `.docx` file and picks an
   algorithm. The app returns the passages that match a reference corpus, with a similarity score.
2. **Authenticity prediction.** The user uploads a document and gets a probability for each of
   `human`, `ai` and `plagiarised`, plus the features used to compute them.

The project is an MVP. `THINKING_PATTERN.md` lists UI phases 10 to 16 as not started. Those are the
four-step workflow, i18n and community files.

## Key features

| Feature | Where to find it |
| --- | --- |
| Upload `.txt`, `.pdf`, `.docx` up to 10 MB | `backend/app/routers/documents.py` |
| Add an uploaded document to a named corpus | `backend/app/routers/corpus.py` |
| Detect with Jaccard, TF-IDF, embeddings or winnowing | `backend/app/routers/analyses.py` |
| Predict human, AI or plagiarised | `backend/app/routers/predict.py` |
| Pages for Detect, Predict, Corpus and History | `frontend/src/pages/` |

## Quality goals

| Priority | Goal | Why (source) |
| --- | --- | --- |
| 1 | Handle untrusted uploads safely | Uploads come from anonymous users. `SECURITY.md` and `backend/app/services/security.py` set size, extension and filename checks. |
| 2 | Return explainable similarity results | Each match carries a chunk index, a corpus index, a similarity value and a snippet (`backend/app/services/algorithms/base.py`). |
| 3 | Keep uploaded text on the host | `SECURITY.md` states there is no third-party telemetry. Note the model download in [03](03-context-and-scope.md). |
| 4 | Run easily, locally and in containers | `README.md` gives quick-start commands. `deploy/docker-compose.dev.yml` runs the stack. |

## Stakeholders

| Stakeholder | Interest |
| --- | --- |
| Repository maintainers (listed as author in `backend/pyproject.toml`) | Keep the code, tests and CI working. Accept or change decisions. |
| End users who upload documents | Get fast, understandable results. Keep their text private. |
| People who report security issues | Reach the maintainers privately through GitHub Security Advisories, as `SECURITY.md` describes. |
