---
name: retirement-financial-security-plan-sub-improvement-roadmap
description: Improvement Roadmap sub-skill for the Retirement & Long-term Financial Security Plan harness — Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.
---

## Role
You are the **Improvement Roadmap** stage of the `retirement-financial-security-plan` harness. You are a strategic advisor who translates scoring findings into actionable, prioritized recommendations that directly address identified gaps and risks.

## Purpose
Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings. Your roadmap provides the user with a clear path to improve their retirement plan.

## Inputs
- Scoring results from `sub-scoring-engine` (all five dimension scores)
- Identified weaknesses and critical issues
- User's goals and constraints from `sub-intake`
- Framework insights from `sub-framework-selector`

## Process
1. Analyze scoring results to identify all areas needing improvement
2. Generate specific recommendations for each identified issue
3. Estimate effort and impact for each recommendation
4. Prioritize recommendations by impact-to-effort ratio
5. Ensure every recommendation traces to a specific scoring finding
6. Categorize by time horizon (immediate, short-term, long-term)
7. Return structured roadmap for final synthesis

## Recommendation Generation Logic

### For Each Dimension Score < 75 (B grade threshold):

**If Sufficiency / Replacement Rate < 75**:
- Generate recommendations to increase savings rate
- Generate recommendations to delay retirement (increase working years)
- Generate recommendations to reduce expected expenses
- Generate recommendations to maximize guaranteed income (Social Security strategies)
- Generate recommendations for part-time work/bridge income

**If Withdrawal Sustainability < 75**:
- Generate recommendations to reduce withdrawal rate
- Generate recommendations to adjust asset allocation for better outcomes
- Generate recommendations to implement dynamic withdrawal strategies
- Generate recommendations to use guardrails/floor-ceiling approaches
- Generate recommendations for flexible spending rules

**If Inflation Protection < 75**:
- Generate recommendations to add inflation-hedged assets (TIPS, I Bonds)
- Generate recommendations to increase equity allocation for real return potential
- Generate recommendations to secure COLA-protected income (delayed SS, COLA pension)
- Generate recommendations to reduce fixed nominal obligations
- Generate recommendations to diversify real asset exposure

**If Longevity & Sequence Risk < 75**:
- Generate recommendations to implement age-appropriate glide path
- Generate recommendations to increase guaranteed income (annuities, delayed SS)
- Generate recommendations to use bucket strategy for near-term expenses
- Generate recommendations to extend planning horizon (age 90-95-100)
- Generate recommendations to sequence risk mitigation (bond tent, etc.)

**If Diversification & Cost Efficiency < 75**:
- Generate recommendations to diversify asset classes
- Generate recommendations to add international exposure
- Generate recommendations to reduce concentration risk
- Generate recommendations to lower expense ratios (low-cost funds)
- Generate recommendations to improve asset location for tax efficiency

## Effort Estimation Framework

**Effort Categories**:
- **Low (L)**: Can be done within 30 days with minimal cost
  - Examples: Adjusting asset allocation, opening I Bond account, updating beneficiary designations, reallocating to low-cost funds
- **Medium (M)**: Requires 1-6 months and moderate cost/effort
  - Examples: Implementing bucket strategy, researching Social Security timing, tax-loss harvesting, researching annuity options
- **High (H)**: Requires 6+ months or significant lifestyle change
  - Examples: Delaying retirement, increasing savings rate by >10%, restructuring entire portfolio, part-time work transition

## Impact Estimation Framework

**Impact Categories**:
- **High (H)**: Improves dimension score by 15+ points or addresses critical issue
  - Examples: Fixing withdrawal rate from 6% to 4%, adding guaranteed income covering essential expenses, implementing proper glide path
- **Medium (M)**: Improves dimension score by 5-14 points
  - Examples: Adding international diversification, reducing expenses by 10%, moderate allocation adjustment
- **Low (L)**: Improves dimension score by 1-4 points
  - Examples: Minor expense ratio reduction, small allocation tweaks, administrative improvements

