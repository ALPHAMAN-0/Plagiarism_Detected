---
status: accepted
date: 2026-12-05
decision-makers: project maintainers
---

# Use Markdown Architectural Decision Records

## Context and Problem Statement

Architectural decisions in this project were not written down, so the reasons behind the current design are hard to recover. How should decisions be recorded so they stay next to the code and are easy to review?

## Decision Drivers

* Decisions must sit next to the code, in the same repository
* A record must show the options and trade-offs, not only the result
* A reviewer must be able to see when a decision was made and what it replaced

## Considered Options

* MADR (Markdown Architectural Decision Records) in `docs/04-adr/`
* Nygard-style ADRs
* A wiki page outside the repository
* No written records

## Decision Outcome

Chosen option: "MADR in `docs/04-adr/`", because it is plain Markdown that lives in the repository, changes in the same commit (or pull request) as the code change, and has a well-known structure that records options and trade-offs, not only the result.

### Consequences

* Good, because every significant decision has a dated, reviewable record.
* Good, because new contributors can read why the design is the way it is.
* Bad, because each significant change needs a short extra document.

### Confirmation

A change to the architecture includes a new ADR in the same commit (or pull request), and the [ADR index](README.md) lists every record. The review checklist in [Docs as Code](../01-docs-as-code/README.md) asks for this.

## More Information

This record replaces the 2026-12-05 Nygard-format record `0001-record-architecture-decisions.md`. That record was written on the same day the `docs/adr/` folder was first committed (`e28a478`). The date above is that commit date, the earliest git evidence of this decision. Decisions made before this record were backfilled from the code. See the [ADR index](README.md). MADR: https://adr.github.io/madr/
