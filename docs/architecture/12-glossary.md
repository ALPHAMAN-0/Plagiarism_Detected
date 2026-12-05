# 12. Glossary

| Term | Meaning in this repo |
| --- | --- |
| AI-generated | The `ai` label. A document that the classifier judges to be written by a language model. |
| arc42 | The architecture documentation template used in this folder. |
| ADR | Architecture Decision Record. A short, dated note on one decision. See [../adr/README.md](../adr/README.md). |
| Authenticity | The three-way estimate of `human`, `ai` or `plagiarised`. |
| Burstiness | Variation in sentence length, measured as standard deviation divided by mean of token counts per sentence. Low values are typical of templated text. |
| Chunk | A piece of text built by `chunk_text`. Query chunks aim for about 200 words. Corpus chunks use the same chunker with its default target and a 400-word hard cap. |
| Corpus | A named set of reference chunks that detection compares against. Held in memory. |
| Cosine similarity | Angle-based similarity of two vectors. The score is the dot product of normalised vectors. |
| Document | An uploaded file after text extraction, stored under a `doc_` ID. |
| Embedding | A fixed-length vector for a text, made by a sentence-transformer model. |
| Heuristic-v1 | The hand-written fallback classifier used when no trained model file exists. |
| Jaccard index | Size of the overlap of two sets divided by size of their union. Used on word n-gram sets. |
| Logistic regression | The linear classifier at the end of the trained pipeline. |
| MOSS | A plagiarism detection system for source code. Winnowing comes from its design. |
| Perplexity | How surprised a language model is by a text. Lower values mean more predictable text. Measured with `distilgpt2`. |
| Plagiarised | The `plagiarised` label. Meaning inferred from the classifier notes: copied text with very low burstiness and long sentences. |
| RTM | Requirements traceability matrix. See [../requirements/traceability-matrix.md](../requirements/traceability-matrix.md). |
| Shingle | A word n-gram, used by the Jaccard algorithm. |
| Stopword | A common function word such as "the" or "and". The share of these is a feature. |
| TF-IDF | Term frequency times inverse document frequency. Used with unigrams and bigrams here. |
| Type-token ratio | Unique words divided by all words. A rough measure of vocabulary variety. |
| Winnowing | A fingerprinting method. It keeps the minimum hash in each window of k-gram hashes. |
