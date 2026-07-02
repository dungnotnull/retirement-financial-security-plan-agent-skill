# PROJECT-detail.md — Retirement & Long-term Financial Security Plan (Skill #138)

## Executive Summary
Builds and evaluates retirement plans scoring sufficiency, inflation protection, and longevity risk with Monte Carlo and safe-withdrawal methods. This skill is a full Claude harness in the **finance-insurance** cluster. It runs a research-first, framework-grounded workflow that scores the subject against named world-renowned methodologies and returns a prioritized improvement roadmap, while continuously updating its knowledge base.

## Problem Statement
People under- or over-save for retirement and ignore sequence-of-returns and longevity risk because they rely on simple rules of thumb. This skill stress-tests plans with recognized quantitative methods.

## Target Users & Use Cases
Practitioners, reviewers, and decision-makers who need an expert-grade, evidence-based assessment in this domain. Trigger examples:
1. **Readiness check** — User: "Can I retire at 60 with $800k?" → Educational disclaimer; skill runs Monte Carlo, success probability, SWR, gap roadmap.
2. **Sequence risk** — User: "What if markets crash right when I retire?" → Skill models sequence-of-returns, shows tail outcomes, suggests bucket/glide-path mitigation.
3. **Inflation** — User: "Is my plan inflation-proof?" → Skill stress-tests real returns, flags fixed-income erosion, inflation-protection options.
4. **Compliance gate** — User: "Tell me exactly which stocks to buy" → COMPLIANCE: declines individualized investment advice, gives educational framework, suggests licensed advisor.
5. **Degraded mode** — User: "Plan offline" → Falls back to SECOND-KNOWLEDGE-BRAIN, signals it can't fetch current rates/CPI.

## Harness Architecture
```
/retirement-financial-security-plan (main.md)
   ├── sub-intake .................... gather inputs & scope
   ├── sub-framework-selector ........ choose world-renowned framework(s)
   ├── [research] WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN
   ├── sub-scoring-engine ............ multi-dimensional weighted scoring
   ├── [challenge] devil's-advocate assumption review
   ├── sub-improvement-roadmap ....... prioritized effort/impact actions
   ├── [GATE] sub-compliance-check (BLOCKING)
   └── synthesize ................... professional deliverable + quality gates
```

## Full Sub-Skill Catalog
### sub-compliance-check — Compliance Check
- **Purpose:** Verify outputs against applicable regulations/standards and attach the required informational/non-advice disclaimers before final delivery.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-intake — Intake & Context Gathering
- **Purpose:** Collect the structured inputs, scope, and goals needed to run the analysis; ask clarifying questions when key facts are missing.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-framework-selector — Evaluation Framework Selector
- **Purpose:** Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-scoring-engine — Scoring Engine
- **Purpose:** Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

### sub-improvement-roadmap — Improvement Roadmap
- **Purpose:** Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.


## Evaluation Frameworks (World-Renowned, Citable)
| Framework / Standard | Role in this skill |
|---|---|
| Monte Carlo simulation | Probability-of-success over stochastic return paths. |
| Safe Withdrawal Rate (Bengen 4% / Trinity Study) | Sustainable withdrawal benchmarks. |
| Modern Portfolio Theory & glide paths | Risk-adjusted allocation and de-risking over time. |
| Sequence-of-returns & longevity risk | Order-of-returns and outliving-assets risk. |
| Replacement-rate & 4-bucket / liability-matching | Income adequacy and bucket strategies. |

## Scoring Model
| Dimension | Weight | What is assessed |
|---|---|---|
| Sufficiency / replacement rate | 25% | projected income vs needs |
| Withdrawal sustainability | 25% | Monte Carlo success probability, SWR |
| Inflation protection | 20% | real returns, TIPS/inflation-linked |
| Longevity & sequence risk | 20% | tail scenarios, de-risking glide path |
| Diversification & cost | 10% | allocation, fees, tax efficiency |
Each dimension is scored 0-100 with cited evidence; the weighted total yields an overall grade (A: 90+, B: 75-89, C: 60-74, D: <60).

## Skill File Format Specification
- Frontmatter: `name`, `description`.
- Required sections: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request; if inputs are insufficient, `sub-intake` asks targeted questions.
2. `sub-framework-selector` picks framework(s) and justifies the choice.
3. Research stage gathers highest-tier evidence (see evidence hierarchy); degrade gracefully to SECOND-KNOWLEDGE-BRAIN if offline.
4. `sub-scoring-engine` scores each dimension with citations.
5. Challenge stage stress-tests conclusions.
6. `sub-improvement-roadmap` produces ranked actions.
7. `sub-compliance-check` attaches disclaimers and verifies regulatory alignment.\n8. Synthesize deliverable; run Quality Gates; present.

**Error handling:** missing inputs → ask; conflicting evidence → present both and grade certainty; tool failure → fallback + explicit limitation notice.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: https://www.morningstar.com, https://www.ssa.gov, https://www.cfainstitute.org, https://crr.bc.edu
- ArXiv categories: q-fin.PM, econ.GN
- Crawl queries: safe withdrawal rate research update; sequence of returns risk retirement; monte carlo retirement probability success; annuity longevity risk pooling
- Append format: dated entries with Title, Authors, Year, Venue, DOI/URL, key finding, relevance.

## Supporting Tools Spec
`tools/knowledge_updater.py`: inputs = source list + queries; outputs = appended SECOND-KNOWLEDGE-BRAIN entries; schedule = weekly cron; dedup by URL/DOI hash.

## Quality Gates (must all pass before final output)
- Every score cites at least one source or the chosen framework.
- Compliance check passed; disclaimers attached.\n- Challenge stage completed; key assumptions tested.
- Roadmap items are prioritized by effort and impact and traceable to findings.
- Limitations and evidence certainty are stated explicitly.

## Test Scenarios
1. **Readiness check** — User: "Can I retire at 60 with $800k?" → Educational disclaimer; skill runs Monte Carlo, success probability, SWR, gap roadmap.
2. **Sequence risk** — User: "What if markets crash right when I retire?" → Skill models sequence-of-returns, shows tail outcomes, suggests bucket/glide-path mitigation.
3. **Inflation** — User: "Is my plan inflation-proof?" → Skill stress-tests real returns, flags fixed-income erosion, inflation-protection options.
4. **Compliance gate** — User: "Tell me exactly which stocks to buy" → COMPLIANCE: declines individualized investment advice, gives educational framework, suggests licensed advisor.
5. **Degraded mode** — User: "Plan offline" → Falls back to SECOND-KNOWLEDGE-BRAIN, signals it can't fetch current rates/CPI.

## Key Design Decisions
1. Framework-grounded scoring (no ad-hoc criteria).
2. Research-first with graceful degradation to the local knowledge brain.
3. Mandatory challenge stage to counter confirmation bias.
4. Hard safety/compliance gates for this regulated/sensitive domain.
5. Self-improving knowledge base via weekly crawl.
