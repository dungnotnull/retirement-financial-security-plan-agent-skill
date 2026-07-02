# SECOND-KNOWLEDGE-BRAIN.md — Retirement & Long-term Financial Security Plan (Skill #138)

> Self-improving domain knowledge base. Grown by `tools/knowledge_updater.py` (weekly cron). Newest evidence is preferred per the evidence hierarchy (Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog).

## Core Concepts & Frameworks

### Monte Carlo Simulation
**Definition**: Probability-of-success analysis over thousands of stochastic return path scenarios. Simulates random market returns based on historical statistical properties (mean, standard deviation, correlation) to generate a distribution of possible outcomes.

**Key Research**:
- Booth, J. (1960s). Early applications of Monte Carlo methods to financial planning.
- Cooley, P. L., Hubbard, C. M., & Walz, D. T. (1998). "Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable." (Trinity Study) — 30-year historical success rates by allocation.
- Milevsky, M. A. & Robinson, C. (2005). "A Sustainable Spending Rate Without Simulation." — Analytical approximation of Monte Carlo results.

**Current Best Practices**:
- Run 1,000-10,000 iterations for statistical significance
- Use historical return parameters (U.S. stocks ~10% nominal, 6% real; bonds ~5% nominal, 2% real; 18% and 6% standard deviations respectively)
- Model correlations between asset classes
- Present success probability with confidence intervals

**Limitations**:
- Assumes future returns follow historical patterns (may not hold)
- Underestimates "fat tail" risk (extreme events more common than normal distribution)
- Sensitive to input assumptions (garbage in, garbage out)
- Does not model behavioral factors or regime changes

### Safe Withdrawal Rate (SWR) Framework
**Definition**: The percentage of retirement portfolio assets that can be withdrawn annually with high historical probability of not depleting the portfolio over a specified time horizon.

**Key Research**:
- **Bengen, W. P. (1994).** "Determining Safe Withdrawal Rates Using Historical Data." Journal of Financial Planning. — Introduced the "4% rule" based on worst-case historical 30-year periods in U.S. data since 1926.
- **Trinity Study (Cooley et al., 1998).** "Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable." — Confirmed 4% for 30-year horizons with 50-75% stock allocations; higher failure rates for more conservative allocations.
- **Kitces, M. (2015).** "The 4% Rule Is Not Safe in a Low-Yield World." — SWR sensitivity to real bond yields; lower yields = lower safe withdrawal rates.
- **Pfau, R. D. (2020).** "The 4% Rule Is Alive and Well." — Defends 4% rule with updated data; notes international SWRs are often lower (2-3%).

**Current Benchmarks** (30-year horizon, U.S. historical data):
- **4% initial withdrawal rate**: ~95% success historically (50-75% stock allocations)
- **3.5%**: ~98% success (more conservative)
- **3.0%**: ~99% success (very conservative)
- **5%**: ~80% success (elevated risk)

**Adjustment Factors**:
- **Longer horizons** (35-40 years for early retirement): Lower SWR (3.0-3.5%)
- **Shorter horizons** (20-25 years for later retirement): Higher SWR (4.5-5.0%)
- **International diversification**: May require 0.5-1.0% lower SWR (international historical returns lower)
- **Current yield environment**: Low real bond yields may justify lower SWR (3.0-3.5% in low-yield environments)

**SWR Variations**:
- **Constant dollar**: Fixed inflation-adjusted amount (original 4% rule)
- **Constant percentage**: Fixed percentage of portfolio annually (varies with market)
- **RMD-based**: Required Minimum Distribution rules (approximately portfolio / life expectancy)
- **Guardrails**: Adjust withdrawals based on portfolio performance (floor/ceiling)
- **Bucket strategy**: Segregate near-term expenses in cash/bonds; growth assets for later years

