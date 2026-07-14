# Evidence and experimentation standard

## Contents

1. Evidence ledger
2. Evidence grades
3. Confidence calibration
4. Research rules
5. Experiment selection
6. A/B readiness gate
7. Experiment card
8. Conflicts and anomalies
9. Data-quality checks

## 1. Evidence ledger

Maintain one row per decision-relevant claim:

| Claim ID | Claim | Type | Grade | Source | Segment | Date | Independence | Contradiction | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Allowed claim types: `FACT`, `INFERENCE`, `ASSUMPTION`, `UNKNOWN`.

Rules:

- A claim without a source is an assumption.
- A plan, target, forecast, or founder belief is not a result.
- A summarized report does not replace raw quotes, events, transactions, or observations when available.
- Evidence from friends, employees, competition judges, incentivized testers, or founder communities must be marked for selection bias.
- Evidence older than the current product, price, segment, channel, or model version may be stale.

## 2. Evidence grades

| Grade | Evidence | Examples | Supports |
| --- | --- | --- | --- |
| E0 | Unverified assertion | Founder belief, AI suggestion, roadmap claim | Research question only |
| E1 | Stated opinion or secondary signal | Survey intent, social comments, market article, competitor feature | Directional hypothesis |
| E2 | Observed recent behavior | Workflow observation, support logs, analytics, recent workaround, usability behavior | Problem/interaction evidence |
| E3 | Costly commitment | Data import, scheduled trial, deposit, preorder, permission, time investment | Strong solution/demand signal |
| E4 | Repeated value behavior | Return across natural cycles, repeated task completion, retained cohort | Retention/value evidence |
| E5 | Economic behavior | Full-price payment, renewal, repeat purchase, organic referral | Monetization evidence |
| E6 | Repeatable positive system | Multiple comparable cohorts with positive contribution margin and intact guardrails | Scale evidence |

Do not average grades. Report the strongest evidence and the weakest critical assumption separately.

## 3. Confidence calibration

Score each critical claim from 0-2 on five dimensions:

1. **Directness**: hearsay (0), stated by target user (1), observed behavior/transaction (2).
2. **Relevance**: adjacent segment/context (0), partial match (1), exact decision population/context (2).
3. **Recency**: obsolete version/context (0), possibly current (1), current and dated (2).
4. **Independence**: same biased source (0), mixed sources (1), multiple independent sources (2).
5. **Replicability**: one-off (0), repeated pattern (1), repeated cohorts/cycles (2).

Interpret total:

- `0-3`: Low—do not allocate irreversible resources.
- `4-7`: Medium—permit bounded reversible action.
- `8-10`: High—permit stage-appropriate decision if risk controls pass.

Confidence is stage-specific. High-confidence problem evidence does not create high-confidence monetization evidence.

## 4. Research rules

### Interview for past behavior

Ask:

- Tell me about the last time this happened.
- What triggered it?
- What did you do first, then next?
- What did it cost in time, money, risk, delay, status, or emotion?
- What alternatives did you try and why did they fail?
- Who else was involved or needed to approve?

Avoid:

- Would you use this?
- Do you like this idea?
- How much would you pay for a hypothetical product?
- Feature wish lists without a recent incident.

### Sampling

- Recruit against explicit eligibility criteria.
- Include failures, churned users, non-users, and accessibility needs; do not study only fans or active users.
- Use four to eight participants per qualitative round as a default, then run another round after learning rather than hiding variation in one large batch.
- Do not claim population prevalence from qualitative samples.

### Usability

- Test an end-to-end core task in realistic context.
- Do not teach, sell, or rescue during the critical task.
- Record completion, time, critical error, hesitation, workaround, trust failure, and outcome quality.
- Separate usability failure from value failure.

Public support: GOV.UK advises starting from users and the full problem, treating non-user opinions as assumptions, using quick prototypes, and commonly using four to eight participants per qualitative round; surveys and A/B tests require much larger samples.

Sources:

- https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs
- https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs
- https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service

## 5. Experiment selection

Choose the method by uncertainty:

