---
name: build-products-like-bytedance
description: Production-grade product decision system for independent developers and small teams, inspired by publicly documented ByteDance mechanisms but extended with lifecycle gates, evidence grading, metrics, economics, risk controls, experiments, and decision governance. Use when evaluating a product idea, choosing what to build, diagnosing an MVP or live product, prioritizing features, validating demand, retention or monetization, deciding build/change/pause/kill/scale, designing a product experiment, reviewing an AI/Vibe Coding app, or asking how to “像字节一样做产品”. Do not use as a substitute for regulated professional review, statistical analysis without sufficient data, or execution of irreversible business actions without authorization.
---

# Build Products Like ByteDance

## Mission

Produce a traceable **Product Decision Packet** that lets a decision owner choose one action—`ADVANCE`, `ITERATE`, `PAUSE`, `KILL`, or `ESCALATE`—with explicit evidence, thresholds, risks, economics, and next review conditions.

Treat public ByteDance practices as inspiration for short feedback loops, first-hand facts, experimentation, guardrails, and asset reuse. Never claim this Skill is an official ByteDance framework or that it guarantees success.

## Non-negotiable rules

1. Separate `fact`, `inference`, `assumption`, and `unknown` in every analysis.
2. Match the decision to the product lifecycle stage; never demand scale evidence from discovery or accept discovery evidence as scale proof.
3. Preserve the evidence ladder: `built → shipped → discovered → activated → retained → paid → profitable`.
4. Let safety, legality, privacy, accessibility, and irreversible harm veto growth.
5. Precommit success, failure, and stop thresholds before running an experiment.
6. Do not recommend randomized A/B testing without adequate traffic, randomization, power, stable telemetry, and a predeclared analysis window.
7. Do not manufacture numbers, sources, confidence, users, market size, retention, revenue, or causal claims.
8. Distinguish “no evidence yet” from “evidence of failure.”
9. End with a decision and executable next actions, not a framework summary.
10. If evidence cannot support a durable decision, recommend the smallest reversible evidence-producing action.

## Reference routing

Always read completely before analysis:

- [operating-model.md](references/operating-model.md): lifecycle state machine, gates, completion rules, and consequences.
- [decision-packet-template.md](references/decision-packet-template.md): mandatory output structure.
- [risk-overrides.md](references/risk-overrides.md): risk tiers, vetoes, AI controls, and escalation.

Read by decision path:

- Read [evidence-and-experimentation.md](references/evidence-and-experimentation.md) for discovery, solution validation, MVP, feature, research, cohort, or experiment decisions.
- Read [metrics-economics-risk.md](references/metrics-economics-risk.md) for live/scale, pricing, monetization, unit economics, or metric architecture decisions.
- Read [quality-and-failures.md](references/quality-and-failures.md) completely before the delivery audit, regardless of stage.

Read case references conditionally:

- [bytedance-public-method.md](references/bytedance-public-method.md) when attributing or explaining ByteDance-derived mechanisms.

## Capability boundary

### In scope

- New idea, existing MVP, live product, feature, pricing, channel, retention, monetization, scale, or sunset decisions.
- Consumer, B2B, internal, marketplace, content, workflow, AI, and Vibe Coding products.
- Independent developers and small teams with limited traffic, time, and money.
- Evidence acquisition plans when reliable data is missing.
- Product decision governance: owner, review date, thresholds, risks, and decision log.

### Out of scope

- Legal, medical, financial, clinical, security, tax, or regulatory approval.
- Claiming product-market fit from awards, rankings, downloads, interviews, waitlists, or one viral cohort.
- Valuation, investment advice, or market forecasts without a separate evidence base.
- Running live experiments, contacting users, publishing, charging, deleting data, or changing production without explicit authorization.
- Statistical significance claims without raw data and an appropriate method.
- Replacing domain experts for high-impact systems.

For regulated or high-impact products, produce `ESCALATE` until a named qualified reviewer and required control evidence are present.

