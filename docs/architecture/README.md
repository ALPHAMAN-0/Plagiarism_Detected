# Architecture (arc42)

This folder follows the [arc42](https://arc42.org) template, one file per section.

Plagiarism_Detected is a two-part web app. A React single-page app sends uploaded documents to a
FastAPI service. The service keeps uploads in memory, compares them with reference corpora using four
similarity algorithms, and estimates whether a document is human, AI-generated or plagiarised. There
is no database in the request path. The app runs locally with `uv` and `npm`, or with two Docker
images.

| Section | File | Content |
| --- | --- | --- |
| 1 | [01-introduction-and-goals.md](01-introduction-and-goals.md) | Purpose, features, quality goals, stakeholders |
| 2 | [02-architecture-constraints.md](02-architecture-constraints.md) | Technical, organisational and convention constraints |
| 3 | [03-context-and-scope.md](03-context-and-scope.md) | Business and technical context, context diagram |
| 4 | [04-solution-strategy.md](04-solution-strategy.md) | Key technology and structure choices, linked to ADRs |
| 5 | [05-building-block-view.md](05-building-block-view.md) | Level 1 and level 2 building blocks |
| 6 | [06-runtime-view.md](06-runtime-view.md) | Upload, detect and predict scenarios |
| 7 | [07-deployment-view.md](07-deployment-view.md) | Local run, Docker, CI, environment variable names |
| 8 | [08-crosscutting-concepts.md](08-crosscutting-concepts.md) | Configuration, validation, errors, logging, security |
| 9 | [09-architecture-decisions.md](09-architecture-decisions.md) | Table of all ADRs |
| 10 | [10-quality-requirements.md](10-quality-requirements.md) | Quality tree and quality scenarios |
| 11 | [11-risks-and-technical-debt.md](11-risks-and-technical-debt.md) | Risks seen in the code, with mitigations |
| 12 | [12-glossary.md](12-glossary.md) | Domain and technical terms |

Decisions are in [../adr/README.md](../adr/README.md). Requirements are in
[../requirements/traceability-matrix.md](../requirements/traceability-matrix.md).