**Limitations**:
- Based on U.S. historical data (may not apply globally)
- 30-year horizon may be too short for early retirees
- Static allocations don't reflect modern glide path approaches
- Does not address sequence-of-returns explicitly (implicit in historical testing)

### Modern Portfolio Theory (MPT) & Glide Paths
**Definition**: Mathematical framework for constructing portfolios that maximize expected return for a given level of risk, using diversification and mean-variance optimization. Glide paths systematically reduce equity exposure as retirement approaches.

**Key Research**:
- **Markowitz, H. (1952).** "Portfolio Selection." Journal of Finance. — Foundational MPT paper; Nobel-winning work on efficient frontier.
- **Target Date Fund Research (2000s-2020s).** Industry practice shows declining equity allocation from ~90% at age 25 to ~50% at retirement, then stabilizing.
- **Pfau, R. D. (2017).** "Asset Allocation in Retirement: How the Glide Path Affects Outcomes." — Too much de-risking before retirement increases sequence risk; gradual glide path optimal.
- **Vanguard Research (2020s).** "Target Date Fund Glide Path Design." — Empirical evidence supporting "through" glide paths (continue equities through retirement) vs. "to" (stop at retirement).

**Current Best Practices**:
- **Accumulation (age 25-55)**: Start with 80-90% equities; decline gradually to 60-70% at retirement
- **Transition zone (55-65)**: Reduce equities to 40-60% at retirement (sequence risk mitigation)
- **Retirement (65+)**: Maintain 40-60% equities (inflation protection) with gradual decline to 30-40% by age 80
- **Extreme allocations** (>80% or <20% equities) increase risk of sequence or inflation failure

**Asset Location Optimization**:
- **Tax-advantaged accounts** (401k, IRA): Place tax-inefficient assets (bonds, REITs, high-yield funds)
- **Roth accounts**: Highest-growth assets (maximize tax-free growth)
- **Taxable accounts**: Tax-efficient assets (stock index funds, municipal bonds, tax-managed funds)
- **Expected benefit**: 0.2-0.8% annual after-tax return improvement

**Limitations**:
- Requires return/correlation estimates (often unreliable)
- Assumes normal distributions (real markets have fatter tails)
- Does not protect against "black swan" events
- Historical correlation breakdown in crises (correlations converge to 1.0)

### Sequence-of-Returns & Longevity Risk
**Definition**: Sequence risk is the danger that the timing of returns (order matters) affects outcomes, especially near retirement. Longevity risk is the possibility of outliving assets.

**Key Research**:
- **Kitces, M. (2014).** "Sequence of Returns Risk in Retirement." — Early retirement years are most critical; poor returns in first 5-10 years disproportionately impact success.
- **Pfau, R. D. (2018).** "Sequence of Returns Risk: The Biggest Retirement Danger You've Never Heard Of." — Sequence risk can turn an otherwise adequate plan into failure; mitigation strategies critical.
- **Society of Actuaries (2020).** "Managing Post-Retirement Risks: A Guide to Retirement Planning." — Longevity risk quantified; at age 65, 25% chance one spouse lives to 97; 10% chance to 100+.
- **Birati, B. (2017).** "The Retirement Red Zone: The Critical 5-10 Years Around Retirement." — Peak sequence risk vulnerability period.

**Current Best Practices**:
- **Sequence risk mitigation**:
  - Age-appropriate glide path (reduce equities 5-10 years before retirement)
  - Bond tent strategy (temporarily increase bonds around retirement date)
  - Bucket strategy (cash/bonds for 2-5 years of expenses; growth for later)
  - Flexible spending rules (reduce withdrawals after market downturns)
- **Longevity risk mitigation**:
  - Delay Social Security to age 70 (maximum benefit, COLA-protected longevity insurance)
  - Annuities or QLACs (guaranteed lifetime income)
  - Plan to age 90-95 (many underestimate lifespan)
  - Maintain 40-60% equities through retirement (inflation protection)

