# Retirement & Long-term Financial Security Plan

> A production-grade AI skill for evaluating retirement plans with evidence-based scoring, Monte Carlo simulation, and safe withdrawal rate analysis.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)](https://github.com/dungnotnull/retirement-financial-security-plan-agent-skill)
[![Skill #138](https://img.shields.io/badge/Skill-%23138%20Finance%2FInsurance-orange.svg)](https://github.com/dungnotnull/retirement-financial-security-plan-agent-skill)

## Overview

This skill builds and evaluates retirement plans by scoring sufficiency, inflation protection, and longevity risk using world-renowned frameworks including Monte Carlo simulation, the Bengen 4% Safe Withdrawal Rate, Modern Portfolio Theory, and sequence-of-returns analysis.

It provides a comprehensive, research-first assessment that:
- Evaluates retirement readiness across 5 key dimensions
- Quantifies success probability using Monte Carlo methods
- Identifies sequence-of-returns and longevity risks
- Generates prioritized, traceable improvement recommendations
- Includes mandatory compliance checks and educational disclaimers

## Problem It Solves

People under- or over-save for retirement and ignore sequence-of-returns and longevity risk because they rely on simple rules of thumb. This skill stress-tests plans with recognized quantitative methods, providing:

- Evidence-based assessment rather than guesses
- Probability-based outcomes instead of false certainty
- Framework-grounded recommendations tied to peer-reviewed research
- Transparent uncertainty and risk communication

## Key Features

### 5-Dimension Scoring System

| Dimension | Weight | What It Assesses |
|-----------|--------|------------------|
| Sufficiency / Replacement Rate | 25% | Projected income vs. expected expenses |
| Withdrawal Sustainability | 25% | Monte Carlo success probability, SWR safety |
| Inflation Protection | 20% | Real returns, inflation-hedged assets |
| Longevity & Sequence Risk | 20% | Tail scenarios, de-risking glide path |
| Diversification & Cost Efficiency | 10% | Allocation quality, fees, tax optimization |

### World-Renowned Frameworks

- Monte Carlo Simulation - Probability-of-success analysis
- Safe Withdrawal Rate (Bengen 4% Rule, Trinity Study) - Sustainable withdrawal benchmarks
- Modern Portfolio Theory - Risk-adjusted allocation and glide paths
- Sequence-of-Returns & Longevity Risk - Order-of-returns sensitivity and outliving-assets risk
- Replacement Rate & Liability-Matching - Income adequacy and bucket strategies

### 9-Stage Harness Pipeline

1. Intake - Gather structured context and validate inputs
2. Framework Selection - Choose appropriate analytical methodologies
3. Research - Gather evidence from authoritative sources
4. Scoring - Apply multi-dimensional rubric with citations
5. Challenge - Devil's advocate review of assumptions
6. Roadmap - Generate prioritized recommendations
7. Compliance Check - Mandatory gate with disclaimers
8. Synthesis - Assemble professional deliverable
9. Quality Gates - Verify all standards before output

## Installation

### Prerequisites

- Python 3.8 or higher
- Claude Code with Skill tool support

### Setup

1. Clone the repository:
```bash
git clone https://github.com/dungnotnull/retirement-financial-security-plan-agent-skill.git
cd retirement-financial-security-plan-agent-skill
```

2. Install dependencies for knowledge updater:
```bash
pip install crawl4ai requests beautifulsoup4
```

3. Configure the skill path in your Claude Code settings

### Knowledge Base Updates

Set up weekly cron to auto-update the knowledge base:

```bash
# Add to crontab (weekly on Sundays at 2 AM)
0 2 * * 0 cd /path/to/retirement-financial-security-plan-agent-skill && python tools/knowledge_updater.py
```

## Usage

### Basic Usage

Invoke the skill from Claude Code:

```
Can I retire at 60 with $800,000?
What if markets crash right when I retire?
Is my retirement plan inflation-proof?
```

### Example Scenarios

**Readiness Check:**
```
"Can I retire at 60 with $800k? I'm 50 now, spending $60k/year."
```
→ Educational disclaimer, Monte Carlo analysis, success probability, gap roadmap

**Sequence Risk Assessment:**
```
"What if markets crash right when I retire?"
```
→ Sequence-of-returns analysis, tail outcome modeling, mitigation strategies

**Inflation Protection:**
```
"Is my plan inflation-proof?"
```
→ Real return analysis, inflation hedge evaluation, protection recommendations

**Compliance Gate:**
```
"Tell me exactly which stocks to buy"
```
→ Declines individualized advice, provides educational framework, suggests licensed advisor

## Architecture

### Skill Structure

```
retirement-financial-security-plan/
├── skills/
│   ├── main.md                    # Main harness orchestration
│   ├── sub-intake.md              # Intake & context gathering
│   ├── sub-framework-selector.md  # Framework selection logic
│   ├── sub-scoring-engine.md      # Multi-dimensional scoring
│   ├── sub-improvement-roadmap.md # Prioritized recommendations
│   └── sub-compliance-check.md   # Mandatory compliance gate
├── tools/
│   └── knowledge_updater.py       # Self-improving knowledge pipeline
├── tests/
│   └── test-scenarios.md          # Comprehensive test scenarios
├── SECOND-KNOWLEDGE-BRAIN.md       # Self-improving knowledge base
├── PROJECT-detail.md              # Technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md  # Phase completion tracking
├── CLAUDE.md                      # Project instructions
└── README.md                      # This file
```

### Knowledge Base

The skill maintains a self-improving knowledge base that:

- Crawls authoritative sources weekly (ArXiv, SSA, Morningstar, CFA Institute, CRR.bc.edu)
- Stores research papers with metadata and relevance scores
- Provides cached knowledge when offline
- Deduplicates by URL/DOI hash
- Appends dated entries for traceability

### Compliance & Safety

The skill includes:

- Mandatory compliance gate before any output
- Jurisdiction-specific disclaimers (U.S., EU MiFID II, UK FCA, Canada, Australia)
- Red flag detection for prohibited content
- Educational framing (not professional advice)
- Referrals to licensed professionals when needed

## Scoring Output Example

```
EXECUTIVE SUMMARY

Overall Grade: B (82/100)

Your retirement plan shows good preparation with notable strengths in
withdrawal sustainability and diversification. Key improvements needed
in inflation protection and longevity risk mitigation.

DIMENSION SCORES

┌────────────────────────────────┬────────┬──────────┬─────────┐
│ Dimension                      │ Score  │ Weighted │ Grade   │
├────────────────────────────────┼────────┼──────────┼─────────┤
│ Sufficiency / Replacement Rate  │ 78/100 │ 19.5     │ B       │
│ Withdrawal Sustainability       │ 88/100 │ 22.0     │ A       │
│ Inflation Protection           │ 65/100 │ 13.0     │ C       │
│ Longevity & Sequence Risk       │ 72/100 │ 14.4     │ B       │
│ Diversification & Cost          │ 91/100 │ 9.1      │ A       │
├────────────────────────────────┼────────┼──────────┼─────────┤
│ OVERALL                         │ 82/100 │ 78.0     │ B       │
└────────────────────────────────┴────────┴──────────┴─────────┘

IMPROVEMENT ROADMAP

Quick Wins (Do First):
1. Add I-Bond allocation ($10K/year) → +8 points to Inflation Protection
2. Research Social Security claiming strategies → +5 points to Longevity

Strategic Investments:
3. Implement age-appropriate glide path → +10 points to Sequence Risk
4. Delay retirement to age 62 → +15 points to Sufficiency

Expected Impact: Grade B → Grade A- (82 → 88)
```

## Development

### Project Status

- Version: 1.0.0
- Status: Production Ready
- Completion Date: 2026-07-02
- Total Lines: 6,000+ (production-grade, no dummy code)

### Phases Completed

- Phase 0: Research & Architecture (100%)
- Phase 1: Core Sub-Skills (100%)
- Phase 2: Main Harness + Quality Gates (100%)
- Phase 3: Knowledge Pipeline (100%)
- Phase 4: Testing & Validation (100%)
- Phase 5: Integration & Cross-Skill Wiring (100%)

### Contributing

This skill is part of the finance-insurance cluster. Sub-skills are designed for reusability across sibling skills.

For contributions:
1. Maintain the production-grade standard
2. Add evidence citations for all changes
3. Update relevant documentation
4. Ensure compliance gates pass
5. Add test scenarios for new features

## Documentation

- `PROJECT-detail.md` - Complete technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` - Phase completion tracking
- `SECOND-KNOWLEDGE-BRAIN.md` - Self-improving knowledge base
- `CLAUDE.md` - Project instructions for AI agents

## License

MIT License - See LICENSE file for details

## Disclaimer

This skill provides educational and informational content only. It does not constitute professional financial, legal, tax, or investment advice. Retirement planning involves significant uncertainty and risk. For specific, individualized advice, please consult a licensed financial advisor, tax professional, or attorney licensed in your jurisdiction.

## Acknowledgments

Built with research from:
- Bengen, W. P. (1994) - 4% Rule
- Cooley, P. L. et al. (1998) - Trinity Study
- Kitces, M. (2014) - Sequence Risk
- Pfau, R. D. (2018) - Longevity Risk
- Markowitz, H. (1952) - Modern Portfolio Theory
- Society of Actuaries (2020) - Longevity Data
- And many others cited in SECOND-KNOWLEDGE-BRAIN.md

---

**Skill #138** | **Cluster: Finance-Insurance** | **Status: Production Ready**

For updates and issues, visit: https://github.com/dungnotnull/retirement-financial-security-plan-agent-skill