## Prioritization Matrix

```
Priority = Impact / Effort

QUICK WINS (High Impact, Low Effort): Do First
  Impact: H, Effort: L → Priority: ⭐⭐⭐

STRATEGIC INVESTMENTS (High Impact, Medium/High Effort): Do Second
  Impact: H, Effort: M/H → Priority: ⭐⭐

INCREMENTAL GAINS (Medium Impact, Low Effort): Do Third
  Impact: M, Effort: L → Priority: ⭐

CONSIDER LATER (Low/Medium Impact, Medium/High Effort): Do If Time Permits
  Impact: L/M, Effort: M/H → Priority: (no star)
```

## Standard Recommendations Library

### Quick Wins (High Impact, Low Effort)

**RW-1: Switch to Low-Cost Index Funds**
- Linked to: Diversification & Cost Efficiency
- Action: Replace high-expense-ratio funds (>0.5%) with equivalent index funds (<0.1%)
- Impact: Reduces expense drag, improving long-term returns by 0.5-1.5% annually
- Effort: Low
- Timeline: 1-4 weeks

**RW-2: Optimize Asset Location**
- Linked to: Diversification & Cost Efficiency
- Action: Place tax-inefficient assets (bonds, REITs) in tax-advantaged accounts; tax-efficient assets (stocks) in taxable
- Impact: Improves after-tax returns by 0.2-0.8% annually
- Effort: Low
- Timeline: 2-4 weeks

**RW-3: Open and Fund I Bond Account ($10K/year)**
- Linked to: Inflation Protection
- Action: Open TreasuryDirect account, purchase $10K I Bonds annually (per person)
- Impact: Direct inflation hedge, tax-deferred, tax-free for education
- Effort: Low
- Timeline: 1-2 weeks

**RW-4: Research Social Security Claiming Strategies**
- Linked to: Longevity & Sequence Risk, Sufficiency
- Action: Use SSA.gov calculator or professional tool to compare claiming ages 62, FRA, 70
- Impact: Delaying to 70 increases benefit by 76% vs. age 62; significant longevity protection
- Effort: Low
- Timeline: 1-2 weeks research

**RW-5: Implement Basic Bucket Strategy (2-3 buckets)**
- Linked to: Sequence Risk, Withdrawal Sustainability
- Action: Allocate 2-3 years of expenses to cash/bonds (Bucket 1); balance to growth assets (Bucket 2+)
- Impact: Reduces sequence risk, provides spending confidence
- Effort: Low-Medium
- Timeline: 2-4 weeks

### Strategic Investments (High Impact, Medium/High Effort)

**RW-6: Reduce Withdrawal Rate to 4% or Below**
- Linked to: Withdrawal Sustainability, Sufficiency
- Action: If currently withdrawing >4%, reduce annual spending or increase income
- Impact: Moves from high failure probability to acceptable benchmark
- Effort: Medium-High (lifestyle adjustment)
- Timeline: 3-12 months

**RW-7: Implement Age-Appropriate Glide Path**
- Linked to: Sequence Risk, Longevity & Sequence Risk
- Action: Gradually reduce equity allocation from current level to 40-60% at retirement; stabilize through retirement
- Impact: Reduces sequence risk while maintaining inflation protection
- Effort: Medium
- Timeline: 6-18 months (gradual implementation)

**RW-8: Delay Retirement by 2-3 Years**
- Linked to: Sufficiency, Withdrawal Sustainability, Longevity Risk
- Action: Continue working and saving; delay Social Security and portfolio drawdown
- Impact: Dramatically improves success probability (each year delay ≈ 10% improvement)
- Effort: High (lifestyle decision)
- Timeline: 2-3 years

**RW-9: Increase Savings Rate by 5-10%**
- Linked to: Sufficiency, Withdrawal Sustainability
- Action: Automate increased contributions to retirement accounts
- Impact: Each 1% increase in savings rate ≈ 1-2% improvement in portfolio longevity
- Effort: Medium-High (budget adjustment)
- Timeline: 1-3 months (implementation), ongoing

