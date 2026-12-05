# Plagiarism_Detected documentation

Last reviewed: 2026-12-05 (reconstructed from the code and repo files).

This folder documents how the application is built, why it is built that way,
and which requirements it meets. Everything here was written from the source
code, configuration and existing repo notes. Statements marked `(inferred)`
are the author's reading of the code and are not stated by the project.

## What is in this folder

| Folder or file | What it holds |
| --- | --- |
| [architecture/README.md](architecture/README.md) | arc42 architecture documentation, sections 01 to 12 |
| [adr/README.md](adr/README.md) | Architecture Decision Records (ADR index, template, records 0001 to 0006) |
| [requirements/traceability-matrix.md](requirements/traceability-matrix.md) | Requirements traceability matrix (RTM): requirements, design, code, tests and status |

Related files outside this folder:

- [README.md](../README.md): product overview and quick start.
- [SECURITY.md](../SECURITY.md): security policy. Some of its claims do not match
  the code. See the gaps in [requirements/traceability-matrix.md](requirements/traceability-matrix.md).
- [THINKING_PATTERN.md](../THINKING_PATTERN.md): build phases and commit conventions.
  It is the main source of dated history used in the ADRs.
- [ARCHITECTURE.md](../ARCHITECTURE.md): the root file is a specification for a
  different project (MiroFish). It is not used as a source here. See
  [architecture/11-risks-and-technical-debt.md](architecture/11-risks-and-technical-debt.md).

## Docs as code

These rules apply to this folder:

1. Docs live in the repository next to the code they describe.
2. Docs are Markdown. Diagrams are Mermaid, so they render on GitHub.
3. A change to behaviour, structure or configuration changes the matching doc in
   the same pull request as the code.
4. A new architectural decision gets a new ADR. Do not rewrite an accepted ADR.
   If a decision changes, write a new ADR that supersedes it and mark the old one
   as superseded.
5. Every new requirement gets a row in the traceability matrix. Every row must
   point to paths that exist in the repository.
6. Do not put secrets, real environment values or personal data in docs. Name
   environment variables only.
