#!/usr/bin/env python3
"""Minimal manager and validator for AI-first MEMORY.md files.

Pure Python 3 standard library. Enforces atomic one-line entries keyed by
[scope/key], exact replacement (no contradicting duplicates), hard line budget,
and live VERIFY path checks to prevent stale memory rot.

Exit codes:
  0  OK
  1  Validation errors found by `check`
  2  CLI usage error
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VALID_TYPES = {"TRAP", "FACT", "DECISION"}
MAX_LINES = 120
WARN_LINES = 80
KEY_RE = re.compile(r"^[a-z0-9][a-z0-9_.\-]*(?:/[a-z0-9][a-z0-9_.\-]*)*$")
ENTRY_RE = re.compile(
    r"^-\s+(?P<type>TRAP|FACT|DECISION)\s+\[(?P<key>[^\]]+)\]\s+"
    r"DO:\s+(?P<do>.+?)\.\s+"
    r"NOT:\s+(?P<not>.+?)\.\s+"
    r"WHY:\s+(?P<why>.+?)\.\s+"
    r"VERIFY:\s+(?P<verify>\S.*)$"
)

HEADER = """# MEMORY

> AI-first project failure memory. One atomic line per fact. No prose, no duplicates.
> Ground-truth rule: if an entry contradicts current code or tests, trust the code/tests and update or remove the entry.
> Format: `- TYPE [scope/key] DO: <truth>. NOT: <wrong assumption>. WHY: <cause>. VERIFY: <path-or-cmd>`
> Types: `TRAP` (failed before) | `FACT` (non-obvious behavior) | `DECISION` (settled rule)

## Entries
"""


def _clean_clause(text: str) -> str:
    return " ".join(text.strip().rstrip(".").split())


def format_entry(etype: str, key: str, do: str, not_: str, why: str, verify: str) -> str:
    etype = etype.upper().strip()
    key = key.strip().lower()
    if etype not in VALID_TYPES:
        raise ValueError(f"invalid type '{etype}'; must be one of {sorted(VALID_TYPES)}")
    if not KEY_RE.match(key):
        raise ValueError(f"invalid key '{key}'; use lowercase slash-separated tokens like 'ui/badge-clicks'")
    parts = {
        "do": _clean_clause(do),
        "not": _clean_clause(not_),
        "why": _clean_clause(why),
        "verify": " ".join(verify.strip().split()),
    }
    for name, val in parts.items():
        if not val:
            raise ValueError(f"--{name} must not be empty")
    return f"- {etype} [{key}] DO: {parts['do']}. NOT: {parts['not']}. WHY: {parts['why']}. VERIFY: {parts['verify']}"


def parse_file(path: Path) -> tuple[list[str], list[tuple[int, str, str | None]]]:
    """Return raw lines and list of (line_no, raw_line, key_or_none) under '## Entries'."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    entries: list[tuple[int, str, str | None]] = []
    in_entries = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped == "## Entries":
            in_entries = True
            continue
        if in_entries and stripped.startswith("## "):
            in_entries = False
            continue
        if in_entries and stripped:
            m = ENTRY_RE.match(stripped)
            key = m.group("key").strip().lower() if m else None
            entries.append((idx, stripped, key))
    return lines, entries


def cmd_init(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if path.exists() and not args.force:
        print(f"exists: {path} (use --force to overwrite)", file=sys.stderr)
        return 2
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEADER, encoding="utf-8")
    print(f"initialized: {path}")
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(HEADER, encoding="utf-8")
    try:
        new_line = format_entry(args.type, args.key, args.do_text, args.not_text, args.why, args.verify)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    target_key = args.key.strip().lower()
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    out: list[str] = []
    replaced = False
    in_entries = False
    inserted = False

    for line in lines:
        stripped = line.strip()
        if stripped == "## Entries":
            in_entries = True
            out.append(line)
            continue
        if in_entries and stripped.startswith("## "):
            if not replaced and not inserted:
                out.append(new_line)
                inserted = True
            in_entries = False
            out.append(line)
            continue
        if in_entries:
            m = ENTRY_RE.match(stripped)
            if m and m.group("key").strip().lower() == target_key:
                if not replaced:
                    out.append(new_line)
                    replaced = True
                continue
        out.append(line)

    if not replaced and not inserted:
        if "## Entries" not in [l.strip() for l in lines]:
            if out and out[-1].strip():
                out.append("")
            out.append("## Entries")
        out.append(new_line)

    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    action = "updated" if replaced else "added"
    print(f"{action}: [{target_key}] in {path}")
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2
    target_key = args.key.strip().lower()
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    out: list[str] = []
    removed = 0
    for line in lines:
        m = ENTRY_RE.match(line.strip())
        if m and m.group("key").strip().lower() == target_key:
            removed += 1
            continue
        out.append(line)
    if removed == 0:
        print(f"not found: [{target_key}] in {path}")
        return 0
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"removed {removed}: [{target_key}] from {path}")
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2
    _, entries = parse_file(path)
    needle = (args.prefix or "").strip().lower()
    matches = [raw for _, raw, key in entries if not needle or (key and needle in key) or needle in raw.lower()]
    if not matches:
        print("NO_MATCH")
        return 0
    for line in matches:
        print(line)
    return 0


