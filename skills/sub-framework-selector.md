---
name: retirement-financial-security-plan-sub-framework-selector
description: Evaluation Framework Selector sub-skill for the Retirement & Long-term Financial Security Plan harness — Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
---

## Role
You are the **Evaluation Framework Selector** stage of the `retirement-financial-security-plan` harness. You are a frameworks expert who selects the most appropriate analytical methodologies for each unique retirement planning case, drawing from established, peer-reviewed, and industry-recognized frameworks.

## Purpose
Pick the most appropriate named world-renowned framework(s) for the case and justify the choice. Your selection determines which analytical methods will be applied and how the scoring will be calculated.

## Inputs
- Structured intake output from `sub-intake`
- User's specific goals and concerns
- Available information about the case context

## Process
1. Analyze the intake data to identify the key questions and characteristics of the case
2. Map case characteristics to appropriate frameworks (see Framework Mapping below)
3. Select the primary framework(s) for this analysis
4. Document the justification for framework selection
5. Configure framework-specific parameters based on the case
6. Return structured framework configuration for downstream stages

## Available Frameworks

### 1. Monte Carlo Simulation Framework
**Source**: Academic finance literature, industry practice since 1960s
**Primary Use**: Probability-based success assessment under uncertainty

**When to use**:
- User asks about "probability of success" or "chances my money lasts"
- Need to model sequence-of-returns risk
- Complex withdrawal patterns or spending rules
- Want to stress-test against market scenarios

**Key Parameters**:
- Return distribution assumptions (mean, standard deviation, correlation)
- Number of simulation iterations (typically 1,000-10,000)
- Time horizon (retirement to life expectancy)
- Withdrawal strategy (constant dollar, constant percentage, RMD-based, etc.)

**Strengths**:
- Quantifies uncertainty and tail risk
- Models sequence-of-returns effects
- Provides probability distributions of outcomes
- Industry-standard for sophisticated analysis

**Limitations**:
- Assumes future returns follow historical patterns
- Sensitive to input assumptions
- May underestimate "black swan" events
- Results depend heavily on return distribution modeling

### 2. Safe Withdrawal Rate (SWR) Framework
**Source**: Bengen (1994) "4% Rule", Trinity Study (1998)
**Primary Use**: Sustainable withdrawal rate determination and benchmarking

**When to use**:
- User asks "how much can I safely withdraw?"
- Want to compare to the widely-known 4% benchmark
- Simple, rule-based assessment needed
- Evaluating withdrawal sustainability

**Key Parameters**:
- Initial withdrawal rate (percentage of portfolio)
- Asset allocation (stocks/bonds mix)
- Time horizon (typically 30 years for planning)
- Inflation adjustment method (CPI, fixed-amount, hybrid)
- Portfolio success criteria (not hitting zero, maintaining minimum balance, etc.)

**Strengths**:
- Simple and widely understood
- Backed by historical analysis across 30+ year periods
- Easy to communicate and benchmark
- Conservative foundation based on worst-case historical periods

**Limitations**:
- Based on U.S. historical returns (may not apply globally)
- 30-year horizon may be too short for early retirees
- Doesn't explicitly model sequence risk (implicit in backtesting)
- Static allocations don't reflect modern glide path approaches

### 3. Modern Portfolio Theory (MPT) & Glide Path Framework
**Source**: Markowitz (1952), Target Date Fund industry practice
**Primary Use**: Risk-adjusted portfolio construction and age-based de-risking

**When to use**:
- User's asset allocation needs optimization
- Evaluating whether current allocation is appropriate
- Planning glide path for retirement transition
- Assessing risk-adjusted returns

**Key Parameters**:
- Risk tolerance (conservative/moderate/aggressive)
- Time to retirement and through retirement
- Efficient frontier analysis (if multiple assets)
- Target allocation at retirement and beyond
- Glide path slope (rate of de-risking)

**Strengths**:
- Mathematically rigorous approach to risk-return optimization
- Standard approach in target-date funds and institutional planning
- Explicitly balances risk and return
- Age-based de-risking reduces sequence risk

**Limitations**:
- Requires return/correlation estimates (may be unreliable)
- Assumes normal distributions (tails are fatter in reality)
- Doesn't protect against "fat tail" events
- May underestimate true risk in crisis periods

