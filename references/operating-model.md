# Operating model

## Contents

1. Decision state machine
2. End-to-end step contract
3. Gate 0: decision readiness
4. Gate 1: problem evidence
5. Gate 2: solution evidence
6. Gate 3: MVP behavior
7. Gate 4: repeatability and economics
8. Gate 5: scale readiness
9. Gate 6: sunset
10. Step-level execution contract
11. Decision log and review cadence

## 1. Decision state machine

Use a gate model because discovery, validation, launch, retention, monetization, scale, and sunset require different evidence. A built product may still be at discovery if it has no verified user behavior.

```text
INTAKE
  ↓
DECISION READY? ── no → PAUSE / frame decision
  ↓ yes
RISK OVERRIDE ── critical → ESCALATE or KILL
  ↓ clear
PROBLEM GATE ── fail → KILL or redefine problem/segment
  ↓ pass
SOLUTION GATE ── fail → ITERATE solution
  ↓ pass
MVP BEHAVIOR GATE ── fail → ITERATE or PAUSE to instrument
  ↓ pass
REPEATABILITY + ECONOMICS GATE ── fail → ITERATE model or KILL
  ↓ pass
SCALE GATE ── fail → remain LIVE
  ↓ pass
ADVANCE / SCALE

Any stage → SUNSET review when decline, risk, or opportunity cost dominates
```

Do not use gate passage as a permanent certification. Reopen a gate when the segment, value proposition, channel, price, market, model, or regulatory context materially changes.

## 2. End-to-end step contract

This matrix is normative. A step is not complete merely because prose exists.

| Step | Why it exists | Required dependencies | Completion condition | Consequence if wrong or skipped |
| --- | --- | --- | --- | --- |
| 0. Frame decision | Prevent research that cannot change action | Request, owner or accountable role, options, horizon, resource at stake | One decision; each outcome changes resource/action; exclusions named | Endless analysis, post-hoc reinterpretation, hidden multi-decision conflict |
| 1. Classify stage | Apply stage-appropriate evidence | Verified product artifacts and strongest evidence rung | Exactly one current stage and next gate justified by evidence | Premature scale claims or unnecessary discovery work |
| 2. Build evidence ledger | Make reasoning traceable and contradictions visible | Raw artifacts, source/date/segment | Critical claims labeled, graded, sourced, and contradicted where applicable | Opinion becomes fact; stale or biased evidence silently drives decision |
| 3. Run risk override | Prevent growth or ROI from overriding harm | Product use, affected parties, data, claims, domain, failure modes | Risk tier, vetoes, controls, owner, residual risk, reviewer identified | Illegal, unsafe, discriminatory, inaccessible, or irreversible deployment |
| 4. Validate actor/problem | Confirm a consequential reachable need rather than a feature desire | Eligible user evidence, trigger, workaround, frequency, consequence | Problem gate PASS/FAIL/UNKNOWN with actor system and reachable segment | Build solves founder idea, wrong user, wrong buyer, or trivial problem |
| 5. Test strategic/economic fit | Avoid valid-but-unviable products | Problem evidence, alternatives, distribution, pricing/cost evidence, constraints | Advantage/gap, payer alignment, opportunity cost, scenario economics documented | Team spends scarce capacity on unreachable, undifferentiated, or structurally loss-making work |
| 6. Define metrics | Make success measurable without gaming a local number | User outcome, natural cycle, instrumentable behavior, business model | Versioned primary/input/data-quality/guardrail/business metrics with owners | Vanity growth, denominator drift, local optimization, untrustworthy data |
| 7. Design decisive test | Resolve the highest-risk assumption at minimum cost | Evidence gaps, decision branches, metric definitions, risk controls | Precommitted hypothesis, population, method, thresholds, stop rule, artifact, decision map | Expensive build, ambiguous result, p-hacking, unsafe exposure, no decision |
| 8. Make decision | Convert learning into resource allocation | Gate results, evidence, economics, risk, contradictory evidence | Exactly one decision, confidence, reversal condition, strongest pro/con evidence | Framework report with no accountable action or permanent indecision |
| 9. Produce execution contract | Make the decision reproducible by another executor | Decision, remaining unknowns, owners, capacity | ≤3 actions each with owner/artifact/deadline/ceiling/completion/branch; exclusions listed | Scope explosion, unclear accountability, activity without learning |
| 10. Preserve assets | Turn each cycle into future speed and quality | Raw evidence, definitions, artifacts, decision log | Asset, location, owner, version, reuse trigger recorded | Every product restarts from zero; lessons become anecdotes |
| 11. Audit delivery | Catch hidden gaps before a real project relies on them | Complete packet, quality rubric, validator | Three audits pass, score ≥18/20, no critical zero, validator clean | Polished but unsafe, statistically invalid, or non-executable recommendation |

