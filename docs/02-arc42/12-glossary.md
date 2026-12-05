# 12. Glossary

Terms are sorted alphabetically. They describe this project. Standard terms are defined only where this project uses them in a specific way.

| Term | Definition |
|------|------------|
| ADR | Architecture Decision Record. A short, dated record of one decision. See [../04-adr/README.md](../04-adr/README.md). |
| AI-generated | The `ai` label. A document that the classifier judges to be written by a language model. |
| arc42 | The architecture documentation template used in this folder. |
| Authenticity | The three-way estimate of `human`, `ai` or `plagiarised` returned by the predict endpoint. |
| Burstiness | Variation in sentence length: the standard deviation divided by the mean of the token counts per sentence. Low values are typical of templated text. |
| C4 model | The architecture diagram method (context, container, component, code) used in [../03-c4-model/](../03-c4-model/README.md). |
| Chunk | A piece of text built by `chunk_text`. Query chunks aim for about 200 words. Corpus chunks use the same chunker with a 400-word hard cap. |
| Container (C4 sense) | Anything that runs or stores data separately: a web app, a server, a file, a browser store. Not the same as a Docker container. |
| Corpus | A named set of reference chunks that detection compares against. Held in memory. |
| Cosine similarity | Angle-based similarity of two vectors. The score is the dot product of normalised vectors. |
| Document | An uploaded file after text extraction, stored under a `doc_` ID with its SHA-256 and size. |
| Embedding | A fixed-length vector for a text, made by a sentence-transformer model (`all-MiniLM-L6-v2`, 384 dimensions). |
| Heuristic-v1 | The hand-written fallback classifier used when no trained model file loads. Its `model_version` is `heuristic-v1`. |
| Jaccard index | The size of the overlap of two sets divided by the size of their union. Used on word 5-gram sets here. |
| Logistic regression | The linear classifier at the end of the trained pipeline. |
| MADR | Markdown Architectural Decision Records, the ADR format used in [../04-adr/](../04-adr/README.md). |
| MOSS | A plagiarism detection system for source code. The winnowing algorithm comes from its design. |
| Perplexity | How surprised a language model is by a text. Lower values mean more predictable text. Measured here with `distilgpt2`, one value per sentence. |
| Plagiarised | The `plagiarised` label. In the classifier notes it means copied text with very low burstiness and long sentences. |
| RTM | Requirements traceability matrix. Maps each requirement to its design, code, tests and status. See [../05-rtm/README.md](../05-rtm/README.md). |
| Shingle | A word n-gram. The Jaccard algorithm compares sets of shingles. |
| Stopword | A common function word such as "the" or "and". The share of these tokens is one feature. |
| TF-IDF | Term frequency times inverse document frequency, with unigrams and bigrams, here with sublinear term frequency. |
| Type-token ratio | The number of unique words divided by the number of words. A rough measure of vocabulary variety. |
| Winnowing | A fingerprinting method. It keeps the minimum hash in each window of k-gram hashes (k=5, window 4 here). |

**Evidence:** `backend/app/services/ai_detect/features.py`, `backend/app/services/ai_detect/classifier.py`, `backend/app/services/ai_detect/perplexity.py`, `backend/app/services/algorithms/`, `backend/app/services/chunking.py`, `backend/app/services/document_store.py`, `backend/app/services/algorithms/embeddings.py`
