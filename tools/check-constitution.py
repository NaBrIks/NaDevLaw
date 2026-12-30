# -*- coding: utf-8 -*-
"""
Self-checker for the NaDevLaw universal engineering constitution.
Usage:
  python tools/check-constitution.py [repo-dir]
Exit code 0 = clean, 1 = violations found.
"""

import argparse
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "bin",
    "obj",
    "node_modules",
    ".vs",
    "09_Automatable_Guards",
    "tools",
}

AUDIT_TAG_LEAK = re.compile(r"\[Freq:\s*\d", re.IGNORECASE)
CONSTITUTION_LEAK = re.compile(
    r"(kombinat|tfs2012|VM-CISIIS|PC-UOIT|SM-S928|R5CX20|LocalPortal|TruckMonitor|"
    r"ComfyUI|GitKOE|LocalProject|Proect|\bkoe\b|KOE73|scan-ribbon|TechnicalShell|"
    r"RibbonKit|IdeaBox|Fabrica|Rudnik|ContextHub|[CD]:\\)",
    re.IGNORECASE,
)
RULE_HEADER = re.compile(r"^###\s+([A-Z]+-\d+):", re.MULTILINE)
GUARD_DECORATOR = re.compile(r"^\s*@guard\(([^)]*)\)", re.MULTILINE)
QUOTED_RULE_ID = re.compile(r'["\']([A-Z]+-\d+)["\']')


def check_constitution(root: Path) -> list[str]:
    issues: list[str] = []
    known_ids: set[str] = set()

    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if AUDIT_TAG_LEAK.search(text):
            issues.append(f"[AUDIT_TAG_LEAK] {rel}: constitution must not contain [Freq: ...] tags")
        for ln_no, ln in enumerate(text.splitlines(), 1):
            leak = CONSTITUTION_LEAK.search(ln)
            if leak:
                issues.append(f"[CONSTITUTION_LEAK] {rel}:{ln_no}: '{leak.group(0)}'")
        if rel.name == "README.md" or rel.name == "AGENTS.md":
            continue
        lines = text.splitlines()
        if len(lines) > 150:
            issues.append(f"[LINE_LIMIT] {rel}: {len(lines)} lines (> 150)")
        if rel.name == "00_CORE_INVARIANTS.md":
            invs = re.findall(r"^###\s+INV-\d+", text, flags=re.MULTILINE)
            if not (15 <= len(invs) <= 20):
                issues.append(f"[CORE_COUNT] {rel}: {len(invs)} invariants (expected 15..20)")
        headers = list(RULE_HEADER.finditer(text))
        for i, m in enumerate(headers):
            rule_id = m.group(1)
            known_ids.add(rule_id)
            start = m.start()
            end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
            block = text[start:end]
            if "НЕЛЬЗЯ" not in block or "НАДО" not in block:
                issues.append(f"[FORMAT] {rel} {rule_id}: missing НЕЛЬЗЯ / НАДО pair")

    # Verify every @guard("ID") in tools/check-project.py points to an existing rule
    checker_path = root / "tools" / "check-project.py"
    if checker_path.is_file():
        py_text = checker_path.read_text(encoding="utf-8", errors="replace")
        for gm in GUARD_DECORATOR.finditer(py_text):
            for rid in QUOTED_RULE_ID.findall(gm.group(1)):
                if rid not in known_ids:
                    issues.append(f"[GUARD_SYNC] tools/check-project.py: @guard(\"{rid}\") not found in any .md rule")

    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the NaDevLaw constitution repository.")
    ap.add_argument("path", nargs="?", default=".")
    args = ap.parse_args()
    root = Path(args.path).resolve()
    issues = check_constitution(root)
    if issues:
        print(f"FAIL: {len(issues)} issue(s) found:")
        for it in issues:
            print("  -", it)
        return 1
    print(f"OK: constitution checks passed for {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