If a dependency is absent, do not fake completion. Mark the step `BLOCKED BY EVIDENCE`, route to a bounded acquisition action, and limit the decision to `PAUSE`, `ITERATE`, or `ESCALATE` as appropriate.

## 3. Gate 0: decision readiness

### Why this gate exists

Teams often produce analysis without knowing what decision it must change. This creates reports that cannot allocate resources or stop work.

### Required inputs

- One decision question.
- Named decision owner.
- Options under consideration.
- Decision horizon or review date.
- Resource or irreversible consequence at stake.

### Actions

1. Rewrite activity requests into decisions. Example: “research competitors” becomes “decide whether competitor evidence justifies entering segment X by date Y.”
2. Split independent decisions into separate packets.
3. Mark facts, assumptions, and unknowns.

### Completion rule

Pass only when another person can state what will happen differently for each possible decision.

### Failure consequence

Without this gate, evidence collection expands indefinitely and stakeholders can reinterpret the result after seeing it.

## 4. Gate 1: problem evidence

### Why this gate exists

Building a correct solution to a weak, infrequent, unreachable, or low-consequence problem still fails.

### Required inputs

- Target segment with eligibility criteria.
- Trigger and recent real occurrence.
- Current workaround or non-consumption.
- Frequency and consequence.
- Evidence of time, money, risk, status, or emotional cost.
- Reachable path to users.

### Default evidence minimum

Use this default to advance to solution validation:

- At least two research rounds.
- Four to eight relevant participants per round for qualitative interviews or usability work.
- At least five target users describing a recent, concrete occurrence rather than hypothetical intent.
- At least one non-interview source: analytics, search/support logs, observed workflow, transaction, commitment, or third-party dataset.
- At least one credible current workaround or evidence of non-consumption caused by constraints.
- Three or more convergent behavioral patterns within one segment, with contradictions documented.

These are default decision safeguards, not statistical proof. Override only by recording why access, risk, or urgency makes the default impossible; downgrade confidence and permit only a reversible next step.

### Completion rule

Pass when the team can name a reachable segment whose members repeatedly experience a consequential problem and already spend effort, time, money, or risk managing it.

### Fail branches

- No recent occurrence → redefine or kill the problem.
- Problem exists only after explanation → treat as weak evidence.
- Different segments show different problems → split segments.
- Problem is real but unreachable → pause for distribution discovery.
- Only founder experience exists → use it as one case, not market proof.

### Failure consequence

Skipping this gate creates polished products that solve founder imagination rather than user behavior.

## 5. Gate 2: solution evidence

### Why this gate exists

Problem evidence validates the problem, not the proposed mechanism, interface, trust model, or willingness to change behavior.

### Required inputs

- One proposed value mechanism.
- End-to-end core task.
- Prototype or manual service capable of delivering the outcome.
- Critical safety and trust requirements.

### Default evidence minimum

- Five unassisted tests with target users in the correct context.
- At least four of five complete the critical task without facilitator rescue for a low-risk product.
- Zero unresolved critical errors involving safety, money, privacy, irreversible data loss, or misleading output.
- At least three users demonstrate value through a behavior: save, use, import data, book, return, refer, deposit, preorder, or accept manual delivery.

For sensitive or high-impact products, require qualified review and a documented risk-control test; do not infer safety from usability.

### Completion rule

Pass when target users can independently reach the intended outcome and demonstrate a meaningful commitment without unacceptable guardrail failures.

### Fail branches

- Users cannot complete task → iterate interaction or reduce scope.
- Users complete task but show no value behavior → revisit proposition or problem frequency.
- Users value outcome but distrust delivery → test credibility, privacy, explanation, and human support.
- Manual delivery works but automation fails → keep concierge mode and test technical feasibility separately.

### Failure consequence

Skipping this gate confuses a compelling concept with a usable, trusted solution.

## 6. Gate 3: MVP behavior

### Why this gate exists

Lab success does not prove adoption, repeated use, reliability, or value under real conditions.

### Required inputs

- Production or realistic pilot.
- Stable event definitions and telemetry.
- Natural usage cycle.
- Activation event tied to user value.
- Support and failure logs.

### Default evidence minimum

- Data-quality checks pass: event completeness, join rate, denominator stability, duplicate handling, and cohort assignment.
- Users reach the activation event without staff intervention.
- At least two natural usage cycles are observed for recurring products.
- One-off products measure completion, outcome quality, payment/commitment, and referral or later reuse instead of artificial weekly retention.
- Cohorts are segmented by channel and target eligibility.

Do not impose a universal retention percentage. Precommit a threshold using user frequency, alternatives, comparable baseline, and business viability. Record the basis.

### Completion rule