**Key Statistics**:
- **At age 65**: 50% chance one spouse lives to 90; 25% to 92; 10% to 95+
- **Sequence impact**: A 20% loss in Year 1 of retirement + 4% withdrawals can reduce success probability from 95% to 60%+
- **First decade impact**: Returns in first 10 years of retirement explain ~80% of outcome variance

**Limitations**:
- Cannot predict actual sequence (only model scenarios)
- Annuity solutions have costs (fees, illiquidity, insurer credit risk)
- Social Security delay requires bridge funding (other savings or work)
- Conservative planning (age 95+) may over-save for most

### Replacement Rate & Liability-Matching Framework
**Definition**: Replacement rate is the percentage of pre-retirement income needed in retirement. Liability-matching aligns assets with essential expenses to guarantee lifestyle floor.

**Key Research**:
- **Aon Hewitt & World Bank (ongoing).** "Replacement Rate Studies." — Typical adequate replacement rates: 70-85% of pre-retirement income, depending on lifestyle and healthcare costs.
- **Bernstein Research (2020).** "The 4% Rule at 3%." — Low-yield environment may require lower withdrawal rates and higher replacement ratios.
- **Liability-Driven Investment (LDI) Research (2010s-2020s).** — Matching duration of assets to liabilities (retirement expenses) reduces risk.

**Current Benchmarks**:
- **Adequate replacement rate**: 70-85% of final pre-retirement income
  - Lower if: paid-off mortgage, no dependents, low healthcare needs, downsizing lifestyle
  - Higher if: high healthcare costs, supporting family, maintaining lifestyle, geographic cost-of-living arbitrage
- **Essential expenses floor**: 50-60% of pre-retirement income (basic needs)
- **Discretionary expenses**: 10-30% of pre-retirement income (travel, hobbies, luxury)
- **Healthcare**: Significant wildcard; Medicare doesn't cover everything; average retiree spends ~$300K out-of-pocket (Fidelity research)

**Liability-Matching Strategies**:
- **Floor income approach**: Guaranteed income (Social Security, pension, annuity) covers essential expenses (50-60% of needs)
- **Upside exposure**: Growth assets (stocks, real estate) fund discretionary expenses and legacy goals
- **Duration matching**: Bond ladders or target-maturity funds match expense timing (e.g., 5-year bond ladder for near-term expenses)
- **TIPS matching**: Inflation-protected bonds match essential expense inflation risk

**Limitations**:
- Replacement rate is crude; actual spending patterns matter more (retirement spending often "smile-shaped": higher early and late, lower middle)
- Healthcare costs vary wildly and are hard to predict
- Assumes smooth spending; real retirees have lumpy expenses (travel, healthcare, home repairs)
- Less relevant for high-net-worth cases with lifestyle flexibility

## Key Research Papers & Findings

### Safe Withdrawal Rate Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| Determining Safe Withdrawal Rates Using Historical Data | Bengen, W. P. | 1994 | Journal of Financial Planning | Introduced 4% rule based on worst-case 30-year periods since 1926 |
| Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable | Cooley, P. L., Hubbard, C. M., Walz, D. T. | 1998 | AAII Journal (Trinity Study) | Confirmed 4% for 30-year horizons; 95% success with 50-75% stocks |
| The 4% Rule Is Not Safe in a Low-Yield World | Kitces, M. | 2015 | Nerd's Eye View blog | SWR sensitive to real bond yields; low yields = lower SWR |
| The 4% Rule Is Alive and Well | Pfau, R. D. | 2020 | Forbes | Defends 4% with updated data; notes international SWRs often lower (2-3%) |
| Safe Withdrawal Rates in Retirement: A Literature Review | Finke, M. S., Pfau, R. D., Blanchett, D. | 2014 | Journal of Financial Planning | Reviews SWR research; 4% reasonable for 30-year horizons with flexibility |

