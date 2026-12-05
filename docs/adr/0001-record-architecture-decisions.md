# ADR-0001: Record architecture decisions

**Date**: 2026-12-05
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is
unknown. This record was written on the date shown above.

## Context
The project makes several structural choices, such as the stack, the in-memory store and the
choice of similarity algorithms. The reasons for these choices are spread across
`THINKING_PATTERN.md`, `SECURITY.md` and the code itself. A new contributor cannot see which
choices were deliberate and which were early MVP shortcuts. The repo has no ADR folder before this
one.

## Decision
We record architecture decisions as numbered Markdown files in `docs/adr/`, using the Nygard format.
Accepted records are not edited. A changed decision gets a new record that supersedes the old one.

## Alternatives Considered
### Alternative 1: Keep decisions only in `THINKING_PATTERN.md`
- **Pros**: One file already exists. It also records the build phases.
- **Cons**: It mixes history, process and rules. It has no status or supersede trail.
- **Why not**: The file is a phase log, not a decision register (inferred).

### Alternative 2: Record decisions in the arc42 architecture section only
- **Pros**: One place for the whole architecture.
- **Cons**: Sections change in place, so the history of a decision is lost.
- **Why not**: arc42 links to the ADRs instead of replacing them (this is the plan used here).

## Consequences
### Positive
- Each important decision has a status, a date source and visible trade-offs.
- Reviewers can see when a decision was made and what it replaced.

### Negative
- Records must be written and kept up to date by hand.

### Risks
- Backfilled records may describe intent that the code does not fully show. Each
  backfilled record says so in its context.
