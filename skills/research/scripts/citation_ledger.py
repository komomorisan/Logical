#!/usr/bin/env python3
"""Deterministic, zero-dependency citation ledger for research agents.

Assigns monotonic script-owned [n] IDs, canonicalizes URLs/DOIs, collapses
shared origins into families, tracks honest read_state values, merges isolated
worker ledgers without ID collisions, redacts secrets/local paths, renders the
Sources block deterministically, and verifies citations inside Markdown drafts.

Python 3.9+ standard library only. Zero network calls. Idempotent writes.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

SCHEMA_VERSION = 1
DEFAULT_LEDGER = ".research/sources.json"

READ_STATES = ("discovered", "partial", "retrieved", "unavailable")
READ_STATE_RANK = {
    "unavailable": 0,
    "discovered": 1,
    "partial": 2,
    "retrieved": 3,
}

SOURCE_TIERS = (
    "primary",
    "official-tracker",
    "secondary",
    "tertiary",
    "aggregator",
    "ai-synthesis",
    "vendor-claim",
    "unknown",
)
NON_PROOF_TIERS = {"ai-synthesis", "aggregator", "vendor-claim"}

TRACKING_QUERY_PARAMS = {
    "fbclid",
    "gclid",
    "gbraid",
    "wbraid",
    "dclid",
    "msclkid",
    "mc_cid",
    "mc_eid",
    "igshid",
    "yclid",
    "twclid",
    "_hsenc",
    "_hsmi",
    "mkt_tok",
    "ref_src",
    "ref_url",
    "spm",
    "si",
}

SENSITIVE_QUERY_KEYS = {
    "api_key",
    "apikey",
    "key",
    "token",
    "access_token",
    "refresh_token",
    "id_token",
    "auth",
    "auth_token",
    "authorization",
    "secret",
    "client_secret",
    "password",
    "passwd",
    "pwd",
    "sig",
    "signature",
    "session",
    "session_id",
    "sessionid",
    "code",
    "email",
    "jwt",
    "bearer",
    "credential",
}

SECRET_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"\bsk-(?:proj-|ant-|live-|test-)?[A-Za-z0-9_-]{16,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\btvly-[A-Za-z0-9_-]{16,}\b"),
    re.compile(r"\bfc-[A-Za-z0-9]{16,}\b"),
    re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{16,}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b"),
)

LOCAL_PATH_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"/Users/[A-Za-z0-9._-]+(?:/[^\s)\]>\"'`]*)?"),
    re.compile(r"/home/[A-Za-z0-9._-]+(?:/[^\s)\]>\"'`]*)?"),
    re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+(?:\\[^\s)\]>\"'`]*)?"),
)

DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>\]\)]+)", re.IGNORECASE)
FENCED_CODE_RE = re.compile(r"(```.*?```|~~~.*?~~~)", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
BRACKET_GROUP_RE = re.compile(r"\[([0-9]+(?:\s*,\s*[0-9]+)*)\](?!\()")
WORKER_CITE_RE = re.compile(r"\[w:([A-Za-z0-9._-]+):([0-9]+)\]")
YEAR_MIN, YEAR_MAX = 1900, 2099


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def redact_text(value: str) -> Tuple[str, bool]:
    changed = False
    out = value
    for pat in SECRET_PATTERNS:
        new_out, n = pat.subn("[REDACTED_SECRET]", out)
        if n:
            changed = True
            out = new_out
    for pat in LOCAL_PATH_PATTERNS:
        new_out, n = pat.subn("[REDACTED_PATH]", out)
        if n:
            changed = True
            out = new_out
    return out, changed


def normalize_doi(raw: Optional[str], url: str = "") -> Optional[str]:
    candidate = raw or ""
    if not candidate and "doi.org/" in url.lower():
        candidate = url
    match = DOI_RE.search(candidate)
    if not match:
        return None
    doi = match.group(1).rstrip(".,;:")
    return doi.lower()


def _is_sensitive_param(name: str) -> bool:
    low = name.lower()
    if low in SENSITIVE_QUERY_KEYS:
        return True
    if low.startswith("x-amz-") or low.startswith("x-goog-"):
        return True
    return any(tok in low for tok in ("token", "secret", "apikey", "api_key", "passwd", "password"))


def canonicalize_url(raw_url: str) -> Tuple[str, str, bool]:
    """Return (canonical_url, host_key, redacted)."""
    raw = raw_url.strip()
    parts = urlsplit(raw)
    if parts.scheme.lower() not in ("http", "https") or not parts.netloc:
        raise ValueError("URL must start with http:// or https:// and include a host")

    redacted = False
    scheme = parts.scheme.lower()
    host = (parts.hostname or "").lower()
    if parts.username is not None or parts.password is not None:
        redacted = True

    port = parts.port
    default_port = (scheme == "http" and port == 80) or (scheme == "https" and port == 443)
    if ":" in host and not host.startswith("["):
        netloc = "[" + host + "]"
    else:
        netloc = host
    if port and not default_port:
        netloc = netloc + ":" + str(port)

    path = re.sub(r"/{2,}", "/", parts.path or "/")
    if len(path) > 1 and path.endswith("/"):
        path = path.rstrip("/")

    kept_params: List[Tuple[str, str]] = []
    for k, v in parse_qsl(parts.query, keep_blank_values=True):
        kl = k.lower()
        if kl.startswith("utm_") or kl in TRACKING_QUERY_PARAMS:
            continue
        if _is_sensitive_param(kl):
            redacted = True
            kept_params.append((k, "REDACTED"))
            continue
        v_clean, v_redacted = redact_text(v)
        if v_redacted:
            redacted = True
        kept_params.append((k, v_clean))

    kept_params.sort(key=lambda kv: (kv[0].lower(), kv[1]))
    query = urlencode(kept_params, doseq=True)
    canon = urlunsplit((scheme, netloc, path, query, ""))
    host_key = host[4:] if host.startswith("www.") else host
    return canon, host_key, redacted


def default_ledger_data() -> Dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "next_id": 1,
        "sources": [],
    }


def resolve_ledger_path(ledger_arg: str, worker: Optional[str]) -> Path:
    base = Path(ledger_arg)
    if worker:
        safe = re.sub(r"[^A-Za-z0-9._-]", "_", worker)
        return base.parent / "workers" / (safe + ".json")
    return base


def load_ledger(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return default_ledger_data()
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or "sources" not in data:
        raise ValueError("Invalid ledger JSON at " + str(path))
    data.setdefault("schema_version", SCHEMA_VERSION)
    max_id = max((int(s.get("id", 0)) for s in data["sources"]), default=0)
    data["next_id"] = max(int(data.get("next_id", 1)), max_id + 1)
    return data


def save_ledger(path: Path, data: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".ledger-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def find_existing(
    data: Dict[str, Any], canon_url: str, doi: Optional[str]
) -> Optional[Dict[str, Any]]:
    for src in data["sources"]:
        if src.get("url") == canon_url:
            return src
        if doi and src.get("doi") == doi:
            return src
    return None


def _valid_date(raw: Optional[str]) -> str:
    if not raw or raw.lower() == "unknown":
        return "unknown"
    text = raw.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return text
    if re.fullmatch(r"\d{4}-\d{2}", text) or re.fullmatch(r"\d{4}", text):
        return text
    raise ValueError("Date must be YYYY-MM-DD, YYYY-MM, YYYY, or 'unknown'")


def add_source(
    data: Dict[str, Any],
    url: str,
    title: str = "",
    tier: str = "unknown",
    read_state: str = "discovered",
    published_date: str = "unknown",
    doi: Optional[str] = None,
    origin: Optional[str] = None,
    note: str = "",
    force_state: bool = False,
) -> Tuple[Dict[str, Any], bool]:
    canon_url, host_key, url_redacted = canonicalize_url(url)
    norm_doi = normalize_doi(doi, canon_url)
    clean_title, t_redacted = redact_text(title.strip())
    clean_note, n_redacted = redact_text(note.strip())
    date_val = _valid_date(published_date)
    any_redacted = url_redacted or t_redacted or n_redacted

    existing = find_existing(data, canon_url, norm_doi)
    if existing is not None:
        if clean_title and not existing.get("title"):
            existing["title"] = clean_title
        if tier != "unknown" and existing.get("source_tier", "unknown") == "unknown":
            existing["source_tier"] = tier
        if date_val != "unknown" and existing.get("published_date", "unknown") == "unknown":
            existing["published_date"] = date_val
        if norm_doi and not existing.get("doi"):
            existing["doi"] = norm_doi
        if origin:
            existing["origin_key"] = origin.strip().lower()
        if clean_note:
            prev_note = existing.get("note", "")
            if clean_note not in prev_note:
                existing["note"] = (prev_note + "; " + clean_note).strip("; ")
        cur_state = existing.get("read_state", "discovered")
        if force_state or READ_STATE_RANK[read_state] > READ_STATE_RANK.get(cur_state, 0):
            existing["read_state"] = read_state
        if any_redacted:
            existing["redacted"] = True
        return existing, True

    origin_key = (
        origin.strip().lower()
        if origin
        else ("doi:" + norm_doi if norm_doi else "host:" + host_key)
    )
    entry: Dict[str, Any] = {
        "id": int(data["next_id"]),
        "url": canon_url,
        "host": host_key,
        "doi": norm_doi,
        "origin_key": origin_key,
        "title": clean_title,
        "source_tier": tier,
        "read_state": read_state,
        "published_date": date_val,
        "accessed_at": utc_now(),
        "note": clean_note,
        "redacted": any_redacted,
    }
    data["next_id"] = int(data["next_id"]) + 1
    data["sources"].append(entry)
    return entry, False


def _by_id(data: Dict[str, Any], source_id: int) -> Dict[str, Any]:
    for src in data["sources"]:
        if int(src["id"]) == source_id:
            return src
    raise ValueError("Unknown source id: " + str(source_id))


def _strip_code(text: str) -> str:
    no_fenced = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", no_fenced)


def _is_probable_year_only(nums: List[int]) -> bool:
    return len(nums) == 1 and YEAR_MIN <= nums[0] <= YEAR_MAX


def extract_cited_ids(text: str, known_max: int) -> List[int]:
    cleaned = _strip_code(text)
    found: List[int] = []
    seen: Set[int] = set()
    for match in BRACKET_GROUP_RE.finditer(cleaned):
        nums = [int(tok.strip()) for tok in match.group(1).split(",") if tok.strip()]
        if _is_probable_year_only(nums) and nums[0] > known_max:
            continue
        for num in nums:
            if num not in seen:
                seen.add(num)
                found.append(num)
    return sorted(found)


def rewrite_worker_citations(
    text: str, worker_name: str, id_map: Dict[int, int], rewrite_bare: bool
) -> str:
    """Single-pass citation remapping so [1]->[2] never chains into [3]."""
    tagged_pat = re.compile(r"\[w:" + re.escape(worker_name) + r":([0-9]+)\]")

    def repl_tagged(m: re.Match[str]) -> str:
        old_id = int(m.group(1))
        return "[" + str(id_map.get(old_id, old_id)) + "]"

    out = tagged_pat.sub(repl_tagged, text)
    if not rewrite_bare:
        return out

    # Split out fenced code so code samples stay untouched.
    chunks = FENCED_CODE_RE.split(out)
    for idx in range(0, len(chunks), 2):
        def repl_bare(m: re.Match[str]) -> str:
            nums = [int(tok.strip()) for tok in m.group(1).split(",") if tok.strip()]
            if _is_probable_year_only(nums) and nums[0] not in id_map:
                return m.group(0)
            mapped = [str(id_map.get(n, n)) for n in nums]
            return "[" + ", ".join(mapped) + "]"

        chunks[idx] = BRACKET_GROUP_RE.sub(repl_bare, chunks[idx])
    return "".join(chunks)


def _format_source_line(src: Dict[str, Any]) -> str:
    title, _ = redact_text(src.get("title") or src["host"])
    url = src["url"]
    date = src.get("published_date") or "unknown"
    tier = src.get("source_tier") or "unknown"
    state = src.get("read_state") or "discovered"
    note, _ = redact_text(src.get("note") or "")
    badges = [tier, state]
    if date != "unknown":
        badges.insert(0, date)
    meta = " · ".join(badges)
    line = f"- [{src['id']}] [{title}]({url}) — {meta}"
    if note:
        line += f" ({note})"
    return line


def _scan_leaks(text: str) -> List[str]:
    issues: List[str] = []
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            issues.append("possible_secret_token")
            break
    for pat in LOCAL_PATH_PATTERNS:
        if pat.search(text):
            issues.append("local_home_path")
            break
    return issues


def cmd_init(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    if path.exists() and not args.force:
        data = load_ledger(path)
        print(json.dumps({"status": "exists", "ledger": str(path), "count": len(data["sources"])}))
        return 0
    data = default_ledger_data()
    save_ledger(path, data)
    print(json.dumps({"status": "initialized", "ledger": str(path)}))
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    try:
        entry, deduped = add_source(
            data,
            url=args.url,
            title=args.title or "",
            tier=args.tier,
            read_state=args.read_state,
            published_date=args.date or "unknown",
            doi=args.doi,
            origin=args.origin,
            note=args.note or "",
            force_state=args.force_state,
        )
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    save_ledger(path, data)
    payload = {
        "id": entry["id"],
        "cite": f"[{entry['id']}]",
        "worker_cite": f"[w:{args.worker}:{entry['id']}]" if args.worker else None,
        "url": entry["url"],
        "origin_key": entry["origin_key"],
        "source_tier": entry["source_tier"],
        "read_state": entry["read_state"],
        "deduplicated": deduped,
        "redacted": entry["redacted"],
    }
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def cmd_set_read(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    try:
        src = _by_id(data, args.id)
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    src["read_state"] = args.state
    if args.note:
        clean_note, n_redacted = redact_text(args.note.strip())
        src["note"] = clean_note
        if n_redacted:
            src["redacted"] = True
    save_ledger(path, data)
    print(json.dumps({"id": src["id"], "read_state": src["read_state"], "note": src["note"]}))
    return 0


def cmd_group(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    try:
        target = _by_id(data, args.id)
        if args.same_as is not None:
            ref = _by_id(data, args.same_as)
            target["origin_key"] = ref["origin_key"]
        elif args.origin:
            target["origin_key"] = args.origin.strip().lower()
        else:
            raise ValueError("Provide either --same-as ID or --origin KEY")
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    save_ledger(path, data)
    print(json.dumps({"id": target["id"], "origin_key": target["origin_key"]}))
    return 0


def cmd_merge(args: argparse.Namespace) -> int:
    main_path = Path(args.ledger)
    worker_path = Path(args.worker_ledger)
    if not worker_path.exists():
        print(json.dumps({"error": "Worker ledger not found: " + str(worker_path)}), file=sys.stderr)
        return 2
    main_data = load_ledger(main_path)
    worker_data = load_ledger(worker_path)
    worker_name = args.worker_name or worker_path.stem

    id_map: Dict[int, int] = {}
    added = 0
    deduped = 0
    for wsrc in worker_data["sources"]:
        merged, was_dup = add_source(
            main_data,
            url=wsrc["url"],
            title=wsrc.get("title", ""),
            tier=wsrc.get("source_tier", "unknown"),
            read_state=wsrc.get("read_state", "discovered"),
            published_date=wsrc.get("published_date", "unknown"),
            doi=wsrc.get("doi"),
            origin=wsrc.get("origin_key"),
            note=wsrc.get("note", ""),
        )
        id_map[int(wsrc["id"])] = int(merged["id"])
        if was_dup:
            deduped += 1
        else:
            added += 1

    save_ledger(main_path, main_data)
    result: Dict[str, Any] = {
        "worker": worker_name,
        "added": added,
        "deduplicated": deduped,
        "id_map": {str(k): v for k, v in sorted(id_map.items())},
    }
    if args.rewrite_draft:
        draft_path = Path(args.rewrite_draft)
        draft_text = draft_path.read_text(encoding="utf-8")
        rewritten = rewrite_worker_citations(
            draft_text, worker_name, id_map, rewrite_bare=args.rewrite_bare
        )
        out_path = Path(args.out) if args.out else draft_path
        out_path.write_text(rewritten, encoding="utf-8")
        result["rewritten_draft"] = str(out_path)

    print(json.dumps(result, ensure_ascii=False))
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    items = data["sources"]
    if args.tier:
        items = [s for s in items if s.get("source_tier") == args.tier]
    if args.read_state:
        items = [s for s in items if s.get("read_state") == args.read_state]
    if args.origin:
        items = [s for s in items if s.get("origin_key") == args.origin.lower()]
    if args.format == "md":
        for src in items:
            print(_format_source_line(src))
    else:
        print(json.dumps({"count": len(items), "sources": items}, indent=2, ensure_ascii=False))
    return 0


def cmd_render(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    items = list(data["sources"])
    if args.cited_in:
        report_text = Path(args.cited_in).read_text(encoding="utf-8")
        known_max = max((int(s["id"]) for s in items), default=0)
        cited = set(extract_cited_ids(report_text, known_max))
        if not args.include_all:
            items = [s for s in items if int(s["id"]) in cited]
    if args.hide_unavailable:
        items = [s for s in items if s.get("read_state") != "unavailable"]

    items.sort(key=lambda s: int(s["id"]))
    if args.format == "json":
        print(json.dumps({"sources": items}, indent=2, ensure_ascii=False))
        return 0

    lines: List[str] = ["## Sources", ""]
    if not items:
        lines.append("_No sources recorded._")
    else:
        for src in items:
            lines.append(_format_source_line(src))
        origins = {
            s["origin_key"]
            for s in items
            if s.get("read_state") != "unavailable"
            and s.get("source_tier") not in NON_PROOF_TIERS
        }
        lines.append("")
        lines.append(
            f"_Totals: {len(items)} source(s), {len(origins)} independent proof origin(s) "
            "(excluding `unavailable`, `ai-synthesis`, `aggregator`, and `vendor-claim`)._"
        )
    print("\n".join(lines))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    path = resolve_ledger_path(args.ledger, args.worker)
    data = load_ledger(path)
    by_id = {int(s["id"]): s for s in data["sources"]}
    known_max = max(by_id.keys(), default=0)

    errors: List[str] = []
    warnings: List[str] = []
    cited_ids: List[int] = []
    report_text = ""

    if args.report:
        report_path = Path(args.report)
        if not report_path.exists():
            print(json.dumps({"error": "Report not found: " + str(report_path)}), file=sys.stderr)
            return 2
        report_text = report_path.read_text(encoding="utf-8")
        cited_ids = extract_cited_ids(report_text, known_max)

        leftover_workers = sorted({m.group(0) for m in WORKER_CITE_RE.finditer(_strip_code(report_text))})
        if leftover_workers:
            errors.append("unmerged_worker_citations: " + ", ".join(leftover_workers))

        for cid in cited_ids:
            if cid not in by_id:
                errors.append(f"unknown_citation_id: [{cid}]")

        for leak in _scan_leaks(report_text):
            errors.append("report_leak: " + leak)

    checked_sources: Iterable[Dict[str, Any]] = (
        [by_id[cid] for cid in cited_ids if cid in by_id] if args.report else data["sources"]
    )
    checked_list = list(checked_sources)

    proof_origins: Set[str] = set()
    retrieved_count = 0
    for src in checked_list:
        sid = src["id"]
        state = src.get("read_state", "discovered")
        tier = src.get("source_tier", "unknown")
        if state == "unavailable":
            errors.append(f"cited_unavailable_source: [{sid}] ({src['url']})")
        elif state in ("discovered", "partial"):
            msg = f"not_fully_read: [{sid}] state={state} ({src['url']})"
            if args.require_retrieved:
                errors.append(msg)
            else:
                warnings.append(msg)
        else:
            retrieved_count += 1

        if tier in NON_PROOF_TIERS and not args.allow_non_proof:
            warnings.append(f"non_proof_tier: [{sid}] tier={tier} (verify via primary source)")
        elif state != "unavailable":
            proof_origins.add(src["origin_key"])

        for leak in _scan_leaks((src.get("title") or "") + " " + (src.get("note") or "")):
            errors.append(f"ledger_leak: [{sid}] {leak}")

    if len(proof_origins) < args.min_origins:
        errors.append(
            f"insufficient_independent_origins: {len(proof_origins)} < {args.min_origins}"
        )

    status = "CLEAN" if not errors else "FAIL"
    summary = {
        "status": status,
        "ledger_sources": len(data["sources"]),
        "checked_sources": len(checked_list),
        "cited_ids": cited_ids,
        "retrieved_count": retrieved_count,
        "independent_proof_origins": len(proof_origins),
        "proof_origin_keys": sorted(proof_origins),
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--ledger",
        default=DEFAULT_LEDGER,
        help="Path to main ledger JSON (default: .research/sources.json)",
    )
    common.add_argument(
        "--worker",
        default=None,
        help="Isolated worker name; writes to <ledger-dir>/workers/<name>.json",
    )

    parser = argparse.ArgumentParser(
        description="Deterministic zero-dependency citation ledger for research agents."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", parents=[common], help="Initialize a ledger file.")
    p_init.add_argument("--force", action="store_true", help="Reset an existing ledger.")
    p_init.set_defaults(func=cmd_init)

    p_add = sub.add_parser("add", parents=[common], help="Register and deduplicate a source URL.")
    p_add.add_argument("--url", required=True)
    p_add.add_argument("--title", default="")
    p_add.add_argument("--tier", choices=SOURCE_TIERS, default="unknown")
    p_add.add_argument("--read-state", choices=READ_STATES, default="discovered")
    p_add.add_argument("--date", default="unknown", help="YYYY-MM-DD, YYYY-MM, YYYY, or unknown")
    p_add.add_argument("--doi", default=None)
    p_add.add_argument("--origin", default=None, help="Explicit shared origin/family key")
    p_add.add_argument("--note", default="")
    p_add.add_argument("--force-state", action="store_true")
    p_add.set_defaults(func=cmd_add)

    p_read = sub.add_parser("set-read", parents=[common], help="Update read_state for a source.")
    p_read.add_argument("--id", type=int, required=True)
    p_read.add_argument("--state", choices=READ_STATES, required=True)
    p_read.add_argument("--note", default=None)
    p_read.set_defaults(func=cmd_set_read)

    p_group = sub.add_parser(
        "group", parents=[common], help="Collapse syndicated/reprinted sources into one origin."
    )
    p_group.add_argument("--id", type=int, required=True)
    p_group.add_argument("--same-as", type=int, default=None)
    p_group.add_argument("--origin", default=None)
    p_group.set_defaults(func=cmd_group)

    p_merge = sub.add_parser(
        "merge", parents=[common], help="Merge a worker ledger into the main ledger."
    )
    p_merge.add_argument("--worker-ledger", required=True)
    p_merge.add_argument("--worker-name", default=None)
    p_merge.add_argument("--rewrite-draft", default=None)
    p_merge.add_argument(
        "--rewrite-bare",
        action="store_true",
        help="Also remap bare [n] citations (use only when draft belongs solely to this worker).",
    )
    p_merge.add_argument("--out", default=None)
    p_merge.set_defaults(func=cmd_merge)

    p_list = sub.add_parser("list", parents=[common], help="List registered sources.")
    p_list.add_argument("--tier", choices=SOURCE_TIERS, default=None)
    p_list.add_argument("--read-state", choices=READ_STATES, default=None)
    p_list.add_argument("--origin", default=None)
    p_list.add_argument("--format", choices=("json", "md"), default="json")
    p_list.set_defaults(func=cmd_list)

    p_render = sub.add_parser("render", parents=[common], help="Render deterministic Sources block.")
    p_render.add_argument("--format", choices=("md", "json"), default="md")
    p_render.add_argument("--cited-in", default=None, help="Only render IDs cited in this report.")
    p_render.add_argument("--include-all", action="store_true")
    p_render.add_argument("--hide-unavailable", action="store_true")
    p_render.set_defaults(func=cmd_render)

    p_verify = sub.add_parser(
        "verify", parents=[common], help="Verify report citations, read states, origins, and leaks."
    )
    p_verify.add_argument("--report", default=None)
    p_verify.add_argument("--require-retrieved", action="store_true")
    p_verify.add_argument("--min-origins", type=int, default=0)
    p_verify.add_argument("--allow-non-proof", action="store_true")
    p_verify.set_defaults(func=cmd_verify)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