Pass when repeated or outcome-complete behavior persists in eligible cohorts and cannot be explained solely by founder prompting, incentives, friends, or a one-time event.

### Fail branches

- No telemetry → `PAUSE`; instrument before interpretation.
- Activation low → inspect promise-to-first-value, onboarding, errors, and wrong acquisition.
- Activation high, return low → inspect frequency, value durability, reminders, trust, and whether the problem was one-off.
- Only one viral cohort works → remain MVP; test comparable cohorts.

### Failure consequence

Skipping this gate turns launch attention into a false claim of product value.

## 7. Gate 4: repeatability and economics

### Why this gate exists

Retention without payment may not sustain the product; payment with negative contribution margin or excessive support can destroy the business.

### Required inputs

- Payer, beneficiary, buyer, and approval path.
- Price, revenue frequency, refunds, discounts, taxes/fees.
- Variable model/API, payment, support, infrastructure, fulfillment, and channel costs.
- Cohort-level retention or repeat purchase.

### Default evidence minimum

- At least two comparable cohorts or purchase cycles showing repeat behavior.
- Real payment or a costly commitment; stated willingness is not payment evidence.
- Base, downside, and upside unit-economics scenarios.
- Contribution margin and cost-to-serve are known or bounded.
- Refund, cancellation, support, and failure behavior are measured.

### Completion rule

Pass when a defined segment repeatedly receives value, a payer repeatedly funds it, and the base case can reach positive contribution margin without violating guardrails.

### Fail branches

- User values but buyer will not pay → change buyer, packaging, timing, or model.
- Payment occurs only under heavy discount → treat full-price demand as unknown.
- Revenue grows while margin worsens → pause scale; repair economics.
- Support or AI inference cost grows faster than revenue → redesign delivery or pricing.

### Failure consequence

Skipping this gate scales revenue that may deepen losses and operational burden.

## 8. Gate 5: scale readiness

### Why this gate exists

A working small cohort does not prove acquisition is repeatable or that quality survives growth.

### Required inputs

- Repeatable acquisition channel.
- Cohort quality by channel.
- Contribution margin and payback.
- Capacity, reliability, support, security, and incident controls.
- Guardrail monitoring.

### Default evidence minimum

- At least three comparable cohorts or natural cycles.
- Acquisition, activation, retention, and payment definitions remain stable.
- Growth is not dominated by one unrepeatable event, founder network, or subsidy.
- Base-case contribution margin is positive or a funded, time-bounded path to positive margin is explicit.
- No critical safety, privacy, accessibility, reliability, or support regression.
- Owner and rollback conditions exist for scale experiments.

### Completion rule

Pass when incremental growth preserves cohort quality, economics, and operational guardrails.

### Fail branches

- Channel adds low-quality users → segment or stop channel.
- Growth breaks reliability/support → pause and increase capacity.
- CAC rises beyond payback tolerance → improve conversion, price, retention, or channel.
- Metric definitions drift during growth → freeze and version metrics before deciding.

### Failure consequence

Skipping this gate amplifies weak cohorts, bad economics, and hidden operational risk.

## 9. Gate 6: sunset

### Why this gate exists

Products persist because of sunk cost, identity, or unclear ownership even when opportunity cost and risk exceed value.

### Required inputs

- Trend in user value, strategic fit, economics, risk, maintenance, and opportunity cost.
- Contractual, legal, data, support, migration, and communication obligations.
- Affected users and alternatives.

### Completion rule

Choose `ITERATE`, `PAUSE`, or `KILL` with a migration and data-handling plan. Do not silently abandon users.

### Failure consequence

Unmanaged sunset creates user harm, compliance exposure, reputation loss, and indefinite maintenance drag.

## 10. Step-level execution contract

Every planned action must contain:

| Field | Requirement |
| --- | --- |
| Owner | One accountable person, not “team” |
| Question | One uncertainty the action resolves |
| Artifact | Interview notes, prototype, query, cohort table, pricing page, review memo, etc. |
| Population | Eligibility and exclusion criteria |
| Method | Exact action and tool |
| Deadline | Date or natural-cycle endpoint |
| Cost ceiling | Maximum money, hours, or users exposed |
| Success | Observable threshold |
| Failure | Observable threshold |
| Stop rule | Harm, cost, or data-quality condition |
| Branch | Decision caused by each outcome |

An action is incomplete if its result cannot change a decision.

## 11. Decision log and review cadence

Record:

- Packet version and date.
- Decision owner and contributors.
- Decision, confidence, evidence cut-off date.
- Rejected alternatives and reasons.
- Assumptions still open.
- Reversal conditions.
- Next review trigger: date, sample, cycle, incident, or threshold.

Reopen the packet when reversal conditions occur. Preserve previous versions; do not overwrite the history that explains why a decision was rational at the time.