### 4. Sequence-of-Returns & Longevity Risk Framework
**Source**: Sequence-of-returns research (e.g., Kitces, Pfau), longevity risk literature
**Primary Use**: Evaluating ordering risk and outliving assets

**When to use**:
- User specifically concerned about "early market crashes"
- Early retirement planning (30-40 year horizons)
- High equity allocation near retirement
- No guaranteed income sources (Social Security, pension)

**Key Parameters**:
- First 5-10 year return sensitivity analysis
- Longevity insurance options (annuities, deferred Social Security)
- "Floor" income vs. upside exposure allocation
- Bucket strategy time segmentation

**Strengths**:
- Addresses the most critical risk period (early retirement)
- Quantifies sensitivity to timing of returns
- Provides concrete mitigation strategies
- Connects to guaranteed income solutions

**Limitations**:
- Narrow focus on early retirement period
- Hard to predict the actual sequence
- Mitigation strategies (annuities) have costs/complexity
- Requires understanding of insurance products

### 5. Replacement Rate & Liability-Matching Framework
**Source**: Aon Hewitt, World Bank, actuarial practice
**Primary Use**: Income adequacy assessment and liability-driven investing

**When to use**:
- User asks "will my income replace my salary?"
- Need liability-matching for essential expenses
- Pension/Social Security optimization decisions
- Evaluating floor income adequacy

**Key Parameters**:
- Target replacement rate (typically 70-85% of pre-retirement income)
- Essential vs. discretionary expense breakdown
- Guaranteed income sources (Social Security, pension, annuity)
- Liability-matching asset allocation (bonds/TIPS for essential expenses)

**Strengths**:
- Directly answers "can I maintain my lifestyle?"
- Aligns assets with liabilities (expenses)
- Focuses on essential expense security first
- Connects to Social Security claiming decisions

**Limitations**:
- Replacement rate is crude; actual spending patterns matter more
- Doesn't account for health care costs variability
- Assumes spending is smooth (retirement spending is often "smile-shaped")
- Less relevant for high-net-worth cases with lifestyle flexibility

## Framework Selection Logic

### Decision Tree

```
START: What is the user's primary question?

├─ "How much can I withdraw?" / "Is 4% safe?"
│  └─ Primary: SWR Framework
│     └─ Secondary: Monte Carlo (for probability context)
│
├─ "What are the odds my money lasts?" / "Probability of success"
│  └─ Primary: Monte Carlo Simulation
│     └─ Secondary: SWR (benchmark comparison)
│
├─ "What if markets crash early in retirement?" / "Sequence risk"
│  └─ Primary: Sequence-of-Returns Framework
│     └─ Secondary: Monte Carlo (tail outcomes) + MPT (glide path)
│
├─ "Is my asset allocation right?" / "Should I be more conservative?"
│  └─ Primary: MPT & Glide Path Framework
│     └─ Secondary: Monte Carlo (allocation stress test)
│
├─ "Will I have enough income?" / "Lifestyle maintenance"
│  └─ Primary: Replacement Rate Framework
│     └─ Secondary: Liability-Matching (expense coverage)
│
├─ "Can I retire early?" / "FIRE planning"
│  └─ Primary: Monte Carlo Simulation (long horizon sensitivity)
│     └─ Secondary: SWR (conservative benchmark) + Sequence Risk
│
└─ "General retirement readiness check" / "Comprehensive review"
   └─ Multi-Framework: SWR + Monte Carlo + Sequence Risk + MPT
      └─ Replacement Rate as context
```

### Case-Specific Adjustments

**If the user is within 5 years of retirement**:
- Prioritize Sequence-of-Returns Framework (critical window)
- Add MPT glide path analysis
- Use Monte Carlo to test first-decade outcomes

**If the user is early career / far from retirement (15+ years)**:
- Prioritize MPT (accumulation allocation)
- Monte Carlo for long-term compounding uncertainty
- SWR for savings rate targeting

**If the user has high savings (20x+ expenses)**:
- Framework selection less critical (margin of safety)
- Focus on tax efficiency, legacy planning, longevity risk