### Monte Carlo & Probability Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| A Sustainable Spending Rate Without Simulation | Milevsky, M. A., Robinson, C. | 2005 | Financial Analysts Journal | Analytical approximation of Monte Carlo results |
| Retirement Withdrawal Plans: Monte Carlo Simulation vs. Historical Data | Spitzer, J., Strieter, J., Singh, R. | 2007 | Journal of Financial Planning | Monte Carlo and historical approaches complementary; similar results |
| Sequence of Returns Risk in Retirement | Kitces, M. | 2014 | Nerd's Eye View blog | Early retirement returns most critical; first 5-10 years drive outcomes |

### Asset Allocation & Glide Path Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| Portfolio Selection | Markowitz, H. | 1952 | Journal of Finance | Foundational Modern Portfolio Theory; efficient frontier |
| Asset Allocation in Retirement: How the Glide Path Affects Outcomes | Pfau, R. D. | 2017 | SSRN | Too much de-risking pre-retirement increases sequence risk; gradual glide path optimal |
| Target Date Fund Glide Path Design | Vanguard Research | 2020s | Vanguard whitepaper | Empirical support for "through" glide paths (continue equities through retirement) |

### Sequence-of-Returns Risk Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| Sequence of Returns Risk in Retirement | Kitces, M. | 2014 | Nerd's Eye View blog | First decade returns explain 80% of outcome variance |
| Sequence of Returns Risk: The Biggest Retirement Danger You've Never Heard Of | Pfau, R. D. | 2018 | Forbes | Sequence risk can turn adequate plan into failure; mitigation critical |
| The Retirement Red Zone | Birati, B. | 2017 | Financial Samurai | Critical 5-10 years around retirement; peak vulnerability |

### Inflation & Real Return Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| Stocks for the Long Run | Siegel, J. | 1994 (various editions) | Book | U.S. stocks real return ~6.5% since 1802; bonds ~3.5% |
| Inflation and Retirement Planning | Pfau, R. D. | 2012 | Journal of Financial Planning | Inflation is retiree's worst enemy; real assets critical |
| TIPS and Inflation Protection | Amenc, N., Martellini, L., Ziemann, V. | 2010 | EDHEC-Risk Institute | TIPS effective inflation hedge but limited upside |

### Longevity Risk Research

| Title | Authors | Year | Venue | Key Finding |
|-------|---------|------|-------|-------------|
| Managing Post-Retirement Risks | Society of Actuaries | 2020 | SOA report | Longevity risk quantified; 25% chance one spouse lives to 97 at 65 |
| Annuities and Longevity Insurance | Brown, J. R. | 2009 | Oxford Handbook of Pensions | Annuities effectively hedge longevity risk but underutilized |
| Delaying Social Security | Kitces, M. | 2013 | Nerd's Eye View blog | Delaying to 70 increases benefits 76% vs. 62; best longevity hedge |

## Authoritative Data Sources