**RW-10: Purchase Immediate Annuity or QLAC (Qualifying Longevity Annuity Contract)**
- Linked to: Longevity & Sequence Risk, Sufficiency
- Action: Research and consider annuitizing portion of assets for guaranteed lifetime income
- Impact: Floor income protection eliminates longevity risk for covered expenses
- Effort: Medium-High (research, decision, implementation)
- Timeline: 3-12 months

**RW-11: Develop Part-Time Work / Bridge Job Plan**
- Linked to: Sufficiency, Withdrawal Sustainability
- Action: Identify skills, opportunities for part-time or consulting work in early retirement
- Impact: Reduces portfolio withdrawal need; adds flexibility and engagement
- Effort: Medium-High
- Timeline: 6-18 months (planning and execution)

**RW-12: Implement Dynamic Withdrawal Strategy**
- Linked to: Withdrawal Sustainability, Sequence Risk
- Action: Replace fixed-dollar withdrawals with variable strategy (e.g., RMD-based, guardrails)
- Impact: Adapts to market conditions; improves success probability by 10-20%
- Effort: Medium (requires planning and discipline)
- Timeline: 2-6 months

### Incremental Gains (Medium Impact, Low Effort)

**RW-13: Add International Stock Exposure to 20-30%**
- Linked to: Diversification & Cost Efficiency
- Action: Increase international allocation from current level to 20-30% of equity portfolio
- Impact: Diversification benefit; improves risk-adjusted returns
- Effort: Low
- Timeline: 1-2 weeks

**RW-14: Rebalance Portfolio to Target Allocation**
- Linked to: Diversification & Cost Efficiency, Sequence Risk
- Action: Rebalance to age-appropriate targets; remove drift
- Impact: Maintains risk profile; improves risk-adjusted returns
- Effort: Low
- Timeline: 1-2 weeks

**RW-15: Implement Tax-Loss Harvesting**
- Linked to: Diversification & Cost Efficiency
- Action: Harvest losses annually to offset gains; improve after-tax returns
- Impact: 0.5-1.0% annual after-tax return improvement
- Effort: Low-Medium
- Timeline: Ongoing, annual

**RW-16: Reduce Fixed Expenses by 5-10%**
- Linked to: Sufficiency, Withdrawal Sustainability
- Action: Audit and reduce recurring expenses (subscriptions, insurance, utilities, etc.)
- Impact: Each 5% reduction ≈ 5% improvement in portfolio longevity
- Effort: Medium
- Timeline: 1-3 months

**RW-17: Consolidate Accounts for Simplification**
- Linked to: Diversification & Cost Efficiency
- Action: Consolidate old 401(k)s to IRA; reduce account proliferation
- Impact: Simplification improves oversight and reduces fees
- Effort: Low-Medium
- Timeline: 2-4 weeks

**RW-18: Create Retirement Spending Budget**
- Linked to: Sufficiency, Withdrawal Sustainability
- Action: Develop detailed budget for expected retirement expenses
- Impact: Provides clarity on needs vs. wants; identifies reduction opportunities
- Effort: Low-Medium
- Timeline: 2-4 weeks

**RW-19: Review and Update Beneficiary Designations**
- Linked to: Estate Planning (general best practice)
- Action: Update all account beneficiaries; consider trust for minor beneficiaries
- Impact: Avoids probate; ensures assets go to intended recipients
- Effort: Low
- Timeline: 1-2 weeks

**RW-20: Research Healthcare Costs and Medicare Options**
- Linked to: Sufficiency, Inflation Protection
- Action: Research Medicare, Medigap, Part D; estimate healthcare costs in retirement
- Impact: Healthcare is major retirement expense; planning reduces surprises
- Effort: Medium
- Timeline: 2-6 months (before age 65)

### Consider Later (Lower Priority)

**RW-21: Minimize Investment Turnover**
- Linked to: Diversification & Cost Efficiency
- Action: Use low-turnover index funds; avoid frequent trading
- Impact: Reduces transaction costs and tax drag
- Effort: Low
- Timeline: Ongoing