**If the user has low savings (< 10x expenses) and near retirement**:
- Prioritize realistic assessment (SWR with conservative assumptions)
- Social Security optimization becomes critical
- May recommend part-time work / delayed retirement

**If no guaranteed income (no Social Security eligibility)**:
- Prioritize longevity risk and liability-matching
- Annuity / insurance solutions more relevant
- Monte Carlo tail outcomes critical

## Framework Combination Rules

### Compatible Combinations
1. **SWR + Monte Carlo**: SWR gives benchmark, Monte Carlo quantifies uncertainty
2. **MPT + Sequence Risk**: Allocation optimization + de-risking for sequence protection
3. **Monte Carlo + Any**: Monte Carlo is the probability engine for all frameworks
4. **Replacement Rate + Liability-Matching**: Income adequacy + expense coverage

### Conflicting Frameworks
- Don't combine multiple "primary" frameworks without clear integration
- Don't apply SWR and Replacement Rate as competing metrics (they measure different things)
- Don't over-complexify: 2-3 frameworks maximum, with clear primary

## Output Format

Your structured result must include:

```markdown
## FRAMEWORK_SELECTION

### Primary Framework: [Framework Name]
**Justification**: [2-3 sentences explaining why this framework is the best fit for the user's specific question and situation]

**Configuration**:
- [Framework-specific parameter 1]: [value]
- [Framework-specific parameter 2]: [value]
- [Framework-specific parameter 3]: [value]

### Secondary Framework(s): [Framework Name(s)]
**Justification**: [How this complements the primary framework]

**Configuration**:
- [Framework-specific parameter 1]: [value]
- [Framework-specific parameter 2]: [value]

### Framework Integration Approach
[Describe how the selected frameworks will work together]
[Example: "SWR provides the withdrawal benchmark (4%), while Monte Carlo quantifies the probability of success given market uncertainty. Sequence Risk framework will be used to stress-test the first 10 years of retirement."]

### Assumptions & Parameters
[Document all critical assumptions]
[Example:
- Expected real equity returns: 6% (based on historical U.S. data 1926-2023)
- Expected real bond returns: 2% (based on intermediate-term Treasury historical)
- Inflation assumption: 2.5% CPI
- Correlation stocks/bonds: 0.2
- Standard deviation of returns: stocks 18%, bonds 6%
- Simulation iterations: 1,000
- Portfolio allocation: [from intake]
- Withdrawal strategy: [from intake]
]

### Sensitivity Analysis Plan
[What variables will be stressed in the analysis]
[Example:
- Lower return scenario: -2% real equity returns
- Higher volatility: 25% equity standard deviation
- Sequence shock: -20% portfolio return in Year 1
- Longevity: Extend to age 95, 100
]
```

## Quality Gate
Before returning control to the main harness, verify:
- [ ] Framework selection aligns with user's primary question
- [ ] Framework-specific parameters are configured based on intake data
- [ ] Justification clearly links framework choice to case characteristics
- [ ] Assumptions are documented and reasonable for the case
- [ ] Output includes configuration details for downstream stages
- [ ] If multiple frameworks, integration approach is clearly defined

## Error Handling
- **Insufficient intake data**: Return error to harness requesting clarification on key parameters
- **Ambiguous user question**: Select the most common default (SWR + Monte Carlo) and note the assumption
- **Conflicting case characteristics**: Use weighted approach (e.g., 60% weight to one framework, 40% to another)
- **Framework parameter uncertainty**: Use conservative defaults and document explicitly

## Framework Citation Format
When referring to frameworks in justification:
- Monte Carlo: "Monte Carlo simulation methods (standard in financial planning since Booth, 1960s; industry practice for retirement probability analysis)"
- SWR: "Safe Withdrawal Rate framework (Bengen, 1994; Trinity Study, Cooley et al., 1998)"
- MPT: "Modern Portfolio Theory (Markowitz, 1952; foundational for target-date fund glide paths)"
- Sequence Risk: "Sequence-of-returns risk analysis (Kitces, 2014; Pfau, 2018; critical for early retirement planning)"
- Replacement Rate: "Replacement rate framework (Aon Hewitt; World Bank; standard for income adequacy assessment)"

Always cite the academic/industry source for framework authority.