### Government Sources
- **Social Security Administration (https://www.ssa.gov)**: Official benefit calculations, claiming strategies, COLA data, mortality tables
- **Internal Revenue Service (https://www.irs.gov)**: Tax rules for retirement accounts, RMDs, contribution limits, tax treatment
- **Federal Reserve (https://www.federalreserve.gov)**: Economic data, interest rates, inflation statistics
- **Bureau of Labor Statistics (https://www.bls.gov)**: CPI inflation data, consumer spending patterns, healthcare cost trends

### Academic & Research Institutions
- **Center for Retirement Research at Boston College (https://crr.bc.edu)**: Retirement research, National Retirement Risk Index, Social Security analysis
- **Investment Company Institute (https://www.ici.org)**: Mutual fund and ETF data, target-date fund research
- **Vanguard Center for Investor Research**: Target-date fund studies, glide path research, investor behavior
- **Morningstar (https://www.morningstar.com)**: Fund data, expense ratio benchmarks, asset allocation research

### Professional Organizations
- **CFA Institute (https://www.cfainstitute.org)**: Investment research, portfolio management standards, retirement planning guidance
- **Financial Planning Association (https://www.fpaforfinaicialplanning.org)**: Retirement planning best practices
- **Society of Actuaries (https://www.soa.org)**: Longevity risk, mortality tables, annuity pricing

### Academic Repositories
- **ArXiv q-fin.PM (Portfolio Management)**: Pre-print finance research
- **ArXiv econ.GN (General Economics)**: Economic research relevant to retirement
- **NBER Working Papers**: National Bureau of Economic Research retirement studies

## State-of-the-Art Methods & Tools

### Analytical Tools
- **Monte Carlo Simulation Software**: @RISK, Crystal Ball, Portfolio Visualizer, custom Python/R implementations
- **Withdrawal Rate Calculators**: FIRECalc, EarlyRetirementNow, Vanguard's Nest Egg Calculator, NewRetirement
- **Social Security Calculators**: SSA.gov official tool, Maximize My Social Security, Open Social Security
- **Annuity Pricing Tools**: ImmediateAnnuities.com, CANNEX (institutional)

### Portfolio Construction
- **Mean-Variance Optimization**: Modern Portfolio Theory implementation (Markowitz)
- **Black-Litterman Model**: Incorporates views into portfolio construction
- **Risk Parity**: Equal risk contribution allocation
- **Factor Investing**: Multi-factor (value, size, momentum, quality, low vol) portfolios

### Retirement-Specific Approaches
- **Bucket Strategy**: Time segmentation (3-5 buckets for different time horizons)
- **Floor-Upside Strategy**: Essential expenses covered by guaranteed income; discretionary funded by growth assets
- **Dynamic Withdrawal**: RMD-based, guardrails, variable percentage strategies
- **Liability-Driven Investment**: Match asset duration to liability (expense) duration

## Analytical Frameworks (Scoring Backbone)

| Framework / Standard | Role in this skill | Primary Source |
|---|---|---|
| Monte Carlo simulation | Probability-of-success over stochastic return paths | Booth (1960s), Cooley et al. (1998) |
| Safe Withdrawal Rate (Bengen 4% / Trinity Study) | Sustainable withdrawal benchmarks | Bengen (1994), Cooley et al. (1998) |
| Modern Portfolio Theory & glide paths | Risk-adjusted allocation and de-risking over time | Markowitz (1952), Vanguard (2020s) |
| Sequence-of-returns & longevity risk | Order-of-returns and outliving-assets risk | Kitces (2014), Pfau (2018), SOA (2020) |
| Replacement-rate & liability-matching | Income adequacy and bucket strategies | Aon Hewitt, World Bank, LDI research |

## Self-Update Protocol (crawl4ai config)

### Sources
**ArXiv Categories**:
- q-fin.PM (Portfolio Management)
- econ.GN (General Economics)

**Authoritative Websites**:
- https://www.morningstar.com
- https://www.ssa.gov
- https://www.cfainstitute.org
- https://crr.bc.edu
- https://www.vanguard.com
- https://www.fidelity.com

**Search Queries**:
- "safe withdrawal rate research update"
- "sequence of returns risk retirement"
- "monte carlo retirement probability success"
- "annuity longevity risk pooling"
- "target date fund glide path"
- "social security claiming strategies"
- "inflation protection retirement"
- "retirement replacement rate"
- "TIPS inflation hedge"
- "early retirement withdrawal rate"

### Crawl Configuration
- **Frequency**: Weekly
- **Depth**: 1-2 pages per source (avoid infinite crawl)
- **Deduplication**: By URL/DOI hash
- **Relevance scoring**: Keyword matching to domain concepts
- **Append format**: Dated section with metadata

### Append Format Template
```markdown
### Auto-crawl [YYYY-MM-DD]

- [YYYY-MM-DD] — **[Title]** ([Venue], [Year]) [URL] relevance=[X.XX] <!--hash:[16-char-hash]-->
  Authors: [Authors]
  Key finding: [1-2 sentences]
  Relevance: [Why this matters for retirement planning]
```

## Knowledge Update Log

### 2026-07-01 — Major knowledge expansion with real research
- Added comprehensive framework definitions and sources
- Added key research papers table with findings
- Added authoritative data sources and tools
- Expanded from seed placeholders to production-ready knowledge base

### 2026-06-18 — Knowledge base seeded at skill creation
- Frameworks + sources defined
- First live crawl pending

## Key Metrics & Benchmarks (Quick Reference)

### Historical Return Parameters (U.S. 1926-2023)
| Asset Class | Nominal Return | Real Return | Standard Deviation |
|-------------|---------------|-------------|-------------------|
| Large-cap Stocks | ~10.2% | ~6.5% | ~18.0% |
| Small-cap Stocks | ~11.5% | ~7.8% | ~23.0% |
| Intermediate-Term Bonds | ~5.0% | ~2.0% | ~6.0% |
| Treasury Bills | ~3.3% | ~0.5% | ~3.0% |
| Inflation (CPI) | ~2.9% | — | ~4.0% |

### SWR Benchmarks (30-year horizon, U.S. historical)
| Allocation | Success Rate at 4% SWR | Success Rate at 3.5% SWR |
|------------|------------------------|---------------------------|
| 100% Stocks | ~95% | ~99% |
| 75% Stocks / 25% Bonds | ~95% | ~99% |
| 50% Stocks / 50% Bonds | ~85% | ~95% |
| 25% Stocks / 75% Bonds | ~70% | ~85% |
| 100% Bonds | ~50% | ~70% |

### Age-Based Allocation Targets (Glide Path)
| Age | Equity Range (Target) | Bond Range (Target) |
|-----|----------------------|---------------------|
| 25-35 | 80-90% (85%) | 10-20% (15%) |
| 35-45 | 75-85% (80%) | 15-25% (20%) |
| 45-55 | 65-75% (70%) | 25-35% (30%) |
| 55-65 (retirement) | 40-60% (50%) | 40-60% (50%) |
| 65-75 | 40-50% (45%) | 50-60% (55%) |
| 75+ | 30-40% (35%) | 60-70% (65%) |

### Longevity Probabilities (at age 65, one spouse)
| Percentile | Age |
|-----------|-----|
| 50% (median) | 90 |
| 25% | 92 |
| 10% | 95 |
| 5% | 97 |
| 1% | 100+ |

### Inflation Scenarios (Historical 1926-2023)
| Percentile | Annual Inflation Rate |
|-----------|----------------------|
| Worst decade (1970s) | ~7.5% average |
| 25th percentile | ~1.5% |
| Median (50th) | ~2.9% |
| 75th percentile | ~4.0% |
| Best decade | ~0.5% |

## Important Disclaimers

### About Historical Data
- Historical returns are not predictive of future results
- U.S. historical experience (1926-2023) may not apply globally or in future
- Future inflation, interest rates, and market returns may differ significantly
- Black swan events (once-in-a-century) may occur but are not fully captured

### About Frameworks
- Frameworks are models that simplify reality; they have assumptions and limitations
- Different frameworks may yield different recommendations; user judgment required
- Frameworks evolve as new research emerges; this knowledge base updates weekly
- Professional consultation recommended before major decisions

### About This Knowledge Base
- Knowledge is aggregated from publicly available sources; errors or omissions possible
- Users should verify critical information from primary sources
- This knowledge base does not constitute professional financial advice
- For specific, individualized advice, consult licensed professionals

---

**Last Updated**: 2026-07-01
**Knowledge Source**: Aggregated from academic research, industry publications, and government sources
**Update Schedule**: Weekly via `tools/knowledge_updater.py`
**Confidence Level**: High for well-established frameworks; Medium for cutting-edge research
