# Build Products Like ByteDance

A production-grade product decision Skill for independent developers and small teams. It turns incomplete product information into a traceable decision packet with lifecycle gates, evidence grading, metrics, economics, risk controls, experiments, and explicit next actions.

The project is inspired by publicly documented ByteDance mechanisms, but it is not an official ByteDance framework and does not claim to reproduce ByteDance's results.

## What it produces

Every run ends with exactly one decision:

- `ADVANCE`
- `ITERATE`
- `PAUSE`
- `KILL`
- `ESCALATE`

The decision includes evidence, confidence, thresholds, risks, economics, a reversal condition, and no more than three executable next actions.

## Install

Copy this repository into your Codex skills directory:

```bash
git clone https://github.com/rosehahah/build-products-like-bytedance.git ~/.codex/skills/build-products-like-bytedance
```

Restart Codex if the Skill is not discovered immediately.

## Use

Invoke:

```text
$build-products-like-bytedance
```

Then provide a product idea, MVP, live product, feature, pricing, retention, monetization, scale, or sunset decision. The input contract is documented in [SKILL.md](SKILL.md).

## Repository structure

- `SKILL.md`: orchestration, scope, rules, and routing.
- `references/operating-model.md`: lifecycle gates and step contracts.
- `references/evidence-and-experimentation.md`: evidence, research, and experiment standards.
- `references/metrics-economics-risk.md`: metric and unit-economic standards.
- `references/risk-overrides.md`: risk vetoes and AI controls.
- `references/decision-packet-template.md`: required output structure.
- `references/quality-and-failures.md`: audits, quality gate, and correction protocol.
- `references/bytedance-public-method.md`: bounded public-source case reference.
- `scripts/validate_decision_packet.py`: mechanical Markdown validator.

## Validation

```bash
python3 scripts/validate_decision_packet.py /absolute/path/to/decision-packet.md
```

The validator checks structure and explicit decision conditions. It does not replace professional, statistical, legal, medical, security, or other qualified review.

## Attribution and license

Licensed under [Creative Commons Attribution 4.0 International](LICENSE). You may share and adapt this work, including commercially, but you must give appropriate credit, link to the license, and indicate whether changes were made.

Recommended attribution:

> Based on “Build Products Like ByteDance” by rosehahah, https://github.com/rosehahah/build-products-like-bytedance, licensed under CC BY 4.0. Changes were made.

When no changes were made, replace “Changes were made” with “No changes were made.”

## Privacy

This public package contains no private product case file, analytics export, interview record, API credential, or local Obsidian content. Users should keep their own evidence and decision packets outside this repository unless they intentionally choose to publish them.
