#!/usr/bin/env python3
"""Validate structural completeness of a Product Decision Packet.

This validator catches mechanical omissions. It does not validate truth,
statistical correctness, business judgment, or professional review.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "Decision",
    "Scope and stage",
    "Evidence ledger",
    "Problem and opportunity",
    "Strategic and economic fit",
    "Metrics",
    "Experiment plan",
    "Risk and controls",
    "Decision branches",
    "Execution plan",
    "Asset ledger",
    "Confidence and review",
]

DECISIONS = ("ADVANCE", "ITERATE", "PAUSE", "KILL", "ESCALATE")
UNRESOLVED_PATTERNS = [
    r"\[\.\.\.\]",
    r"\[one person\]",
    r"\[YYYY-MM-DD\]",
    r"\[vX\.Y\]",
    r"\bTBD\b",
    r"\bTODO\b",
    r"\bFIXME\b",
    r"待补充",
    r"待定",
]

VAGUE_PHRASES = [
    "视情况而定",
    "根据实际调整",
    "保证专业",
    "持续关注",
    "进一步优化",
    "加强运营",
    "提升体验",
]


def has_heading(text: str, number: int, title: str) -> bool:
    pattern = rf"(?mi)^##\s+{number}[\.、]?\s*{re.escape(title)}\s*$"
    return re.search(pattern, text) is not None


def extract_field(text: str, label: str) -> str | None:
    match = re.search(rf"(?mi)^>\s*{re.escape(label)}:\s*(.+?)\s*$", text)
    return match.group(1).strip() if match else None


def validate(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    if not re.search(r"(?mi)^#\s+Product Decision Packet", text):
        errors.append("Missing '# Product Decision Packet' title.")

    for i, title in enumerate(REQUIRED_SECTIONS, start=1):
        if not has_heading(text, i, title):
            errors.append(f"Missing required section {i}: {title}.")

    decision = extract_field(text, "Decision")
    if not decision or not any(value in decision.upper() for value in DECISIONS):
        errors.append("Header must declare one decision: ADVANCE/ITERATE/PAUSE/KILL/ESCALATE.")

    for label in ("Version", "Decision owner", "Evidence cut-off", "Review trigger", "Current stage", "Confidence"):
        value = extract_field(text, label)
        if not value:
            errors.append(f"Missing header field: {label}.")

    for pattern in UNRESOLVED_PATTERNS:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        if matches:
            errors.append(f"Unresolved placeholder '{pattern}' found {len(matches)} time(s).")

    if not re.search(r"(?i)(success threshold|成功门槛|成功阈值)", text):
        errors.append("Experiment plan lacks an explicit success threshold.")
    if not re.search(r"(?i)(failure threshold|失败门槛|失败阈值)", text):
        errors.append("Experiment plan lacks an explicit failure threshold.")
    if not re.search(r"(?i)(stop rule|停止规则|止损条件)", text):
        errors.append("Experiment plan lacks a stop rule.")
    if not re.search(r"(?i)(what would reverse|reversal condition|反转条件|推翻.*条件)", text):
        errors.append("Packet lacks a decision reversal condition.")

    execution = re.search(
        r"(?ms)^##\s+10[\.、]?\s*Execution plan\s*$.*?(?=^##\s+11[\.、]?)",
        text,
    )
    if execution:
        action_rows = [
            line
            for line in execution.group(0).splitlines()
            if re.match(r"^\|\s*[123]\s*\|", line)
        ]
        if not action_rows:
            errors.append("Execution plan must contain at least one numbered action row.")
        if len(action_rows) > 3:
            errors.append("Execution plan contains more than three first-cycle actions.")

    if "**/20**" in text or re.search(r"\|\s*\*\*/20\*\*", text):
        errors.append("Quality score total is unresolved.")

    for phrase in VAGUE_PHRASES:
        count = text.count(phrase)
        if count:
            warnings.append(f"Vague phrase '{phrase}' appears {count} time(s); replace with an observable condition.")

    evidence_rows = len(re.findall(r"(?m)^\|\s*C\d+\s*\|", text))
    if evidence_rows == 0:
        warnings.append("No evidence-ledger rows using claim IDs such as C1 were detected.")

    return {
        "file": str(path),
        "valid": not errors,
        "errors": errors,
        "warnings": warnings,
        "note": "Mechanical validation only; human review is still required.",
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_decision_packet.py /absolute/path/to/packet.md", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(json.dumps({"valid": False, "errors": [f"File not found: {path}"]}, ensure_ascii=False))
        return 2

    result = validate(path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
