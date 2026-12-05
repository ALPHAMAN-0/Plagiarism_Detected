# Architecture Decision Records

This folder records the significant technical decisions of Plagiarism_Detected in the [MADR](https://adr.github.io/madr/) format: one file per decision, numbered, never deleted. Accepted records are not edited. A changed decision gets a new record that supersedes the old one.

Records 0002 to 0007 were reconstructed from the code. Their dates are the earliest git evidence, and the original reasoning was not recorded. Points marked `(inferred)` in those files are reconstructed.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-05 |
| [0002](0002-fastapi-backend-react-frontend.md) | Use FastAPI for the backend and React with Vite for the frontend | accepted | 2026-10-10 |
| [0003](0003-in-memory-document-store.md) | Keep documents and corpora in process memory | accepted | 2026-10-10 |
| [0004](0004-pluggable-similarity-algorithms.md) | Expose similarity algorithms through one protocol and registry | accepted | 2026-10-10 |
| [0005](0005-lexical-authenticity-classifier.md) | Classify authenticity with lexical features and a logistic regression pipeline | accepted | 2026-10-10 |
| [0006](0006-two-container-docker-deployment.md) | Ship as two Docker images with nginx in front of the SPA | accepted | 2026-10-10 |
| [0007](0007-load-language-models-from-hugging-face-hub.md) | Load language models from the Hugging Face Hub on first use | accepted | 2026-10-10 |

The blank template is [template.md](template.md).

## Adding a decision

1. Copy [template.md](template.md) to the next free number: `NNNN-short-title.md`.
2. Fill it in with `status: proposed`, and include it in the same commit (or pull request) as the code change.
3. Set `status: accepted` when the change is merged. Add a row to this table and to [arc42 §9](../02-arc42/09-architecture-decisions.md).
4. To change an accepted decision, write a new ADR and set the old one to `superseded by ADR-NNNN`. Do not edit the old ADR's content.