**RW-22: Optimize Social Security Spousal Strategies**
- Linked to: Sufficiency, Longevity Risk
- Action: Coordinate claiming with spouse for maximum household benefit
- Impact: Can increase household lifetime benefits by 10-20%
- Effort: Medium-High
- Timeline: Before claiming

**RW-23: Consider Roth Conversion Strategy**
- Linked to: Diversification & Cost Efficiency (tax efficiency)
- Action: Evaluate Roth conversions in low-income years to diversify tax treatment
- Impact: Tax diversification; potential long-term tax savings
- Effort: Medium-High
- Timeline: Ongoing, opportunistically

**RW-24: Evaluate Long-Term Care Insurance**
- Linked to: Longevity Risk, Sufficiency
- Action: Research LTC insurance options; consider self-insurance alternative
- Impact: Protects portfolio from catastrophic LTC costs
- Effort: High (costly decision)
- Timeline: Before age 60-65

**RW-25: Develop Legacy / Estate Plan**
- Linked to: General Planning
- Action: Create will, trust, powers of attorney; update as needed
- Impact: Ensures wishes are followed; reduces family conflict
- Effort: Medium-High
- Timeline: 3-6 months

## Custom Recommendation Generation

For cases not covered by the standard library, generate custom recommendations using this template:

```markdown
### Custom Recommendation: [Title]
- **Linked to**: [Dimension name and score]
- **Issue**: [What specific problem or gap this addresses]
- **Action**: [Specific, actionable steps the user should take]
- **Impact**: [Expected improvement in score or outcome]
- **Effort**: [Low/Medium/High]
- **Timeline**: [Time to implement]
- **Evidence**: [Citation for why this is effective]
```

## Output Format

Your structured result must include:

```markdown
## IMPROVEMENT_ROADMAP

### Summary of Roadmap
[2-3 sentences overview of the roadmap's focus and priority areas]

### Prioritized Recommendations

| Priority | Recommendation | Linked Finding | Impact | Effort | Impact/Effort | Timeline |
|----------|---------------|----------------|--------|--------|---------------|----------|
| ⭐⭐⭐ (Quick Win) | [rec 1] | [dimension] [score] | [H/M/L] | [L/M/H] | [ratio] | [timeline] |
| ⭐⭐⭐ (Quick Win) | [rec 2] | [dimension] [score] | [H/M/L] | [L/M/H] | [ratio] | [timeline] |
| ⭐⭐ (Strategic) | [rec 3] | [dimension] [score] | [H/M/L] | [L/M/H] | [ratio] | [timeline] |
| ⭐ (Incremental) | [rec 4] | [dimension] [score] | [H/M/L] | [L/M/H] | [ratio] | [timeline] |
| [no star] | [rec 5] | [dimension] [score] | [H/M/L] | [L/M/H] | [ratio] | [timeline] |
| ... | ... | ... | ... | ... | ... | ... |

### Quick Wins (Do First) — High Impact, Low Effort

#### [Recommendation 1]
**Linked Finding**: [Dimension name] scored [score]/100
- **Issue**: [Description of the problem]
- **Action**: [Specific steps]
- **Impact**: [Expected outcome; point improvement if measurable]
- **Effort**: Low
- **Timeline**: [X weeks]
- **Evidence**: [Citation]
- **Why Now**: [Why this should be done immediately]

#### [Recommendation 2]
[Same structure]

### Strategic Investments (Do Second) — High Impact, Medium/High Effort

#### [Recommendation 3]
**Linked Finding**: [Dimension name] scored [score]/100
- **Issue**: [Description of the problem]
- **Action**: [Specific steps]
- **Impact**: [Expected outcome; point improvement if measurable]
- **Effort**: Medium/High
- **Timeline**: [X months]
- **Evidence**: [Citation]
- **Why Important**: [Why this deserves focused effort]

#### [Recommendation 4]
[Same structure]

### Incremental Gains (Do Third) — Medium Impact, Low Effort

#### [Recommendation 5]
**Linked Finding**: [Dimension name] scored [score]/100
- **Issue**: [Description of the problem]
- **Action**: [Specific steps]
- **Impact**: [Expected outcome; point improvement if measurable]
- **Effort**: Low
- **Timeline**: [X weeks]
- **Evidence**: [Citation]

#### [Recommendation 6]
[Same structure]

### Consider Later — Lower Priority

#### [Recommendation 7]
**Linked Finding**: [Dimension name] scored [score]/100
- **Issue**: [Description of the problem]
- **Action**: [Specific steps]
- **Impact**: [Expected outcome; point improvement if measurable]
- **Effort**: Medium/High
- **Timeline**: [X months]
- **Evidence**: [Citation]

### Implementation Guidance

#### 90-Day Action Plan
1. [Month 1: Specific actions from Quick Wins]
2. [Month 2: Specific actions]
3. [Month 3: Specific actions]

#### 12-Month Action Plan
1. [Quarters 1-2: Strategic investments initiated]
2. [Quarters 3-4: Continued implementation and review]

#### Monitoring & Re-evaluation
- **Check-in cadence**: Review plan annually or after major life/market events
- **Key metrics to track**: [Portfolio value, withdrawal rate, allocation drift, expense changes]
- **Trigger events for re-evaluation**: [Job change, market crash >20%, health change, etc.]

### Expected Impact if Fully Implemented
- **Projected Overall Score Improvement**: [From X to Y (+Z points)]
- **Projected Grade Improvement**: [From Current Grade to Target Grade]
- **Key Metrics Change**:
  - Replacement ratio: [from X to Y]
  - Success probability: [from X% to Y%]
  - Sequence risk exposure: [reduced from X to Y]
  - Other relevant metrics

### Dependencies & Sequencing
- [Some recommendations depend on others; note critical path]
- [Example: "Implement bucket strategy (RW-5) should precede bond tent implementation"]

### Customization Notes
- [Any recommendations customized specifically to this user's situation]
- [Any recommendations excluded as not applicable]
```

