# -*- coding: utf-8 -*-
"""
Mechanical project checker enforcing NaDevLaw rules on any target repository.
Usage:
  python tools/check-project.py <project-dir>
Exit code 0 = clean, 1 = violations found.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import Callable

SKIP_DIRS = {".git", "bin", "obj", "node_modules", ".vs", "packages"}

BANNED_UTF_ICONS = re.compile(r"[↓→↑←✓✔✕✖✗✘⚠ⓘℹ📁📂🔍🗑❌✅⭐🔥]")
DOUBLE_TOOLTIP = re.compile(r"(?=.*\btitle\s*=)(?=.*\bdata-tooltip\s*=)", re.IGNORECASE)
ALERT_TOAST = re.compile(
    r"\b(alert-danger|alert-success|alert-warning|toast-container|snackbar|window\.confirm\s*\(|window\.alert\s*\()",
    re.IGNORECASE,
)
RIBBON_FIXED_COLS = re.compile(
    r"\.(?:na-)?rk-group-items[^}]*repeat\s*\(\s*4\s*,\s*max-content\s*\)",
    re.DOTALL | re.IGNORECASE,
)
EMPTY_CATCH_CS = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}", re.MULTILINE)
EMPTY_EXCEPT_PY = re.compile(r"except\b[^:]*:\s*\n\s*pass\b", re.MULTILINE)
LOCAL_443 = re.compile(r"(localhost|127\.0\.0\.1|0\.0\.0\.0):443\b", re.IGNORECASE)
PUB_TYPE_CS = re.compile(
    r"^\s*public\s+(?:sealed\s+|abstract\s+|static\s+|partial\s+|readonly\s+)*(?:class|record|interface|enum|struct)\s+([A-Za-z_]\w*)",
    re.MULTILINE,
)

GUARDS: list[tuple[tuple[str, ...], Callable[["ProjectContext"], list[str]]]] = []


def guard(*rule_ids: str):
    """Registers a mechanical check function linked to one or more NaDevLaw rule IDs."""
    def register(fn: Callable[["ProjectContext"], list[str]]):
        GUARDS.append((rule_ids, fn))
        return fn
    return register


class ProjectContext:
    """Cached repository file lists shared across all @guard checks."""

    def __init__(self, root: Path):
        self.root = root
        self.csproj = self._collect({".csproj", ".props"})
        self.cs = self._collect({".cs"})
        self.py = self._collect({".py"})
        self.razor = self._collect({".razor", ".html", ".cshtml"})
        self.css = self._collect({".css"})
        self.json = self._collect({".json"})
        self.cmd = self._collect({".cmd", ".bat"})

    def _collect(self, exts: set[str]) -> list[Path]:
        result: list[Path] = []
        for p in sorted(self.root.rglob("*")):
            if not p.is_file():
                continue
            if any(part in SKIP_DIRS for part in p.relative_to(self.root).parts):
                continue
            if p.suffix.lower() in exts:
                result.append(p)
        return result


@guard("STACK-01")
def check_stack_01_net11(ctx: ProjectContext) -> list[str]:
    rx = re.compile(r"<TargetFramework>net(8|9|10)\.0</TargetFramework>", re.IGNORECASE)
    return [
        f"{p.relative_to(ctx.root)}: STACK-01: Новые проекты должны быть на net11.0"
        for p in ctx.csproj
        if rx.search(p.read_text(encoding="utf-8", errors="replace"))
    ]


@guard("STACK-02")
def check_stack_02_no_wasm(ctx: ProjectContext) -> list[str]:
    rx = re.compile(r"Components\.WebAssembly", re.IGNORECASE)
    return [
        f"{p.relative_to(ctx.root)}: STACK-02: Blazor WASM запрещён (только Blazor Server)"
        for p in ctx.csproj
        if rx.search(p.read_text(encoding="utf-8", errors="replace"))
    ]


@guard("STACK-03", "DATA-05")
def check_stack_03_no_ef_core(ctx: ProjectContext) -> list[str]:
    rx = re.compile(r"Microsoft\.EntityFrameworkCore", re.IGNORECASE)
    return [
        f"{p.relative_to(ctx.root)}: STACK-03: EF Core запрещён (используй DevExpress XPO)"
        for p in ctx.csproj
        if rx.search(p.read_text(encoding="utf-8", errors="replace"))
    ]


@guard("QUAL-03")
def check_qual_03_no_nowarn(ctx: ProjectContext) -> list[str]:
    rx = re.compile(r"<NoWarn>", re.IGNORECASE)
    return [
        f"{p.relative_to(ctx.root)}: QUAL-03: <NoWarn> запрещён — чини причину предупреждения"
        for p in ctx.csproj
        if rx.search(p.read_text(encoding="utf-8", errors="replace"))
    ]


@guard("QUAL-01")
def check_qual_01_no_empty_catch(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.cs:
        if EMPTY_CATCH_CS.search(p.read_text(encoding="utf-8", errors="replace")):
            issues.append(f"{p.relative_to(ctx.root)}: QUAL-01 пустой catch{{}}")
    for p in ctx.py:
        if EMPTY_EXCEPT_PY.search(p.read_text(encoding="utf-8", errors="replace")):
            issues.append(f"{p.relative_to(ctx.root)}: QUAL-01 except: pass")
    return issues


@guard("CODE-01")
def check_code_01_one_type_and_size(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.cs:
        txt = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(ctx.root)
        types = sorted(set(PUB_TYPE_CS.findall(txt)))
        if len(types) > 1:
            issues.append(f"{rel}: CODE-01 >1 публичного типа в файле: {types}")
        nlines = len(txt.splitlines())
        if nlines > 500:
            issues.append(f"{rel}: CODE-01 файл >500 строк ({nlines})")
    return issues


@guard("CTRL-04")
def check_ctrl_04_no_utf_icons(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.razor:
        rel = p.relative_to(ctx.root)
        for ln_no, ln in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if BANNED_UTF_ICONS.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-04 UTF-иконка/эмодзи в разметке")
    return issues


@guard("CTRL-05")
def check_ctrl_05_no_double_tooltip(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.razor:
        rel = p.relative_to(ctx.root)
        for ln_no, ln in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if DOUBLE_TOOLTIP.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-05 нативный title рядом с data-tooltip")
    return issues


@guard("CTRL-01")
def check_ctrl_01_no_alert_toast(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.razor:
        rel = p.relative_to(ctx.root)
        for ln_no, ln in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if ALERT_TOAST.search(ln):
                issues.append(f"{rel}:{ln_no}: CTRL-01 запрещённая плашка/toast/confirm")
    return issues


@guard("RIB-02")
def check_rib_02_no_fixed_ribbon_cols(ctx: ProjectContext) -> list[str]:
    return [
        f"{p.relative_to(ctx.root)}: RIB-02 жёсткий repeat(4, max-content) для .na-rk-group-items / .rk-group-items"
        for p in ctx.css
        if RIBBON_FIXED_COLS.search(p.read_text(encoding="utf-8", errors="replace"))
    ]


@guard("OPS-01")
def check_ops_01_no_local_443(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.json:
        if p.name.lower() == "launchsettings.json":
            if LOCAL_443.search(p.read_text(encoding="utf-8", errors="replace")):
                issues.append(f"{p.relative_to(ctx.root)}: OPS-01 локальный порт 443 запрещён")
    return issues


@guard("CODE-03")
def check_code_03_cmd_crlf(ctx: ProjectContext) -> list[str]:
    issues: list[str] = []
    for p in ctx.cmd:
        raw = p.read_bytes()
        if b"\n" in raw and b"\r\n" not in raw:
            issues.append(f"{p.relative_to(ctx.root)}: CODE-03 .cmd/.bat должен быть с CRLF")
    return issues


def main() -> int:
    ap = argparse.ArgumentParser(description="Check a target project against NaDevLaw rules.")
    ap.add_argument("path", nargs="?", default=".")
    args = ap.parse_args()
    root = Path(args.path).resolve()
    ctx = ProjectContext(root)
    issues: list[str] = []
    for _rule_ids, fn in GUARDS:
        issues.extend(fn(ctx))
    if issues:
        print(f"FAIL: {len(issues)} issue(s) found:")
        for it in issues:
            print("  -", it)
        return 1
    print(f"OK: project checks passed for {root} ({len(GUARDS)} guards)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
