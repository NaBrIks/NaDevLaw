# -*- coding: utf-8 -*-
"""
Mechanical standards checker for engineering-standards repo and target projects.
Usage:
  python check-standards.py --mode standards <path>
  python check-standards.py --mode project <path>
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
}

BANNED_UTF_ICONS = re.compile(r"[↓→↑←✓✔✕✖✗✘⚠ⓘℹ📁📂🔍🗑❌✅⭐🔥]")
DOUBLE_TOOLTIP = re.compile(r'(?=.*\btitle\s*=)(?=.*\bdata-tooltip\s*=)', re.IGNORECASE)
ALERT_TOAST = re.compile(r'\b(alert-danger|alert-success|alert-warning|toast-container|snackbar|window\.confirm\s*\(|window\.alert\s*\()', re.IGNORECASE)
RIBBON_FIXED_COLS = re.compile(r"\.(?:na-)?rk-group-items[^}]*repeat\s*\(\s*4\s*,\s*max-content\s*\)", re.DOTALL | re.IGNORECASE)
EMPTY_CATCH_CS = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}", re.MULTILINE)
EMPTY_EXCEPT_PY = re.compile(r"except\b[^:]*:\s*\n\s*pass\b", re.MULTILINE)
LOCAL_443 = re.compile(r"(localhost|127\.0\.0\.1|0\.0\.0\.0):443\b", re.IGNORECASE)
BANNED_CSPROJ = [
    (re.compile(r"Microsoft\.EntityFrameworkCore", re.IGNORECASE), "STACK-03: EF Core запрещён (используй DevExpress XPO)"),
    (re.compile(r"Components\.WebAssembly", re.IGNORECASE), "STACK-02: Blazor WASM запрещён (только Blazor Server)"),
    (re.compile(r"<NoWarn>", re.IGNORECASE), "QUAL-03: <NoWarn> запрещён — чини причину предупреждения"),
    (re.compile(r"<TargetFramework>net(8|9|10)\.0</TargetFramework>", re.IGNORECASE), "STACK-01: Новые проекты должны быть на net11.0"),
]
PUB_TYPE_CS = re.compile(r"^\s*public\s+(?:sealed\s+|abstract\s+|static\s+|partial\s+|readonly\s+)*(?:class|record|interface|enum|struct)\s+([A-Za-z_]\w*)", re.MULTILINE)
AUDIT_TAG_LEAK = re.compile(r"\[Freq:\s*\d", re.IGNORECASE)
CONSTITUTION_LEAK = re.compile(
    r"(kombinat|tfs2012|VM-CISIIS|PC-UOIT|SM-S928|R5CX20|LocalPortal|TruckMonitor|"
    r"ComfyUI|GitKOE|LocalProject|Proect|\bkoe\b|KOE73|scan-ribbon|TechnicalShell|"
    r"RibbonKit|IdeaBox|Fabrica|Rudnik|ContextHub|[CD]:\\)",
    re.IGNORECASE,
)


def iter_files(root: Path, exts: set[str], skip_dirs: set[str]):
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in skip_dirs for part in p.relative_to(root).parts):
            continue
        if p.suffix.lower() in exts:
            yield p


def check_standards(root: Path) -> list[str]:
    issues = []
    # Check universal constitution files (no audit tags, no machine/corporate/private leaks)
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
        # Every ### RULE-XX block must contain НЕЛЬЗЯ / НАДО
        headers = list(re.finditer(r"^###\s+([A-Z]+-\d+):", text, flags=re.MULTILINE))
        for i, m in enumerate(headers):
            start = m.start()
            end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
            block = text[start:end]
            if "НЕЛЬЗЯ" not in block or "НАДО" not in block:
                issues.append(f"[FORMAT] {rel} {m.group(1)}: missing НЕЛЬЗЯ / НАДО pair")
    return issues


def check_project(root: Path) -> list[str]:
    issues = []
    skip = {".git", "bin", "obj", "node_modules", ".vs", "packages"}
    for p in iter_files(root, {".csproj", ".props"}, skip):
        txt = p.read_text(encoding="utf-8", errors="replace")
        for rx, msg in BANNED_CSPROJ:
            if rx.search(txt):
                issues.append(f"{p.relative_to(root)}: {msg}")
    for p in iter_files(root, {".cs"}, skip):
        txt = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(root)
        if EMPTY_CATCH_CS.search(txt):
            issues.append(f"{rel}: QUAL-01 пустой catch{{}}")
        types = sorted(set(PUB_TYPE_CS.findall(txt)))
        if len(types) > 1:
            issues.append(f"{rel}: CODE-01 >1 публичного типа в файле: {types}")
        nlines = len(txt.splitlines())
        if nlines > 500:
            issues.append(f"{rel}: CODE-01 файл >500 строк ({nlines})")
    for p in iter_files(root, {".py"}, skip):
        txt = p.read_text(encoding="utf-8", errors="replace")
        if EMPTY_EXCEPT_PY.search(txt):
            issues.append(f"{p.relative_to(root)}: QUAL-01 except: pass")
    for p in iter_files(root, {".razor", ".html", ".cshtml"}, skip):
        txt = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(root)
        for ln_no, ln in enumerate(txt.splitlines(), 1):
            if BANNED_UTF_ICONS.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-04 UTF-иконка/эмодзи в разметке")
            if DOUBLE_TOOLTIP.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-05 нативный title рядом с data-tooltip")
            if ALERT_TOAST.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-01 запрещённая плашка/toast/confirm")
    for p in iter_files(root, {".css"}, skip):
        txt = p.read_text(encoding="utf-8", errors="replace")
        if RIBBON_FIXED_COLS.search(txt):
            issues.append(f"{p.relative_to(root)}: RIB-02 жёсткий repeat(4, max-content) для .na-rk-group-items / .rk-group-items")
    for p in iter_files(root, {".json"}, skip):
        if p.name.lower() == "launchsettings.json":
            txt = p.read_text(encoding="utf-8", errors="replace")
            if LOCAL_443.search(txt):
                issues.append(f"{p.relative_to(root)}: OPS-01 локальный порт 443 запрещён")
    for p in iter_files(root, {".cmd", ".bat"}, skip):
        raw = p.read_bytes()
        if b"\n" in raw and b"\r\n" not in raw:
            issues.append(f"{p.relative_to(root)}: CODE-03 .cmd/.bat должен быть с CRLF")
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["standards", "project"], default="standards")
    ap.add_argument("path", nargs="?", default=".")
    args = ap.parse_args()
    root = Path(args.path).resolve()
    issues = check_standards(root) if args.mode == "standards" else check_project(root)
    if issues:
        print(f"FAIL: {len(issues)} issue(s) found:")
        for it in issues:
            print("  -", it)
        return 1
    print(f"OK: {args.mode} checks passed for {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
