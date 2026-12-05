# Plagiarism_Detected: documentation

Plagiarism_Detected is a two-part web app. A React single-page app uploads a `.txt`, `.pdf` or `.docx` file to a FastAPI service. The service checks the file against named reference corpora with one of four similarity algorithms, and estimates whether the text is human-written, AI-generated or plagiarised. The app is an MVP: uploads and corpora live in process memory.

## The five pillars

| # | Pillar | What it answers | Start here |
|---|--------|-----------------|------------|
| 1 | Docs as Code | How these docs are written, reviewed and kept current | [01-docs-as-code](01-docs-as-code/README.md) |
| 2 | arc42 | The whole architecture, in 12 standard sections | [02-arc42](02-arc42/README.md) |
| 3 | C4 model | Architecture diagrams: context → containers → components → code | [03-c4-model](03-c4-model/README.md) |
| 4 | ADR (MADR) | Why each significant technical decision was made | [04-adr](04-adr/README.md) |
| 5 | RTM | Requirement → design → code → test, and the gaps | [05-rtm](05-rtm/README.md) |

## Where to start

| You are… | Read |
|----------|------|
| New to the project | [arc42 §1 Introduction](02-arc42/01-introduction-and-goals.md), then [C4 Level 1](03-c4-model/01-system-context.md) and [Level 2](03-c4-model/02-container.md) |
| About to change the code | [Docs as Code guide](01-docs-as-code/README.md) and [ADR index](04-adr/README.md) |
| Reviewing or testing | [Traceability matrix](05-rtm/README.md) |
| Running or deploying it | [arc42 §7 Deployment view](02-arc42/07-deployment-view.md) |
| Looking for known problems | [arc42 §11 Risks and technical debt](02-arc42/11-risks-and-technical-debt.md) |

## Other documentation

These files are outside `docs/`. They were not changed by this documentation set.

- [README.md](../README.md): product overview and quick start. Its quick start mentions `make test`, which the Makefile does not define (the Makefile has `backend-test` and `frontend-test`).
- [SECURITY.md](../SECURITY.md): security policy. Several of its claims (API key checks, rate limits, MIME sniffing, files stored on disk) are not in the code. See [arc42 §11](02-arc42/11-risks-and-technical-debt.md).
- [THINKING_PATTERN.md](../THINKING_PATTERN.md): build phases and commit conventions. It is the main dated history used by the ADRs.
- [ARCHITECTURE.md](../ARCHITECTURE.md): a specification for a different project (MiroFish). It is not a source for these docs.
- [.claude/tdd/plagiarism-detected-build.tdd.md](../.claude/tdd/plagiarism-detected-build.tdd.md): test-driven build plan and user journeys.
- [.puku-cli/skills/commit-thinking/SKILL.md](../.puku-cli/skills/commit-thinking/SKILL.md): commit rules for this project.

## Status

| Generated | Commit | Scope |
|-----------|--------|-------|
| 2026-12-06 | `e28a478` | Whole repository. Moved from the 2026-12-05 layout into the five pillars. Every fact was re-checked against the code at this commit. |