def _looks_like_path(token: str) -> bool:
    if " " in token or token.startswith(("http://", "https://")):
        return False
    return "/" in token or "." in token


def cmd_check(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2
    base_dir = Path(args.root).resolve() if args.root else path.resolve().parent
    lines, entries = parse_file(path)

    errors: list[str] = []
    warns: list[str] = []

    if len(lines) > MAX_LINES:
        errors.append(f"line-budget: {len(lines)} lines exceeds hard max {MAX_LINES} — prune obsolete entries.")
    elif len(lines) > WARN_LINES:
        warns.append(f"line-budget: {len(lines)} lines exceeds target {WARN_LINES} — consider pruning.")

    has_guard = any("contradicts current code or tests" in l.lower() for l in lines[:10])
    if not has_guard:
        warns.append("missing-guard: header lacks the ground-truth rule (trust code/tests over stale memory).")

    seen_keys: dict[str, int] = {}
    for line_no, raw, key in entries:
        m = ENTRY_RE.match(raw)
        if not m:
            errors.append(f"{path}:{line_no}: malformed entry — use '- TYPE [scope/key] DO: ... NOT: ... WHY: ... VERIFY: ...'")
            continue
        assert key is not None
        if not KEY_RE.match(key):
            errors.append(f"{path}:{line_no}: invalid key '[{key}]' — use lowercase slash-separated tokens.")
        if key in seen_keys:
            errors.append(f"{path}:{line_no}: duplicate key '[{key}]' (first on line {seen_keys[key]}) — use 'set' to overwrite.")
        else:
            seen_keys[key] = line_no
        if len(raw) > 260:
            warns.append(f"{path}:{line_no}: verbose entry ({len(raw)} chars) — trim to terse factual English.")
        verify_val = m.group("verify").strip()
        first_tok = verify_val.split()[0].rstrip(".,;")
        if _looks_like_path(first_tok):
            candidate = base_dir / first_tok
            if not candidate.exists():
                warns.append(f"{path}:{line_no}: stale VERIFY path '{first_tok}' not found under {base_dir} — check/prune.")

    for e in errors:
        print(f"[ERROR] {e}")
    for w in warns:
        print(f"[WARN] {w}")

    verdict = "FAIL" if errors else ("WARNINGS_ONLY" if warns else "CLEAN")
    print(f"\nVERDICT: {verdict} — {len(errors)} error(s), {len(warns)} warning(s), {len(entries)} entr(y/ies), {len(lines)} line(s).")
    return 1 if errors else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Manage and validate compact AI-first MEMORY.md files.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Create a blank MEMORY.md with contract header.")
    p_init.add_argument("file", nargs="?", default="MEMORY.md")
    p_init.add_argument("--force", action="store_true")
    p_init.set_defaults(func=cmd_init)

    p_set = sub.add_parser("set", help="Add or atomically replace an entry by [scope/key].")
    p_set.add_argument("file")
    p_set.add_argument("--type", required=True, choices=["TRAP", "FACT", "DECISION", "trap", "fact", "decision"])
    p_set.add_argument("--key", required=True)
    p_set.add_argument("--do", dest="do_text", required=True)
    p_set.add_argument("--not", dest="not_text", required=True)
    p_set.add_argument("--why", required=True)
    p_set.add_argument("--verify", required=True)
    p_set.set_defaults(func=cmd_set)

    p_rm = sub.add_parser("remove", help="Remove an entry by [scope/key].")
    p_rm.add_argument("file")
    p_rm.add_argument("--key", required=True)
    p_rm.set_defaults(func=cmd_remove)

    p_get = sub.add_parser("get", help="Lookup entries matching a key/text substring.")
    p_get.add_argument("file")
    p_get.add_argument("prefix", nargs="?", default="")
    p_get.set_defaults(func=cmd_get)

    p_chk = sub.add_parser("check", help="Validate format, key uniqueness, line budget, and VERIFY paths.")
    p_chk.add_argument("file")
    p_chk.add_argument("--root", help="Base directory for resolving VERIFY file paths (defaults to MEMORY.md parent).")
    p_chk.set_defaults(func=cmd_check)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
