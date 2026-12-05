# 9. Architecture decisions

Each decision is one MADR record in [../04-adr/](../04-adr/README.md). The index in that folder is the source of truth for status.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](../04-adr/0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-05 |
| [0002](../04-adr/0002-fastapi-backend-react-frontend.md) | Use FastAPI for the backend and React with Vite for the frontend | accepted | 2026-10-10 |
| [0003](../04-adr/0003-in-memory-document-store.md) | Keep documents and corpora in process memory | accepted | 2026-10-10 |
| [0004](../04-adr/0004-pluggable-similarity-algorithms.md) | Expose similarity algorithms through one protocol and registry | accepted | 2026-10-10 |
| [0005](../04-adr/0005-lexical-authenticity-classifier.md) | Classify authenticity with lexical features and a logistic regression pipeline | accepted | 2026-10-10 |
| [0006](../04-adr/0006-two-container-docker-deployment.md) | Ship as two Docker images with nginx in front of the SPA | accepted | 2026-10-10 |
| [0007](../04-adr/0007-load-language-models-from-hugging-face-hub.md) | Load language models from the Hugging Face Hub on first use | accepted | 2026-10-10 |

The dates for ADR-0002 to ADR-0007 are the earliest commits that add the code for each decision. The original reasoning was not recorded, so the records were reconstructed from the code. ADR-0001 is dated by the commit that first added the ADR folder.

**Evidence:** `docs/04-adr/`, git history (`git log --diff-filter=A`)