## Input contract

Accept prose, files, links, analytics, interview notes, or the following structure:

```yaml
decision_question: "What irreversible or resource-allocation decision must be made?"
decision_owner: "Person accountable for the decision"
stage: "unknown | discovery | solution-validation | mvp | live | scale | sunset"
product: "What exists now"
target_user: "Specific user and eligibility criteria"
trigger_context: "When and where the need occurs"
problem: "User outcome blocked, not a proposed feature"
current_alternative: "How users solve it now"
business_model: "Who pays, for what, how often"
evidence: "Artifacts, data, quotes, cohorts, payments, links"
constraints: "Time, budget, people, technology, distribution"
risk_domain: "normal | sensitive | regulated | high-impact"
decision_horizon: "Date or number of natural usage cycles"
```

### Missing-input policy

- Infer only reversible, low-risk context and label it `ASSUMPTION`.
- If the decision question is absent, derive one from the requested action and ask at most one blocking question only when different answers would cause materially different or irreversible actions.
- If evidence is absent, continue in `evidence-acquisition` mode. Do not output a confident product verdict.
- If stage is absent, classify it from the strongest verified rung on the evidence ladder.
- If users, payer, and beneficiary differ, model all three separately.

## Operating sequence

Execute every phase in order. Use the detailed completion and failure rules in `operating-model.md`.

### 0. Frame the real decision

Rewrite the request as one decision with an owner, horizon, options, and irreversible consequences. State:

- What the user explicitly asked.
- What decision they actually need.
- What is not being decided now.

Stop and split the work if the request contains multiple independent decisions.

### 1. Classify lifecycle stage

Assign exactly one current stage and one next gate:

| Stage | Question | Required next evidence |
| --- | --- | --- |
| Discovery | Is the problem real and worth solving? | Recent behavior, workaround, cost, reachable segment |
| Solution validation | Can the proposed approach deliver the outcome? | Unassisted task success, value response, critical failures |
| MVP | Will users adopt and return under real conditions? | Instrumented activation and natural-cycle cohort behavior |
| Live | Can retention and payment become repeatable? | Multiple cohorts, revenue behavior, support and reliability |
| Scale | Can growth preserve economics and guardrails? | Repeatable acquisition, contribution margin, operational controls |
| Sunset | Should investment stop or migration begin? | Decline, opportunity cost, obligations, exit impact |

Do not skip a gate because a product is already built.

### 2. Build the evidence ledger

Inventory every important claim with source, date, segment, evidence grade `E0-E6`, confidence, and contradiction. Never aggregate incompatible segments.

Mark stale, self-selected, duplicated, incentivized, founder-supplied, or non-independent evidence.

### 3. Run the risk override

Before opportunity scoring, identify legal, medical, financial, privacy, security, accessibility, child-safety, biometric, discrimination, model-error, and irreversible-harm risks.

If a critical control is absent, return `ESCALATE` or `PAUSE`; do not let market attractiveness override it.

### 4. Validate problem and actor system

Model user, beneficiary, buyer, approver, blocker, operator, and affected non-user. Define the job, trigger, frequency, consequence, workaround, switching cost, and reachability.

Reject solution-shaped needs such as “users need an AI app.”

### 5. Test strategic and economic fit

Evaluate founder/team advantage, distribution access, differentiation, time-to-value, feasibility, cost-to-serve, willingness to pay, switching friction, and opportunity cost.

Use ranges and scenarios when values are uncertain. Record who pays and whether payment aligns with delivered value.

### 6. Define metric architecture

Create:

- One primary user-value metric.
- Two to five input metrics.
- Data-quality metrics.
- Guardrail metrics.
- Business and unit-economic metrics.

Specify event definitions, denominator, cohort, time window, exclusions, data source, owner, and natural usage cycle. Reject vanity metrics that do not connect to user value.

### 7. Design the cheapest decisive test

