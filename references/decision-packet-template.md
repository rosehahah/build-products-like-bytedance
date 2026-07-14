# Product Decision Packet template

Use every section. Replace missing answers with `UNKNOWN`, explain why they matter, and assign an evidence action. Do not delete sections to hide missing work.

```markdown
# Product Decision Packet: [Product / decision]

> Version: [vX.Y]
> Decision owner: [one person]
> Evidence cut-off: [YYYY-MM-DD]
> Review trigger: [date / cycle / threshold / incident]
> Current stage: [DISCOVERY / SOLUTION VALIDATION / MVP / LIVE / SCALE / SUNSET]
> Decision: [ADVANCE / ITERATE / PAUSE / KILL / ESCALATE]
> Confidence: [LOW / MEDIUM / HIGH]

## 1. Decision

- Decision question: [one resource-allocation or irreversible decision]
- Recommendation: [one sentence]
- Why now: [deadline, cost, risk, or opportunity]
- What is not being decided: [explicit exclusion]
- Strongest supporting evidence: [claim ID]
- Strongest contradictory evidence: [claim ID]
- What would reverse this decision: [observable condition]

## 2. Scope and stage

- Product state: [what exists now]
- Verified evidence rung: [built / shipped / discovered / activated / retained / paid / profitable]
- Current lifecycle stage and reason: [stage + evidence]
- Next gate: [gate]
- Decision horizon: [date or natural cycles]
- Constraints: [time, money, people, technology, channel]

## 3. Evidence ledger

| ID | Claim | Type | Grade | Source/date | Segment/context | Independence/limits | Contradiction | Confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | [...] | FACT | E2 | [...] | [...] | [...] | [...] | [...] |

### Evidence debt

| Unknown | Why decision-sensitive | Acquisition action | Owner | Deadline | Decision changed |
| --- | --- | --- | --- | --- | --- |

## 4. Problem and opportunity

### Actor system

| Actor | Desired outcome | Current behavior | Cost/risk | Power or constraint |
| --- | --- | --- | --- | --- |

- Trigger and context: [...]
- Current workaround / do nothing: [...]
- Frequency: [...]
- Consequence: [...]
- Reachable segment: [...]
- Switching cost: [...]
- Why existing alternatives fail: [...]
- Problem-gate result: [PASS / FAIL / UNKNOWN]

## 5. Strategic and economic fit

- Founder/team advantage: [...]
- Distribution advantage or gap: [...]
- Differentiation and defensibility: [...]
- Time to first value: [...]
- Payer / buyer / beneficiary alignment: [...]
- Revenue model and price evidence: [...]
- Cost-to-serve: [...]
- Opportunity cost and alternatives: [...]

| Scenario | Price/net revenue | Conversion | Retention/repeat | Variable cost | CAC | Contribution margin | Payback | Source/assumption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Downside | | | | | | | | |
| Base | | | | | | | | |
| Upside | | | | | | | | |

## 6. Metrics

### Primary user-value metric

- Name/version: [...]
- Formula and unit: [...]
- Population/denominator: [...]
- Event and data source: [...]
- Cohort/window/natural cycle: [...]
- Owner: [...]
- Limitation: [...]

### Metric tree

| Layer | Metric | Definition | Threshold | Source | Owner |
| --- | --- | --- | --- | --- | --- |
| Primary | | | | | |
| Input | | | | | |
| Data quality | | | | | |
| Guardrail | | | | | |
| Business | | | | | |

## 7. Experiment plan

- Decision changed: [...]
- Highest-risk assumption: [...]
- Observation: [...]
- Hypothesis: [...]
- Population and exclusions: [...]
- Method: [...]
- Comparison/baseline: [...]
- Primary outcome: [...]
- Guardrails: [...]
- Sample rationale: [...]
- Duration/natural cycles: [...]
- Instrumentation and data-quality checks: [...]
- Success threshold: [...]
- Failure threshold: [...]
- Stop rule: [...]
- Owner: [...]
- Raw artifact location: [...]

| Result | Decision branch |
| --- | --- |
| Success | [...] |
| Mixed | [...] |
| Failure | [...] |
| Critical guardrail breach | [...] |

## 8. Risk and controls

- Risk tier: [R0 / R1 / R2 / R3]
- Required qualified reviewer: [name/role or NONE]

| Risk | Affected party | Severity | Likelihood | Evidence | Control | Residual risk | Owner | Stop/escalation trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## 9. Decision branches

| Decision | Exact condition | Resource consequence | Reversal condition |
| --- | --- | --- | --- |
| ADVANCE | [...] | [...] | [...] |
| ITERATE | [...] | [...] | [...] |
| PAUSE | [...] | [...] | [...] |
| KILL | [...] | [...] | [...] |
| ESCALATE | [...] | [...] | [...] |

## 10. Execution plan

| # | Owner | Question resolved | Action/method | Artifact | Deadline | Cost ceiling | Completion | Branch |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |

### Will not do

- [...]

## 11. Asset ledger

| Asset | What must be preserved | Location | Owner | Reuse trigger |
| --- | --- | --- | --- | --- |
| User | | | | |
| Data | | | | |
| Product/AI | | | | |
| Distribution | | | | |
| Risk/control | | | | |
| Decision rationale | | | | |

## 12. Confidence and review

- Overall confidence and basis: [...]
- Critical unknowns: [...]
- Bias and limitations: [...]
- Reversal condition: [...]
- Next review trigger: [...]
- Decision log entry: [version, date, owner, decision]

### Quality score

| Dimension | Score 0-2 | Evidence |
| --- | --- | --- |
| Decision clarity | | |
| Stage correctness | | |
| Evidence traceability | | |
| Problem integrity | | |
| Experiment validity | | |
| Metric integrity | | |
| Economics | | |
| Risk controls | | |
| Execution | | |
| Calibration and learning | | |
| **Total** | **/20** | **Must be ≥18; no critical zero** |
```
