# Quality, review, and failure standard

## Contents

1. Production quality rubric
2. Three-pass audit
3. Acceptance checklist
4. Low-quality patterns and corrections
5. Exception handling
6. Revision protocol

## 1. Production quality rubric

Score 0, 1, or 2 on each dimension:

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Decision clarity | No owner/action | Decision implied | One owner, options, horizon, consequence |
| Stage correctness | Wrong or absent | Stage named, weak gate logic | Stage proven from evidence; next gate explicit |
| Evidence traceability | Claims unsourced | Some sources/labels | Ledger with source, date, segment, grade, contradiction |
| Problem integrity | Solution-shaped | User/problem broad | Actor, trigger, job, workaround, cost, reachability |
| Experiment validity | Activity, no decision | Hypothesis/test present | Decisive, cheapest valid test with thresholds and stop rule |
| Metric integrity | Vanity/undefined | Primary metric only | Versioned primary, inputs, data quality, guardrails, business |
| Economics | Ignored | Revenue or rough costs | Scenario-based contribution margin and acquisition logic |
| Risk controls | Generic disclaimer | Risks listed | Tiered risk, vetoes, owners, controls, residual risk |
| Execution | Suggestions | Actions lack fields | ≤3 actions with owner, artifact, deadline, ceiling, branch |
| Calibration and learning | Overconfident/no assets | Uncertainty or assets partial | Confidence, reversal condition, decision log, asset ledger |

Pass criteria:

- Total at least `18/20`.
- No zero in decision clarity, stage correctness, evidence traceability, experiment validity, metric integrity, or risk controls.
- Every factual claim that could change the decision has a source or is labeled unknown.

The score is a delivery gate, not proof that the decision is correct. Every score of `2` must cite a section, claim ID, metric definition, or control in the packet. For R2/R3 products, self-scoring never replaces sign-off by the named qualified reviewer.

## 2. Three-pass audit

### Pass 1: depth

Ask and repair:

- Did the packet solve only the stated task, or the resource decision underneath it?
- Are user, beneficiary, buyer, approver, operator, blocker, and affected non-user distinguished?
- Are distribution, switching cost, economics, operational burden, accessibility, and risk included?
- Are second-order effects and opportunity cost visible?
- Are alternatives—including doing nothing—compared?
- Are contradictions preserved rather than averaged away?
- Is the next lifecycle gate, not a generic checklist, driving the work?

Fail if any omitted element could reverse the decision.

### Pass 2: executability

Ask and repair:

- Does each step state why it exists, required input, action, completion condition, and failure consequence?
- Does every experiment have a population, method, metric definition, threshold, stop rule, duration, owner, artifact, and decision mapping?
- Can a new executor identify the exact next three actions without asking the author?
- Are vague phrases replaced with observable conditions?
- Can the packet continue when data is missing or contradictory?
- Is every external action within authorization?

Fail if two competent executors could take materially different actions from the same instruction without documenting why.

### Pass 3: professional rigor

Ask and repair:

- Are causal claims supported by valid design?
- Are sample limitations, selection bias, instrumentation, denominator, and cohort issues explicit?
- Are metrics linked to user value and guarded against local optimization?
- Are unit economics and cost-to-serve complete enough to prevent scaling losses?
- Are high-impact AI/product risks governed, mapped, measured, and managed?
- Is the output versioned, traceable, reversible, and reviewable?
- Does the packet state what evidence would reverse its decision?
- Has framework theater been removed?

Fail if the packet looks complete but cannot survive challenge from product, data, finance, design, engineering, legal/risk, or an affected user.

## 3. Acceptance checklist

- [ ] One decision, one owner, one horizon.
- [ ] Explicit current stage and next gate.
- [ ] Facts, inferences, assumptions, and unknowns separated.
- [ ] Evidence ledger includes source, date, segment, grade, contradiction.
- [ ] User, buyer, beneficiary, blocker, and affected non-user modeled.
- [ ] Current workaround, frequency, consequence, switching cost, and reachability documented.
- [ ] Alternatives include do nothing/manual/service/partner/build/buy where relevant.
- [ ] Primary, input, data-quality, guardrail, and business metrics defined.
- [ ] Metric definitions include denominator, cohort, window, owner, and version.
- [ ] Unit economics includes variable AI, support, payment, refund, and channel costs.
- [ ] Highest-risk assumption and cheapest decisive test identified.
- [ ] Experiment has precommitted success, failure, stop, and decision branches.
- [ ] A/B readiness checked before recommending randomization.
- [ ] Risk tier, vetoes, controls, residual risk, owner, and escalation identified.
- [ ] Decision is one of ADVANCE/ITERATE/PAUSE/KILL/ESCALATE.
- [ ] Confidence and strongest contradiction are stated.
- [ ] Reversal condition and next review trigger are explicit.
- [ ] First cycle has no more than three fully specified actions.
- [ ] “Will not do” list prevents scope leakage.
- [ ] Asset ledger and storage owner are defined.
- [ ] Rubric score ≥18/20 with no critical zero.
- [ ] Markdown validator passes if an artifact was created.