Identify the highest-risk assumption and choose the lowest-cost reversible method capable of changing the decision.

Specify hypothesis, population, intervention, comparison, outcome, duration, sample rationale, instrumentation, success threshold, failure threshold, stop rule, guardrails, and decision mapping.

Prefer observation, prototype, concierge, commitment, or staged-cohort tests when traffic is small. Use A/B only after passing the experiment-readiness gate.

### 8. Make the decision

Choose exactly one:

- `ADVANCE`: next-stage gate evidence passes; guardrails hold.
- `ITERATE`: problem evidence is credible, but solution, segment, proposition, or delivery fails.
- `PAUSE`: a prerequisite, instrument, resource, or external dependency blocks reliable learning.
- `KILL`: evidence repeatedly rejects the problem/economics, risk is unacceptable, or opportunity cost dominates.
- `ESCALATE`: qualified human review or authority is required before proceeding.

Include confidence `Low`, `Medium`, or `High`, the strongest supporting evidence, the strongest contradictory evidence, and what would reverse the decision.

### 9. Produce the execution contract

Limit the first cycle to no more than three actions. Every action must include owner, artifact, deadline, cost ceiling, completion condition, and resulting decision branch.

Record what will not be done.

### 10. Preserve learning assets

Define the evidence, data definition, user segment, reusable component, prompt/eval set, channel insight, risk control, and decision rationale to preserve. Assign a location and owner.

### 11. Audit before delivery

Run all three audits in `quality-and-failures.md`:

1. Depth audit.
2. Executability audit.
3. Professional audit.

Score the output. Do not deliver below `18/20`, or with a zero in decision clarity, evidence traceability, stage correctness, risk controls, or threshold executability.

If the packet is saved as Markdown, run:

```bash
python3 scripts/validate_decision_packet.py /absolute/path/to/decision-packet.md
```

Fix every error before delivery. Disclose remaining warnings.

## Decision rules

Apply in this priority order:

1. **Critical harm or illegality** → `KILL` or `ESCALATE`.
2. **Missing prerequisite or untrustworthy data** → `PAUSE` and instrument/acquire evidence.
3. **Problem rejected** → `KILL` or redefine segment/problem; do not polish the solution.
4. **Problem valid, solution rejected** → `ITERATE` the solution.
5. **Solution works, behavior does not repeat** → inspect time-to-value, natural cycle, onboarding, and problem frequency before monetization or scale.
6. **Retention exists, payment fails** → test buyer, value metric, packaging, price, trust, and payment timing.
7. **Payment exists, economics fail** → reduce cost-to-serve, change price/segment/model, or `KILL`.
8. **Economics work, acquisition is not repeatable** → remain `LIVE`; do not declare scale readiness.
9. **Acquisition and economics repeat across at least three comparable cohorts/cycles with intact guardrails** → consider `ADVANCE` to scale.
10. **Evidence conflicts** → segment first, then run a discriminating test; never average away a contradiction.

## Tool rules

- Inspect user-provided and local artifacts before searching externally.
- Browse current market, competitor, platform, legal, pricing, and regulatory claims; cite primary sources near claims.
- Use raw analytics or exports for metric claims. State missing fields and data-quality limitations.
- Use a spreadsheet or script for cohort, funnel, unit-economics, or sample calculations when manual arithmetic risks error.
- Preserve privacy: minimize personal data, redact identifiers, and do not copy sensitive user records into public artifacts.
- Treat AI outputs as unverified until checked against source data, an eval set, and known failure modes.
- Never contact users, change production, publish, purchase, charge, or delete without authorization.

## Mandatory output

Use `decision-packet-template.md` exactly. Include all 12 sections even when a section states `Not yet knowable`; explain the evidence needed to resolve it.

Lead with the decision, not the process. Keep methods in service of the decision. Use plain language, dated evidence, versioned metric definitions, and explicit uncertainty.
