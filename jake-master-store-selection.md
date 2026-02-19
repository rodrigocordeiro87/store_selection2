# Master - Caper Store Selection Doc

**State of the Union - Q1 '26**

Last Updated: February 17, 2026

---

## Document Overview

| Field | Description |
|-------|-------------|
| **Purpose** | Store selection "State of the union" on Caper Store Selection - what the model is (and is not), how it is used today, and the key wins, limitations, and opportunities. |
| **Key XFN Stakeholders** | Ops: Jake Eddy, Maunang Kshatriya<br>DS: Jerry Jiang<br>MSP: Jake Shipman, Sarah Benoit |
| **Functional Leads** | Ops: Matt Langton, Rodrigo Cordeiro, Jodi Montoya, Latrice Coleman<br>Data Science: Radhika Anand<br>MSP: Adam Spisak, Jeff Roland |

---

## TL;DR

Caper Store Selection is a data-driven, retailer-specific ranking tool that identifies markets and stores most likely to achieve Caper success metrics (north star: 5% penetration, 3.5 U/C/D baseline). Rankings are based on modeled customer demographics, traffic patterns, and shopping behavior (excludes store operations). The model provides directional guidance and should be complemented with retailer input and qualitative context before solidifying final recommendations.

---

## State of the Union

Store Selection has evolved from largely qualitative, client-driven store picks (H2 '24) into a repeatable, cross-functional process powered by a Data Science model plus Ops-led interpretation. Today, the model is primarily used to rank stores within a retailer based on demographic and shopping-behavior signals that are informed via Placer mobility inputs, then paired with qualitative diligence (store standards, layout/placement feasibility, team engagement, store checkout configuration, geographic density) to finalize recommendations.

As of Q1 '26, we are on **Model V4**, which preserves the same outputs as V3 (predict weekly orders in weeks 1–8 + regular users after week 16) but shifts to a more interpretable, straightforward machine learning model that weighs the impact of each input feature approach and relies more heavily on Placer-derived behavioral inputs (dwell time, visit frequency, ticket size proxies, income mix, weekend mix). V4 is best used as a first-pass filter for store lists, especially for larger net-new retailers, then refined via contextual knowledge of the account, retailer provided insights, and known operational constraints and qualitative insights.

The DS model can help us select stores that we believe will have better caper success outcomes and prevent us from selecting stores with low potential of success for Caper.

---

## Wins & Opportunities

### Wins

- Scaled from limited to no quantitative framework in Q1 '24 to a repeatable, widely adopted data-backed approach
- Since the rollout of V1 in Q1 '25, Data science has evolved the model 4 times to increase accuracy and account for additional success factors
- Delivered store rankings for ~50 retailers / ~6k stores, improving consistency in early store selection conversations and decisions
- Stronger cross-functional alignment: DS builds/iterates the model; Ops runs/interprets and program manages; BD/MSP/CSM/Account Teams use outputs to guide retailer discussions
- Model advancements have resulted in better outputs. V4 specifically improves explainability and interpretability

### Opportunities

- **Automation + resiliency**: Running the model is still manual and time-intensive (~60 min per retailer) with a single dependency on Maunang Kshatriya
- **Re-run burden**: Each model release creates pressure to rerun outputs for many retailers
- **Operational + qualitative signal gap**: The model cannot reliably capture on-the-ground factors (cart placement, local retailer engagement, BA/FSR quality)
- **International expansion**: Current dependence on Placer limits model use to US based retailers; international mobility data coverage remains a gap

---

## Caper Store Selection Overview

### What It Is

- A data-driven framework to prioritize stores expected to drive high Caper utilization and % GMV penetration
- A retailer-specific relative ranking of stores (which stores are predicted to perform better relative to others within a retailer's fleet)
- A tool to build early retailer confidence and accelerate sales-cycle discussions
- If we have no info on operations or store specific data from the retailer, we can use the model output directly, then drill down further with supplemental information

### What It Is Not

- A singular source of truth that informs which stores exactly to launch Caper and what their precise performance on KPIs will be
- An all encompassing mechanism that accounts for every aspect contributing to successful Caper stores
- A method for determining cart quantities per store

### Current Operating Model

1. **BD/MSP/CSM requests store selection support** via ROEST intake
2. **Ops compiles inputs + runs model + interprets** initial output
   - Applies known constraints (geo density, banner specific considerations)
3. **Ops shares output** back with requestor
4. **Team debates outputs**, applies context, considers other factors
5. **Final recommendation shared with client**
   - Retailer ultimately chooses, but Caper provides structured recommendations
   - Typically a collaborative exercise where recommendations evolve
6. **(Optional)** Ops provides remote consultative qualitative analysis on subset of stores

### Why It Matters

- **Accelerates the sales cycle**: Builds retailer confidence early with data-backed recommendations
- **Drives operational success**: Improves likelihood of hitting north star goals
- **Support scalability**: Helps define what traits correlate with success and improves consistency

---

## What Defines a "High-Potential" Store

### Quantitative Signals (DS Model)

- **Higher Weekly foot traffic**: How many customers visit the store
- **Longer Avg dwell time**: How long shoppers spend in the store
- **Higher Avg visit frequency**: How often the same shoppers return weekly
- **Larger Avg basket size**: Average spend per trip (modest effect)
- **Favorable Income Mix**: Percent of shoppers with higher household income
- **Healthy Weekday visit %**: Share of traffic on weekdays vs weekends (negative correlation with weekend %)

### Qualitative Signals (Ops-Informed - Optional)

- **Store leadership & local team commitment**: Division and store-level buy-in
- **Operational excellence culture**: Strong in-store execution and consistency
- **Receptive shopper base**: Openness to new technology, digital loyalty programs
- **Payment and Checkout mix**: SNAP vs. non-SNAP composition, self-service checkout comfort
- **Digital engagement**: Active use of apps, loyalty programs, online ordering
- **Bagging behavior**: Behaviors align with Caper flow, large cart usage
- **Store layout & cart visibility**: Entrance layout supports prominent cart placement
- **Market density & local momentum**: Network effects and word-of-mouth benefits
- **SCO / Non-SCO**: Stores with self checkout versus without

> **Note**: Retailers are better equipped to use Caper provided qualitative criteria to select their stores, as retailers have deeper knowledge of their own stores. Retailers like Kroger and Sprouts have requested visibility into both quant and qual criteria.

---

## Known Limitations

### The model is directional, not a singular source of truth

- Outputs should not be interpreted as exact store performance or guaranteed % penetration/orders
- Best used for relative ranking and first-pass filtering, then refined with qualitative context

### Operational signals are missing or hard to quantify

- Qualitative on-the-ground factors (cart placement, staff engagement, promoter quality) carry heavy weight but aren't reliably available without retailer input

### Manual process + single-threaded dependency

- Running outputs remains manual; Maunang Kshatriya is the singular dependency
- Each new version increases pressure to re-run for many retailers

### Third Party Data Dependencies

- Heavy reliance on Placer for core inputs
- Known Placer limitations:
  - Recently opened stores data not typically available
  - Data may not be 100% accurate (proximity to other businesses can skew results)
  - Larger retailers = more reliable data
  - **International limitation**: Placer coverage is US-only

### Generalizability

- Retailer-agnostic approaches can miss retailer-specific nuances, especially for net-new retailers

---

## Open Questions

1. **Roles & ownership**: What are the clear roles and responsibilities for each team in Caper Store Selection?
2. **Model execution & automation**: What needs to be true to remove singular dependency on MK?
3. **Between-version guidance**: How do we ensure teams use the "latest and greatest" guidance between version releases?
4. **Feedback loop**: How do we systematically collect and incorporate cross-functional feedback?
5. **Socialization & alignment**: Which teams need to receive the Store Selection "state of the union"?
6. **Retailer provided data overlay**: Can we overlay retailer-provided in-store data on top of the model?
7. **Data Sharing**: Which data from the output should be shared vs. not shared?
8. **Application and interpretation**: Where in the lifecycle should the model be applied?
9. **Prospective retailer evaluation**: How can we determine whether a prospective retailer is worth pursuing?
10. **XFN templatization**: How can we templatize the approach for evaluating a prospective retailer?

---

## Key Milestones

| Timeline | DRI | Project | Opportunity | So What | Key Milestones |
|----------|-----|---------|-------------|---------|----------------|
| Q1 2026 | Jake Eddy | Socialize the Caper Store Selection "State of the Union" | Create better shared understanding across DS, Ops, BD, MSP, CSM, RPM | Reduce confusion and swirl, improve XFN alignment | • Create resource<br>• Get working group feedback<br>• Action feedback<br>• Get leadership feedback<br>• Socialize to key stakeholders |
| Q1/Q2 2026 | Maunang Kshatriya | Automate Store Selection Model Execution | Remove singular dependency on MK | Improves scalability, reduces bottlenecks, enables faster turnaround | • TBD |
| Q2/Q3 2026 | Jerry Jiang | V5 Data Science Model Iteration | Incorporate new performance data and learnings | Ensures recommendations stay current and aligned with evolving Caper success signals | • TBD |

---

## Model Evolution Overview

### Phase 1 – Launch Performance Model (March 2025)

**Focus**: Predicted weekly order counts for first 8 weeks after launch (new user acquisition)

**Key Outcomes**:
- R² = 0.94 (training) / 0.61 (testing)
- Identified key drivers: foot traffic, education level, younger population ratio, Google ratings, checkout type
- Found 10–20 carts per store optimizes order volume

**Recommendations**:
- Prioritize high-traffic stores with favorable demographics
- Favor stores with dedicated Caper lanes
- Use store-specific predictions for setting launch targets

### Phase 2 – Retention & Regular User Model (April 2025)

**Focus**: Extended analysis to weeks 9–16 post-launch (user retention)

**Key Results**:
- R² = 0.99 (training) / 0.50 (testing)
- Cart visibility → +58% regular users
- Cart placement parity linked to stronger retention
- Cart count plateau after 30

**Application**:
- Combined scoring: (3 × regular users) + avg weekly orders
- Used to reconcile acquisition vs. retention in store ranking

### Phase 3 – Expanded Feature & Optimization Model (September 2025)

**Overview**:
- Includes store size (sq ft) - stores >70k sqft correlate with higher usage
- Foot traffic remains strongest predictor
- Deployed carts impact positively up to ~20-30 carts before plateauing
- Bachelor+ ratio shows non-linear relationship
- Visible carts flag boosts order count by 33% and regular users by 58%

**Considerations**:
- Retailer-agnostic model ranks stores but doesn't capture retailer-specific nuances
- Predictions for net new retailers may lack reliability
- Input values must stay within training dataset range
- Dataset excludes stores launched before 2024-07-01

### Phase 4 – Enhanced Interpretability Model (January 2026)

**Overview**: Rebuilds framework using ElasticNet regression to improve interpretability and reduce overfitting

**Key Changes**:
- Predicts same variables as Phase 3 (weekly orders weeks 1-8, regular users post-week 16)
- Trained on 109 stores across 11 retailers (all launched after 2024-07-01)
- Uses regularized linear modeling for feature-level explainability

**Key Inputs**:
- Avg dwell time (Placer)
- Weekly foot traffic (Placer)
- Avg weekly visit frequency (Placer)
- Avg ticket size / basket size (Placer)
- High HHI % (>$125K household income)
- Weekend visit %

**Removed from V3**:
- Store size (SQFT) and education level (high correlation with foot traffic and HHI %)
- Store characteristics (e.g., self-checkout availability)
- Cart placement and visibility metrics (subjective, unavailable for new stores)

**Key Findings**:
- Avg dwell time is strongest positive predictor
- Foot traffic remains consistently strong driver
- Higher household income correlates positively with adoption
- Weekend-heavy traffic mixes correlate slightly negatively
- Basket size shows modest positive effect

**Application**:
- Intended as first-layer screening and ranking tool for large store sets
- Best for net-new retailers or early-stage selection where operational inputs unknown
- Outputs should be supplemented with qualitative Ops diligence

---

## Process SLAs

- **Business Day 0**: Request submitted via ROEST ("Analytics Support" sub-category)
- **Business Day 1-2**: Acknowledgement of submission
- **Business Day ~5-7**: Model results shared back with BD
  - Supplemental data may delay output
  - Higher priority requests from BD may delay other outputs

---

## Key Model Insights

- Foot traffic remains the strongest and most consistent predictor
- Cart visibility significantly improves both adoption and retention
- Store size (>70K sqft) correlates with higher usage; plateaus beyond that threshold
- Cart quantity effectiveness caps around 30 carts per store
- Education level may show semi-correlated / non-linear relationship to performance
- Retailer-agnostic design ensures flexibility but introduces variance across different profiles
- International data access remains a known gap

---

## Implementation Scale and Impact

Since March 2025:
- Provided store rankings for **~50 retailers** (~3k+ stores)
- Delivered custom retailer analyses
- Enabled earlier, data-backed store discussions with BD and MSP
- Achieved major efficiency gains through ROEST intake system
- Opportunity remains to streamline 3P intake system with advanced automation

---

## H1 '26 OKR Ladder (RGTM)

**Launch Success & Retailer Enablement** // Rodrigo Cordeiro

Build and launch foundational programs that scale retailer knowledge and operational excellence.

| Project | Need / Insight | Impact | Data Dependencies | XFN Dependencies |
|---------|----------------|--------|-------------------|------------------|
| Store Selection & Operational Alignment | Setting a retailer pilot up for success happens prior to launch - requires selecting optimal stores, determining appropriate cart quantities, and understanding store's unique operational needs | • Increased adoption of store selection process<br>• Standard assessment of retailer leadership buy-in<br>• Data backed cart quantity recommendations<br>• Improved baseline performance vs. historical cohorts | Continue store assessments process while partnering with DS on model evolution. Track baseline launch performance. | • S&P<br>• ES (RPM, CSM) |

---

## Resources

- Store Selection Model 2026 Version (V4)
- [MASTER] Caper Store Selection - BD x Ops
- Ops x DS - Caper Store Selection Meeting Notes
- BD / Ops Store Selection Process
- [Master] - Caper Store Selection Deck

---

## Functional Contributors

**RGTM**: Jake Eddy, Maunang Kshatriya, Matt Langton, Rodrigo Cordeiro
**Data Science**: Jerry Jiang, Radhika Anand
**Eng**: Zach Josephson (international data exploration)
**MSP**: Adam Spisak, Curtis Janes, Jordan Bain

---

*Document Source: Google Drive*
*Owner: Jake Eddy*
*Last Updated: February 17, 2026*