## 4. Low-quality patterns and corrections

| Failure | Why it fails | Correction |
| --- | --- | --- |
| Framework theater | Labels do not change a decision | Tie each section to a gate, threshold, and branch |
| Template completion | Empty fields disguised as analysis | Mark unknown and create evidence action; do not infer |
| Vanity success | Awards/downloads/rankings treated as PMF | Place evidence on the built→profitable ladder |
| Premature A/B | Tiny or biased samples produce noise | Use observation, prototypes, commitments, or cohorts |
| Interview democracy | Counting opinions as prevalence | Use recent behavior, segment eligibility, and non-interview evidence |
| One-metric optimization | Local metric harms product/system | Add OEC/user value, data quality, diagnostics, and guardrails |
| Universal retention | Wrong time window for the user job | Define natural usage cycle and outcome completion |
| False precision | Unsupported scores create confidence | Use ranges, evidence grades, and sensitivity variables |
| Market-size theater | TAM replaces reachable demand | Test recruitment, channel conversion, and buyer behavior |
| Founder-story proof | One lived experience treated as market | Keep as E2 for one case; recruit independent users |
| “Users need education” | Protects a failed hypothesis | State new evidence required; change proposition/segment or kill |
| Build-first experiment | Test is already expensive and irreversible | Choose the cheapest reversible falsification |
| No kill threshold | Sunk cost prolongs weak product | Precommit failure and stop conditions |
| Revenue-only economics | Growth may deepen losses | Calculate contribution margin, support, model cost, refunds, CAC |
| AI magic | Model quality and harm are assumed | Build eval set, failure taxonomy, human escalation, monitoring |
| Strategy by competitor copy | Copies visible features, not user system | Compare actor, job, distribution, economics, and feedback loop |
| Action list without owner | Nobody is accountable | One owner, artifact, date, ceiling, branch per action |
| Report without reversal | Decision becomes dogma | Add confidence, contradictory evidence, and reversal condition |

## 5. Exception handling

| Exception | Response | Forbidden response |
| --- | --- | --- |
| No evidence | Evidence-acquisition mode; reversible action only | Confident verdict |
| Conflicting evidence | Split by segment/source/version; design discriminating test | Average contradiction away |
| Small sample | Qualitative rounds, commitment, staged cohorts | Statistical significance claim |
| No telemetry | PAUSE and instrument | Interpret anecdotes as retention |
| Metric definition changed | Version, bridge, or recompute | Compare incompatible periods |
| Multiple decisions | Split packets and dependencies | One blended recommendation |
| Stakeholder conflict | Name decision owner, criteria, and escalation | “Align stakeholders” |
| Founder attachment | Precommit thresholds; seek independent evidence | Move goalposts after results |
| One viral spike | Analyze source-specific cohorts and repeat | Declare PMF |
| Tool/data access failure | Log missing source and downgrade confidence | Fabricate or silently omit |
| Sensitive/regulated domain | ESCALATE to qualified reviewer | Generic disclaimer and proceed |
| AI nondeterminism | Eval set, repeated trials, failure distribution, fallback | Single demo as proof |
| Critical incident | Stop exposure, preserve evidence, notify owner, rollback/escalate | Continue test for sample size |
| External dependency | PAUSE with owner/date/alternative | Indefinite waiting |

## 6. Revision protocol

When audit or real use reveals a weakness:

1. Record the failed scenario and decision risk.
2. Identify whether the defect belongs to intake, gate logic, evidence, metric, risk, output, or validator.
3. Modify the smallest authoritative section; avoid duplicate rules across files.
4. Update template or validator if the defect can recur mechanically.
5. Re-run at least one normal, one missing-data, and one high-risk scenario.
6. Re-score all three audits.
7. Update Skill metadata if trigger or scope changed.

Do not patch a single example with a special-case answer when the underlying rule is general.