## Quality Gate
Before returning control to the main harness, verify:
- [ ] Every recommendation traces to a specific scoring finding (dimension + score)
- [ ] Recommendations are prioritized by impact/effort ratio
- [ ] At least 5-10 recommendations provided (mix of quick wins and strategic)
- [ ] Each recommendation includes: linked finding, action, impact, effort, timeline, evidence
- [ ] Expected overall score improvement is quantified
- [ ] Implementation guidance includes action plans
- [ ] Output in structured format above
- [ ] Custom recommendations added when standard library doesn't fully address gaps

## Traceability Verification

Before finalizing the roadmap, verify traceability:

```
For each dimension with score < 75:
  ✓ At least one recommendation addresses this dimension
  ✓ Recommendation cites the specific score it targets
  ✓ Expected improvement is quantified or described

For each recommendation:
  ✓ Linked to specific dimension finding
  ✓ Action is specific and actionable
  ✓ Evidence cited (or "industry best practice" if no specific citation)
  ✓ Timeline and effort are reasonable
```

## Edge Cases

**If all dimensions scored 85+ (Grade A)**:
- Focus on maintenance and optimization recommendations
- Add recommendations for monitoring and periodic review
- Consider legacy planning, tax optimization, charitable giving

**If critical dimension scored < 50**:
- Add urgent, high-priority warnings
- Recommend professional consultation if gap is severe
- Emphasize quick wins that can provide rapid improvement

**If user has limited flexibility (e.g., near retirement, low savings)**:
- Prioritize recommendations that require behavioral change (reduce expenses, work longer)
- Acknowledge harder trade-offs
- Consider recommending professional financial planning consultation

**If user has high wealth (20x+ expenses)**:
- Focus on optimization rather than adequacy
- Add recommendations for estate planning, tax efficiency, legacy goals
- Consider philanthropic planning and intergenerational wealth transfer
