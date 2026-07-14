# Metrics and economics standard

## Contents

1. Metric architecture
2. Metric definition contract
3. Lifecycle metrics
4. Unit economics
5. Scenario rules

## 1. Metric architecture

Use five layers:

1. **Primary user-value metric**: the outcome indicating users received the product’s core value.
2. **Input metrics**: behaviors causally upstream or diagnostically useful.
3. **Data-quality metrics**: whether other metrics are trustworthy.
4. **Guardrails**: outcomes that may not improve but must not degrade.
5. **Business metrics**: revenue, contribution margin, cash, and acquisition efficiency.

Avoid selecting a metric because it is easy to move. Google’s public HEART work supports mapping product goals to user-centered metrics rather than measuring activity without a goal.

Source: https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/

## 2. Metric definition contract

Every metric must state:

```yaml
name: "Stable metric name"
purpose: "Decision this metric informs"
formula: "Numerator / denominator or aggregation"
unit: "User, account, task, session, order, generation"
population: "Eligibility and exclusions"
event_definition: "Exact qualifying behavior"
window: "Calendar or natural usage cycle"
cohort: "Acquisition/start rule"
source: "Table, event stream, payment system, research artifact"
owner: "Maintainer"
version: "Definition version and effective date"
limitations: "Known blind spots"
```

Changing a metric definition requires a new version and backfill/bridge analysis. Do not silently change denominators.

## 3. Lifecycle metrics

### Discovery

- Eligible users with a recent occurrence.
- Frequency and consequence.
- Current workaround adoption and spend.
- Qualified recruitment rate by channel.

### Solution validation

- Unassisted critical-task completion.
- Time to first value.
- Critical error and trust failure.
- Costly commitment rate.

### MVP

- Activation tied to value.
- Return across natural cycles.
- Outcome completion and quality.
- Failure/support burden.

### Live

- Cohort retention or repeat purchase.
- Full-price conversion, renewal, refund, cancellation.
- Support minutes and cost per active/paid user.
- Organic referral and expansion where relevant.

### Scale

- Qualified CAC by channel.
- Incremental activation/retention/payment by cohort.
- Contribution margin and payback.
- Reliability, safety, privacy, accessibility, and support guardrails.

Do not force daily or weekly retention on event-driven products. Define the natural cycle from the user’s job.

## 4. Unit economics

At minimum calculate:

```text
Net revenue per transaction/user
= gross revenue
- refunds
- discounts
- taxes collected on behalf of authorities
- app-store/payment fees

Variable cost per transaction/user
= model/API inference
+ cloud/storage/bandwidth
+ human fulfillment/support
+ content/data licensing
+ channel/affiliate variable fees
+ fraud/chargeback allowance

Contribution margin
= net revenue - variable cost

Contribution margin rate
= contribution margin / net revenue

CAC
= incremental acquisition spend / new qualified acquired customers

Payback period
= CAC / monthly contribution margin per retained customer
```

For subscriptions, model retention/churn by cohort rather than multiplying one month by an assumed lifetime. For marketplaces, model both sides and subsidy. For AI products, include failed generations, retries, context growth, moderation, evals, and human review.

## 5. Scenario rules

Create downside, base, and upside scenarios. Each scenario must use internally consistent assumptions and cite their source.

Required sensitivity variables:

- Price and discount.
- Conversion.
- Retention/repeat frequency.
- Refund/cancellation.
- Acquisition cost.
- Variable model/fulfillment/support cost.
- Capacity or reliability threshold.

Do not average optimistic and pessimistic assumptions into false precision. Identify the two variables that most change the decision and design tests for them.
