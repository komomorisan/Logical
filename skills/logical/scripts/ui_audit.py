#!/usr/bin/env python3
"""Static HTML/template auditor for Logical UI anti-patterns.

Pure Python 3 standard library. Handles HTML and tolerates Go template tags
({{ ... }}) by blanking them out while preserving line numbers.

Exit codes:
  0  No errors (warnings allowed unless --strict is passed)
  1  One or more errors (or warnings under --strict)
  2  CLI usage or file error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path

DEFAULT_EXTS = {".html", ".htm", ".tmpl", ".gohtml", ".gotmpl", ".njk", ".jinja", ".jinja2"}
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".venv", "__pycache__"}

GO_TMPL_RE = re.compile(r"\{\{.*?\}\}", re.DOTALL)
IGNORE_RE = re.compile(
    r"<!--\s*logical-ignore:\s*([a-z0-9_\-]+(?:\s*,\s*[a-z0-9_\-]+)*)(?:\s+(?:—|--|-)\s+(.*?)|\s*:\s*(.*?))?\s*-->",
    re.I | re.S,
)
FILLER_PATTERNS = [
    (re.compile(r"\buse this (?:page|section|form|panel|screen) to\b", re.I), "instructional filler ('use this ... to')"),
    (re.compile(r"\bhere you can\b", re.I), "instructional filler ('here you can')"),
    (re.compile(r"\bclick the button below\b", re.I), "redundant directive ('click the button below')"),
    (re.compile(r"\b(?:pro\s+)?tip:\s", re.I), "gratuitous 'Tip:' note"),
    (re.compile(r"\bnote:\s", re.I), "gratuitous 'Note:' text — verify it passes the Delete Test"),
    (re.compile(r"\bplease note that\b", re.I), "filler prefix ('please note that')"),
    (re.compile(r"\bmanage your .{1,35} here\b", re.I), "redundant subtitle ('manage your ... here')"),
    (re.compile(r"\bchanges (?:will )?(?:take effect|are saved) (?:after|when) (?:you )?click", re.I), "obvious save-button explanation"),
    (re.compile(r"\beasily (?:track|manage|organize|streamline)\b", re.I), "marketing fluff inside UI"),
    (re.compile(r"\byou have entered (?:the wrong|an invalid)\b", re.I), "wordy error phrasing (use 'Wrong ...' / 'Enter a valid ...')"),
]
LOCATION_COLOR_RE = re.compile(
    r"\b(?:click (?:the )?(?:green|red|blue|yellow|orange|purple|gray|grey) button|"
    r"(?:menu|sidebar|panel) on the (?:left|right)|"
    r"in the (?:square|round|colored|coloured) box)\b",
    re.I,
)
DEPRECATED_BS_BADGE_CLASSES = {
    "badge-pill", "badge-primary", "badge-secondary", "badge-success",
    "badge-danger", "badge-warning", "badge-info", "badge-light", "badge-dark",
}
REDUNDANT_ROLES = {
    "button": "button",
    "nav": "navigation",
    "a": "link",
    "table": "table",
}
VAGUE_LINK_TEXTS = {"click here", "here", "read more", "learn more"}

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


@dataclass
class Finding:
    severity: str  # "ERROR" | "WARN"
    rule: str
    path: str
    line: int
    message: str


@dataclass
class Node:
    tag: str
    attrs: dict[str, str]
    classes: set[str]
    line: int
    text_parts: list[str]
    has_child_el: bool = False
    option_count: int = 0
    real_option_count: int = 0
    has_submit: bool = False
    has_switch: bool = False


def strip_templates_preserve_lines(raw: str) -> str:
    def _blank(match: re.Match[str]) -> str:
        text = match.group(0)
        return "".join("\n" if ch == "\n" else " " for ch in text)

    return GO_TMPL_RE.sub(_blank, raw)


def collect_suppressions(raw: str, path: str) -> tuple[dict[int, set[str]], list[Finding]]:
    """Parse <!-- logical-ignore: rule-a, rule-b — reason --> directives.

    A directive applies to its own line and the immediately following line.
    File-level suppression is intentionally not supported so every waiver stays local.
    """
    suppressions: dict[int, set[str]] = {}
    warnings: list[Finding] = []
    for match in IGNORE_RE.finditer(raw):
        start_line = raw.count("\n", 0, match.start()) + 1
        end_line = raw.count("\n", 0, match.end()) + 1
        rules = {r.strip().lower() for r in match.group(1).split(",") if r.strip()}
        reason = (match.group(2) or match.group(3) or "").strip()
        if not reason:
            warnings.append(
                Finding(
                    "WARN",
                    "suppression-missing-reason",
                    path,
                    start_line,
                    "logical-ignore directive must include a reason after '—' (e.g., <!-- logical-ignore: rule — why -->).",
                )
            )
            continue
        for target_line in (start_line, end_line, end_line + 1):
            suppressions.setdefault(target_line, set()).update(rules)
    return suppressions, warnings


def collect_label_fors(raw_sanitized: str) -> set[str]:
    scanner = _LabelScanner()
    scanner.feed(raw_sanitized)
    return scanner.label_fors


class _LabelScanner(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.label_fors: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "label":
            ad = {k.lower(): (v or "") for k, v in attrs}
            if ad.get("for"):
                self.label_fors.add(ad["for"])


def _norm(s: str) -> str:
    return " ".join(s.lower().split())


class LogicalUIAuditor(HTMLParser):
    def __init__(self, path: str, label_fors: set[str]) -> None:
        super().__init__(convert_charrefs=True)
        self.path = path
        self.label_fors = label_fors
        self.findings: list[Finding] = []
        self.stack: list[Node] = []

        self.alert_count = 0
        self.alert_info_count = 0
        self.primary_btn_count = 0
        self.inline_style_count = 0
        self.first_style_line = 1
        self.first_primary_line = 1
        self.first_alert_line = 1
        self.first_alert_info_line = 1
        self.last_heading_level = 0
        self._label_depth = 0
        self._skip_text_depth = 0
        self._current_option: tuple[int, list[str], dict[str, str]] | None = None

    def _add(self, severity: str, rule: str, line: int, message: str) -> None:
        self.findings.append(Finding(severity, rule, self.path, line, message))

    def _has_ancestor(self, pred) -> bool:
        return any(pred(n) for n in self.stack)

    def _line(self) -> int:
        return self.getpos()[0]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        line = self._line()
        ad = {k.lower(): (v if v is not None else "") for k, v in attrs}
        classes = set(ad.get("class", "").split())
        role = ad.get("role", "").strip().lower()

        if tag in {"script", "style"}:
            self._skip_text_depth += 1
        if tag == "label":
            self._label_depth += 1

        # Rule: inline style sprawl (ignore width:% on .progress-bar).
        style_val = ad.get("style", "").strip().lower()
        if style_val and not ("progress-bar" in classes and re.fullmatch(r"width:\s*\d+(?:\.\d+)?%;?", style_val)):
            self.inline_style_count += 1
            if self.inline_style_count == 1:
                self.first_style_line = line

        # Rule: skipped heading level (e.g., h1 -> h3).
        if len(tag) == 2 and tag[0] == "h" and tag[1] in "123456":
            lvl = int(tag[1])
            if self.last_heading_level and lvl > self.last_heading_level + 1:
                self._add(
                    "WARN",
                    "skipped-heading-level",
                    line,
                    f"Heading skips from <h{self.last_heading_level}> to <h{lvl}> — keep heading levels sequential.",
                )
            self.last_heading_level = lvl

        # Rule: positive tabindex.
        if "tabindex" in ad:
            try:
                ti = int(ad["tabindex"].strip())
                if ti > 0:
                    self._add("ERROR", "positive-tabindex", line, f"tabindex=\"{ti}\" breaks natural keyboard order — use 0 or -1.")
            except ValueError:
                pass

        # Rule: redundant native ARIA role.
        if tag in REDUNDANT_ROLES and role == REDUNDANT_ROLES[tag]:
            if tag != "a" or "href" in ad:
                self._add("WARN", "redundant-aria-role", line, f"Redundant role=\"{role}\" on native <{tag}> — remove it.")

        # Rule: aria-hidden="true" on focusable element.
        if ad.get("aria-hidden", "").strip().lower() == "true":
            ti = ad.get("tabindex", "").strip()
            is_focusable = (
                tag == "button"
                or (tag == "a" and "href" in ad)
                or (tag == "input" and ad.get("type", "text").strip().lower() != "hidden")
                or tag in {"select", "textarea"}
            )
            if is_focusable and ti != "-1":
                self._add("ERROR", "aria-hidden-focusable", line, f"aria-hidden=\"true\" on focusable <{tag}> traps keyboard focus silently — use hidden/display:none instead.")

        # Rule: deprecated Bootstrap 4 badge classes.
        bad_badges = sorted(classes & DEPRECATED_BS_BADGE_CLASSES)
        if bad_badges:
            self._add(
                "WARN",
                "deprecated-bs-badge",
                line,
                f"Deprecated Bootstrap class(es) {', '.join(bad_badges)} — dropped in v5; use .text-bg-* and .rounded-pill.",
            )

        # Rule: role="menu" / "menubar" inside <nav> (WAI-ARIA APG anti-pattern).
        if role in {"menu", "menubar"} and self._has_ancestor(lambda n: n.tag == "nav"):
            self._add(
                "ERROR",
                "site-nav-role-menu",
                line,
                f"role=\"{role}\" inside <nav> misleads screen readers — use APG disclosure (<button aria-expanded> + <ul><li><a>).",
            )

        # Rule: custom clickable non-semantic elements.
        non_interactive_tags = {"div", "span", "li", "p", "section", "article", "td", "tr", "i", "svg"}
        if tag in non_interactive_tags and ("onclick" in ad or role == "button"):
            if "badge" in classes:
                self._add("ERROR", "badge-clickable", line, f"Clickable <{tag}> styled as .badge — use a <button> or chip component instead.")
            else:
                self._add("ERROR", "non-semantic-click", line, f"Interactive <{tag}> detected — use native <button type=\"button\"> or <a href=\"...\">.")

        # Rule: .list-group-item-action on non-interactive element.
        if "list-group-item-action" in classes and tag not in {"a", "button"}:
            self._add("ERROR", "list-group-action-non-interactive", line, f".list-group-item-action on <{tag}> — only apply to <a> or <button>.")

        # Rule: fake badge button/link.
        if tag == "a" and "badge" in classes and ("onclick" in ad or ad.get("href", "").strip() in {"", "#"}):
            self._add("ERROR", "badge-clickable", line, "Clickable <a> styled as .badge with empty/# href — use a <button> chip or static non-link badge.")

        # Rule: dead anchor used as action.
        if tag == "a":
            href = ad.get("href", "").strip().lower()
            if href.startswith("javascript:") or (href == "#" and "data-bs-toggle" not in ad and "onclick" in ad):
                self._add("ERROR", "dead-link-action", line, "<a href=\"#\" / javascript:> used for action — use <button type=\"button\">.")
            elif href == "#" and "data-bs-toggle" not in ad and not role:
                self._add("WARN", "hash-link", line, "<a href=\"#\"> found — use a real destination URL or <button type=\"button\"> if triggering an action.")

        # Rule: button missing type, disabled submit, and submit tracking.
        if tag == "button":
            btype = ad.get("type", "").strip().lower()
            if "type" not in ad or btype == "":
                self._add("WARN", "button-missing-type", line, "<button> missing explicit type ('button' or 'submit').")
            elif btype == "submit":
                for n in reversed(self.stack):
                    if n.tag == "form":
                        n.has_submit = True
                        break
                if "disabled" in ad:
                    self._add("WARN", "disabled-submit", line, "Disabled submit button hides why submission is blocked — prefer keeping enabled and showing inline errors.")

        # Rule: input submit tracking / disabled submit.
        if tag == "input" and ad.get("type", "").strip().lower() == "submit":
            for n in reversed(self.stack):
                if n.tag == "form":
                    n.has_submit = True
                    break
            if "disabled" in ad:
                self._add("WARN", "disabled-submit", line, "Disabled submit input hides why submission is blocked — prefer keeping enabled and showing inline errors.")

        # Rule: primary button proliferation.
        if "btn-primary" in classes and tag in {"button", "a", "input"}:
            self.primary_btn_count += 1
            if self.primary_btn_count == 1:
                self.first_primary_line = line

        # Rule: btn-group / btn-toolbar missing role or label.
        if classes & {"btn-group", "btn-group-vertical", "btn-toolbar"}:
            expected_role = "toolbar" if "btn-toolbar" in classes else "group"
            has_aria = bool(ad.get("aria-label", "").strip() or ad.get("aria-labelledby", "").strip())
            if role not in {"group", "toolbar"} or not has_aria:
                self._add(
                    "WARN",
                    "btn-group-missing-label",
                    line,
                    f"Button group/toolbar needs role=\"{expected_role}\" and aria-label/aria-labelledby (Bootstrap 5.3 requirement).",
                )

        # Rule: split dropdown button inside .btn-group-vertical (unsupported in BS5.3).
        if "dropdown-toggle-split" in classes and self._has_ancestor(lambda n: "btn-group-vertical" in n.classes):
            self._add(
                "ERROR",
                "split-in-vertical-group",
                line,
                "Split button dropdown (.dropdown-toggle-split) is not supported inside .btn-group-vertical in Bootstrap 5.3.",
            )

        # Rule: nested cards.
        if "card" in classes and self._has_ancestor(lambda n: "card" in n.classes):
            self._add("WARN", "nested-card", line, "Nested .card inside .card — flatten with spacing, hairlines, <dl>, or .list-group-flush.")

        # Rule: nested modal & modal missing aria-labelledby.
        if "modal" in classes:
            if self._has_ancestor(lambda n: "modal" in n.classes):
                self._add("ERROR", "nested-modal", line, "Nested .modal inside .modal — Bootstrap supports only one modal open at a time.")
            if not ad.get("aria-labelledby", "").strip() and not ad.get("aria-label", "").strip():
                self._add("WARN", "modal-missing-labelledby", line, ".modal missing aria-labelledby referencing its title.")

        # Rule: toast inside modal & assertive toast.
        if "toast" in classes:
            if self._has_ancestor(lambda n: "modal" in n.classes):
                self._add("ERROR", "toast-inside-modal", line, ".toast inside .modal — use inline feedback inside modals (outside content is inert).")
            if ad.get("aria-live", "").strip().lower() == "assertive":
                self._add("WARN", "live-assertive-toast", line, ".toast with aria-live=\"assertive\" interrupts screen readers — use aria-live=\"polite\" / role=\"status\".")

        # Rule: alert fatigue / note-text alerts.
        if "alert" in classes:
            self.alert_count += 1
            if self.alert_count == 1:
                self.first_alert_line = line
            if "alert-info" in classes:
                self.alert_info_count += 1
                if self.alert_info_count == 1:
                    self.first_alert_info_line = line

        # Rule: form-switch inside form (track for submit check on </form>).
        if "form-switch" in classes or role == "switch":
            for n in reversed(self.stack):
                if n.tag == "form":
                    n.has_switch = True
                    break

        # Rule: input/select/textarea label check (heuristic; skips hidden/buttons/wrapped labels).
        if tag in {"input", "select", "textarea"}:
            itype = ad.get("type", "text").strip().lower() if tag == "input" else ""
            skip_types = {"hidden", "submit", "button", "reset", "image"}
            if itype not in skip_types and self._label_depth == 0:
                iid = ad.get("id", "")
                has_label = bool(iid and iid in self.label_fors)
                has_aria = bool(ad.get("aria-label", "").strip() or ad.get("aria-labelledby", "").strip())
                if not has_label and not has_aria:
                    msg = f"<{tag}> missing <label for=\"...\"> or aria-label"
                    if ad.get("placeholder"):
                        msg += " (placeholder is not a substitute for a label)"
                    self._add("ERROR", "missing-form-label", line, msg + ".")

        if tag == "option":
            self._current_option = (line, [], ad)

        if self.stack:
            self.stack[-1].has_child_el = True

        node = Node(tag=tag, attrs=ad, classes=classes, line=line, text_parts=[])
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_data(self, data: str) -> None:
        if self._skip_text_depth > 0:
            return
        if self._current_option is not None:
            self._current_option[1].append(data)
        if self.stack:
            self.stack[-1].text_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in {"script", "style"} and self._skip_text_depth > 0:
            self._skip_text_depth -= 1
        if tag == "label" and self._label_depth > 0:
            self._label_depth -= 1

        if tag == "option" and self._current_option is not None:
            _, parts, ad = self._current_option
            self._current_option = None
            text = " ".join("".join(parts).split())
            val = ad.get("value", text).strip()
            for n in reversed(self.stack):
                if n.tag == "select":
                    n.option_count += 1
                    is_placeholder = val == "" and (
                        "disabled" in ad or "select" in text.lower() or "choose" in text.lower()
                    )
                    if not is_placeholder and text:
                        n.real_option_count += 1
                    break

        idx = -1
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i].tag == tag:
                idx = i
                break
        if idx == -1:
            return

        node = self.stack[idx]
        del self.stack[idx:]
        text = " ".join("".join(node.text_parts).split())

        # Filler copy and color/location-only directions.
        if text and node.tag in {"p", "small", "div", "span", "li"}:
            if not node.has_child_el or node.tag in {"p", "small"}:
                for pat, reason in FILLER_PATTERNS:
                    if pat.search(text):
                        snippet = (text[:60] + "…") if len(text) > 60 else text
                        self._add("WARN", "filler-copy", node.line, f"Possible {reason}: \"{snippet}\"")
                        break
                if LOCATION_COLOR_RE.search(text):
                    snippet = (text[:60] + "…") if len(text) > 60 else text
                    self._add("WARN", "location-color-copy", node.line, f"Do not rely on color/shape/location alone: \"{snippet}\"")

        # Validation apology rule (GOV.UK).
        if "invalid-feedback" in node.classes and re.search(r"\bsorry\b", text, re.I):
            self._add("WARN", "validation-apology", node.line, "Avoid 'sorry' in validation error messages — state what is wrong and how to fix it.")

        # Verbose helper text / card copy.
        if "form-text" in node.classes and len(text) > 100:
            self._add("WARN", "verbose-helper-text", node.line, f".form-text is {len(text)} chars — trim to ≤ 1 short constraint phrase or remove.")
        if "card-text" in node.classes and len(text) > 140:
            self._add("WARN", "verbose-card-text", node.line, f".card-text is {len(text)} chars — verify it earns its space under the Delete Test.")

        # Vague link text.
        if node.tag == "a" and _norm(text) in VAGUE_LINK_TEXTS and not node.attrs.get("aria-label", "").strip():
            self._add("WARN", "vague-link-text", node.line, f"Vague link text \"{text}\" — describe the destination instead.")

        # Icon-only button & WCAG 2.5.3 Label in Name mismatch.
        if node.tag == "button":
            aria_label = node.attrs.get("aria-label", "").strip()
            if not text:
                if not aria_label and not node.attrs.get("aria-labelledby", "").strip():
                    self._add("ERROR", "icon-button-no-label", node.line, "Button has no text content and no aria-label.")
            elif aria_label and _norm(text) not in _norm(aria_label):
                self._add(
                    "ERROR",
                    "label-in-name-mismatch",
                    node.line,
                    f"WCAG 2.5.3 Label in Name: aria-label=\"{aria_label}\" does not contain visible text \"{text}\".",
                )
        elif node.tag == "a" and text:
            aria_label = node.attrs.get("aria-label", "").strip()
            if aria_label and _norm(text) not in _norm(aria_label):
                self._add(
                    "ERROR",
                    "label-in-name-mismatch",
                    node.line,
                    f"WCAG 2.5.3 Label in Name: aria-label=\"{aria_label}\" does not contain visible link text \"{text}\".",
                )

        # <select> option-count thresholds (Baymard / USWDS / M3 / NN/g).
        if node.tag == "select":
            if node.real_option_count == 1:
                self._add("WARN", "select-single-option", node.line, "<select> has only 1 real option — replace with plain text or preselected value.")
            elif 2 <= node.real_option_count <= 4:
                self._add(
                    "WARN",
                    "select-few-options",
                    node.line,
                    f"<select> has only {node.real_option_count} real options — prefer radio buttons (or segmented control if immediate filter).",
                )
            elif node.real_option_count > 15:
                self._add(
                    "WARN",
                    "select-too-many-options",
                    node.line,
                    f"<select> has {node.real_option_count} options — consider a searchable combobox/autocomplete instead.",
                )

        # Switch inside form with explicit submit button.
        if node.tag == "form" and node.has_switch and node.has_submit:
            self._add(
                "WARN",
                "switch-in-submit-form",
                node.line,
                "Switch (.form-switch / role='switch') inside a form with a submit button — use checkboxes for deferred saves, or apply switches immediately.",
            )

    def finalize(self) -> list[Finding]:
        if self.alert_count >= 3:
            self._add("WARN", "alert-fatigue", self.first_alert_line, f"{self.alert_count} .alert blocks in one file — avoid turning ordinary notes into alerts.")
        elif self.alert_info_count >= 2:
            self._add("WARN", "alert-info-clutter", self.first_alert_info_line, f"{self.alert_info_count} .alert-info blocks in one file — confirm each is real system state, not explanatory prose.")

        if self.primary_btn_count > 1:
            self._add("WARN", "multiple-primary-buttons", self.first_primary_line, f"{self.primary_btn_count} .btn-primary buttons in one file — limit to 1 per view/modal/action bar.")

        if self.inline_style_count >= 3:
            self._add("WARN", "inline-style-sprawl", self.first_style_line, f"{self.inline_style_count} inline style attributes — prefer standard components and utility classes.")

        return sorted(self.findings, key=lambda f: (f.line, f.severity, f.rule))


def audit_file(path: Path) -> tuple[list[Finding], int]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    suppressions, ignore_warnings = collect_suppressions(raw, str(path))
    sanitized = strip_templates_preserve_lines(raw)
    label_fors = collect_label_fors(sanitized)
    auditor = LogicalUIAuditor(str(path), label_fors)
    auditor.feed(sanitized)
    raw_findings = auditor.finalize()

    active: list[Finding] = list(ignore_warnings)
    suppressed_count = 0
    for f in raw_findings:
        line_rules = suppressions.get(f.line, set())
        if f.rule.lower() in line_rules or "all" in line_rules:
            suppressed_count += 1
        else:
            active.append(f)

    active.sort(key=lambda f: (f.line, f.severity, f.rule))
    return active, suppressed_count


def iter_targets(paths: list[str], exts: set[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if not p.exists():
            print(f"error: path not found: {raw}", file=sys.stderr)
            sys.exit(2)
        if p.is_file():
            found.append(p)
        else:
            for item in sorted(p.rglob("*")):
                if any(part in SKIP_DIRS for part in item.parts):
                    continue
                if item.is_file() and item.suffix.lower() in exts:
                    found.append(item)
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit HTML/template files for Logical UI anti-patterns.")
    ap.add_argument("paths", nargs="+", help="Files or directories to scan.")
    ap.add_argument("--strict", action="store_true", help="Exit non-zero on WARN as well as ERROR.")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON with checked_clean receipt.")
    ap.add_argument("--ext", action="append", help="Extra file extension to include (e.g. .vue).")
    args = ap.parse_args()

    exts = set(DEFAULT_EXTS)
    if args.ext:
        for e in args.ext:
            exts.add(e if e.startswith(".") else f".{e}")

    targets = iter_targets(args.paths, exts)
    if not targets:
        if args.json:
            print(json.dumps({"verdict": "CLEAN", "files_scanned": 0, "checked_clean": [], "errors": 0, "warnings": 0, "suppressed": 0, "findings": []}, indent=2))
        else:
            print("No matching files found.", file=sys.stderr)
        return 0

    all_findings: list[Finding] = []
    checked_clean: list[str] = []
    total_suppressed = 0
    for target in targets:
        findings, suppressed = audit_file(target)
        total_suppressed += suppressed
        if findings:
            all_findings.extend(findings)
        else:
            checked_clean.append(str(target))

    errors = sum(1 for f in all_findings if f.severity == "ERROR")
    warns = sum(1 for f in all_findings if f.severity == "WARN")
    verdict = "FAIL" if errors > 0 else ("WARNINGS_ONLY" if warns > 0 else "CLEAN")

    if args.json:
        payload = {
            "verdict": verdict,
            "files_scanned": len(targets),
            "checked_clean": checked_clean,
            "errors": errors,
            "warnings": warns,
            "suppressed": total_suppressed,
            "findings": [
                {**asdict(f), "id": f"{f.path}:{f.line}:{f.rule}"}
                for f in all_findings
            ],
        }
        print(json.dumps(payload, indent=2))
    else:
        for f in all_findings:
            print(f"{f.path}:{f.line}: [{f.severity}] ({f.rule}) {f.message}")
        print(
            f"\nVERDICT: {verdict} — {errors} error(s), {warns} warning(s), "
            f"{total_suppressed} suppressed across {len(targets)} file(s)."
        )
        if checked_clean:
            print(f"Checked clean ({len(checked_clean)}): {', '.join(checked_clean)}")

    if errors > 0 or (args.strict and warns > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
