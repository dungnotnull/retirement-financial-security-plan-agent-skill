# CLAUDE.md — Retirement & Long-term Financial Security Plan (Skill #138)

**Slug:** `retirement-financial-security-plan`  •  **Cluster:** `finance-insurance`  •  **Source idea:** 138  •  **Phase:** Built (v1)

## Tagline
Builds and evaluates retirement plans scoring sufficiency, inflation protection, and longevity risk with Monte Carlo and safe-withdrawal methods.

## Problem This Skill Solves
People under- or over-save for retirement and ignore sequence-of-returns and longevity risk because they rely on simple rules of thumb. This skill stress-tests plans with recognized quantitative methods.

## Harness Flow Summary
1. **Intake** (`sub-intake`) — gather structured inputs, scope, goals.
2. **Framework selection** (`sub-framework-selector`) — choose named world-renowned framework(s).
3. **Research** (WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN) — gather highest-tier evidence.
4. **Scoring** (`sub-scoring-engine`) — multi-dimensional weighted scores with citations.
5. **Challenge** — devil's-advocate review of assumptions and weak evidence.
6. **Roadmap** (`sub-improvement-roadmap`) — prioritized effort/impact recommendations.
7. **Compliance check** (`sub-compliance-check`) — MANDATORY before final output.\n9. **Synthesize** — assemble the professional deliverable; pass Quality Gates.

## Gates
- **Compliance gate:** `sub-compliance-check` MUST run before the final deliverable, attaching required disclaimers.

## Sub-skills
- `skills/sub-compliance-check.md` — Compliance Check: Verify outputs against applicable regulations/standards and attach the required informational/non-advice disclaimers before final delivery.
- `skills/sub-intake.md` — Intake & Context Gathering: Collect the structured inputs, scope, and goals needed to run the analysis; ask clarifying questions when key facts are missing.
- `skills/sub-framework-selector.md` — Evaluation Framework Selector: Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
- `skills/sub-scoring-engine.md` — Scoring Engine: Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
- `skills/sub-improvement-roadmap.md` — Improvement Roadmap: Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.

## Tools Required
- `WebSearch`, `WebFetch` — live evidence and standards updates
- `Read`, `Write` — load knowledge base, emit deliverables
- `Bash` — run `tools/knowledge_updater.py`
- Skill tool — invoke sub-skills in sequence

## Knowledge Sources
- ArXiv: q-fin.PM, econ.GN
- Authoritative domain sources:
  - https://www.morningstar.com
  - https://www.ssa.gov
  - https://www.cfainstitute.org
  - https://crr.bc.edu
- Crawl queries: safe withdrawal rate research update; sequence of returns risk retirement; monte carlo retirement probability success; annuity longevity risk pooling

## Supporting Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that grows `SECOND-KNOWLEDGE-BRAIN.md` (weekly cron recommended).

## Active Development Tasks
- [x] Scaffold full deliverable set
- [x] Define 5 sub-skills
- [ ] Expand SECOND-KNOWLEDGE-BRAIN with first live crawl
- [ ] Add regression cases from real user runs

## Related Root Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