| Uncertainty | Cheapest valid methods | Invalid shortcut |
| --- | --- | --- |
| Problem exists | Recent-behavior interviews, observation, logs, current spending | Feature survey |
| Segment reachable | Recruitment test, channel landing page, outbound response | Total market size |
| Message resonates | Message test with qualified traffic, comprehension interview | Likes from friends |
| Workflow usable | Unassisted prototype test | Guided demo applause |
| Value delivered | Concierge/manual outcome, prototype, staged pilot | Screenshot preference |
| Commitment | Deposit, preorder, booking, data import, permission | “Would pay” answer |
| Retention | Natural-cycle cohorts | Raw DAU without cohorts |
| Price | Real offers to eligible buyers, package test | Generic willingness survey |
| Causality at scale | Randomized controlled experiment | Before/after comparison alone |
| Scale economics | Incremental cohort/channel test | Blended historical averages |

## 6. A/B readiness gate

Use randomized A/B only when all are true:

1. Stable unit of randomization exists.
2. Treatment and control cannot contaminate each other materially.
3. Exposure is logged correctly.
4. Primary and guardrail metrics are defined before launch.
5. Baseline rate and minimum detectable effect are available.
6. Power/sample calculation supports the planned traffic and duration.
7. Analysis window and stopping rules are predeclared.
8. Sample-ratio mismatch and data loss can be detected.
9. Novelty, seasonality, network effects, and repeated peeking are addressed.
10. Ethical and safety review permits randomization.

If any item fails, select a different method or repair the platform. Do not call an informal split an A/B test.

Microsoft’s public experimentation guidance emphasizes randomization, power, data-quality metrics, overall evaluation criteria, local diagnostics, guardrails, and caution about repeated peeking.

Sources:

- https://www.microsoft.com/en-us/research/publication/online-experimentation-at-microsoft/
- https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/
- https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/

## 7. Experiment card

Complete before execution:

```yaml
decision_changed: "Which decision will this result change?"
risk_assumption: "Highest-risk assumption tested"
population: "Eligibility and exclusions"
observation: "Evidence that motivates the hypothesis"
hypothesis: "If change X, user Y will perform behavior Z because mechanism M"
method: "Interview | prototype | concierge | commitment | cohort | randomized"
comparison: "Baseline/control/current alternative"
primary_outcome: "Metric and exact definition"
guardrails: "Metrics and veto thresholds"
sample_rationale: "Why this sample can answer the question"
duration: "Calendar window or natural cycles"
success_threshold: "Precommitted observable condition"
failure_threshold: "Precommitted observable condition"
stop_rule: "Harm, data, cost, or futility condition"
decision_map:
  success: "ADVANCE/other"
  mixed: "ITERATE/other"
  failure: "KILL/other"
owner: "Accountable person"
artifact: "Raw data and report location"
```

An experiment is invalid if it cannot produce a result that changes the decision.

## 8. Conflicts and anomalies

| Condition | Required response |
| --- | --- |
| Interviews positive, behavior weak | Trust behavior more; inspect recruitment, incentives, and time-to-value |
| One segment succeeds, another fails | Split segments; do not average |
| New cohort succeeds after viral event | Repeat with comparable acquisition source |
| Metric rises, guardrail falls | Do not launch until total evaluation passes |
| Founder users succeed, cold users fail | Treat founder-assisted path as a separate product/service |
| Payment happens, refunds rise | Reassess promise, onboarding, quality, and ethical marketing |
| Correlation appears without intervention | Do not claim causality; design a discriminating test |
| Test result contradicts prior data | Audit instrumentation and version/context first, then replicate |

## 9. Data-quality checks

Before metric interpretation, verify:

- Event name, version, timestamp, user/session/entity key.
- Eligibility and exposure.
- Denominator and exclusions.
- Missingness, duplication, bot/internal traffic, test accounts.
- Time zone and cohort assignment.
- Join success and data loss.
- Product/model/version consistency.
- Payment, refund, cancellation, and cost reconciliation.
- Segment size and confidence limits when quantitative inference is claimed.

If data quality fails, return `PAUSE`. Fix measurement before product interpretation.
