# Risk overrides

Read for every decision. Risk gates run before opportunity scoring.

## Risk tiers

| Tier | Examples | Required treatment |
| --- | --- | --- |
| R0 Low | Reversible personal productivity, no sensitive data | Standard product gates |
| R1 Moderate | Payments, user-generated content, business operations, personal data | Privacy/security review, rollback, support path |
| R2 Sensitive | Health tracking, children, biometrics, employment, education, consequential recommendations | Named reviewer, documented controls, human escalation, stricter guardrails |
| R3 Regulated/high-impact | Diagnosis, treatment, credit, insurance, legal decisions, critical infrastructure, safety-critical use | `ESCALATE`; qualified professional and legal/regulatory review before deployment |

The product’s actual claims and effects determine the tier. A “wellness journal” that claims to diagnose disease is not low risk.

## Severity and vetoes

- `S1`: reversible inconvenience.
- `S2`: meaningful time, money, privacy, access, or trust loss.
- `S3`: serious financial, legal, health, discrimination, security, or reputational harm.
- `S4`: catastrophic or irreversible harm.

Apply:

- Any plausible `S4` without proven prevention → `KILL` or `ESCALATE`.
- `S3` without named owner, detection, response, and qualified review → `PAUSE` or `ESCALATE`.
- Unconsented sensitive-data collection → `PAUSE`.
- Unknown data provenance or rights for a core AI/data feature → `PAUSE`.
- Inaccessible critical path for a required user population → do not advance the gate.
- Critical guardrail breach → stop exposure, preserve evidence, notify owner, rollback or escalate.
- Growth never overrides an unresolved veto.

## AI-specific controls

For AI features, document:

- Intended and prohibited use.
- Model/provider/version, fallback, and change policy.
- Evaluation set representing target contexts, languages, edge cases, and affected groups.
- Quality dimensions and pass thresholds.
- Hallucination, harmful output, bias, privacy, prompt injection, data leakage, and misuse failure modes.
- Human review and escalation for consequential output.
- Cost, latency, availability, retry, and degradation guardrails.
- User disclosure and uncertainty communication.
- Monitoring, incident response, rollback, and re-evaluation after model changes.

## Risk register

| Risk | Affected party | Severity | Likelihood | Detectability | Evidence | Control | Residual risk | Owner | Trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Every `S3`/`S4` risk requires a named owner and escalation trigger. “User discretion” is not a control for foreseeable product harm.

## High-impact decision

Return `ESCALATE` when a qualified reviewer or authority must approve the next action. Name the missing role and exact artifact required. Do not hide behind a generic disclaimer.

NIST AI RMF organizes risk work around Govern, Map, Measure, and Manage and emphasizes continuous lifecycle risk management, context, documented measurement, and an explicit decision on whether an AI system should proceed.

Sources:

- https://airc.nist.gov/airmf-resources/airmf/5-sec-core/
- https://airc.nist.gov/airmf-resources/playbook/
- https://www.nist.gov/itl/ai-risk-management-framework
