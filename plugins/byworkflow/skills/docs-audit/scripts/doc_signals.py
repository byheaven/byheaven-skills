#!/usr/bin/env python3
"""Zero-dependency read-only documentation and knowledge-base entropy probe.

Measures high-signal structural and freshness candidates across versioned
repositories and Markdown/wikilink knowledge bases without mutating any file:
  - Existing deterministic doc/link/hygiene guardrails
  - Broken relative Markdown links, path-qualified wikilinks, and heading anchors
  - Active-directory stage/status mismatches (archived bodies, done tasks, stale drafts)
  - Exact content duplicates and competing active titles
  - Git verification-pin drift (verified-at / verified_at / verified_commit SHAs)
  - Unreferenced mockup/prototype artifact directories

Usage:
  python3 doc_signals.py [root] [--scope SUBDIR ...] [--exclude DIR ...]
                         [--stale-draft-days 30] [--min-pin-lag 50]
                         [--top 15] [--format text|json] [--no-git]
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import unquote


SKIP_DIRS = {
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    "coverage",
    "venv",
    "target",
    "vendor",
    "Pods",
}

DEFAULT_PASSIVE_DIRS = {
    "archive",
    "archives",
    "history",
    "journals",
    "journal",
    "readwise",
    "webclip",
    "webclips",
    "templates",
    "template",
    "provenance",
    "runs",
    "review-evidence",
    "tmp",
    "fixtures",
    "testdata",
}

GENERIC_TITLES = {
    "readme",
    "index",
    "changelog",
    "license",
    "agents",
    "contributing",
    "security",
    "overview",
    "guide",
    "notes",
    "summary",
    "archive",
    "tasks",
    "todo",
    "todo list",
    "documentation",
    "reference",
    "references",
    "acceptance",
    "external gates",
    "audio asset licenses",
}

PER_PACKAGE_FILENAMES = {
    "readme.md",
    "changelog.md",
    "license.md",
    "agents.md",
    "acceptance.md",
    "external_gates.md",
    "audio_licenses.md",
    "provisioning.md",
    "index.md",
}

ASSET_PARENT_NAMES = {"mockups", "prototypes", "wireframes"}
TASK_DIR_NAMES = {"tasks", "tasknotes"}
HISTORICAL_HEADING_RE = re.compile(
    r"^#{1,6}\s+(?:decisions?|decision history|决定|历史决定|changelog|timeline)\b",
    re.IGNORECASE,
)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
# Use hex escapes for square brackets so literal-link portability lint stays neutral.
MD_LINK_RE = re.compile(r"(?<!!)\x5b[^\x5d]*\x5d\(([^)\n]+)\)")
WIKI_LINK_RE = re.compile(r"(?<!!)\x5b\x5b([^\x5b\x5d\n]+)\x5d\x5d")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
SHA_RE = re.compile(r"^[0-9a-fA-F]{7,40}$")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
COMPAT_STUB_MAX_BODY_LINES = 25
PLACEHOLDER_TOKENS = (
    "<",
    ">",
    "...",
    "…",
    "path/to/",
    "your-",
    "example",
    "wikilink-",
    "related-task",
    "yyyy-mm-dd",
    "{",
    "}",
    "$",
    "arch-component-x",
)


@dataclass
class DocRecord:
    rel: str
    path: Path
    in_scope: bool
    passive: bool
    mtime: float
    size: int
    body_nonempty_lines: int
    frontmatter: dict[str, str]
    h1: str | None
    content_hash: str
    headings: set[str]


def normalize_heading(text: str) -> str:
    cleaned = re.sub(r"\x5b([^\x5d]+)\x5d\([^)]+\)", r"\1", text)
    cleaned = re.sub(r"\x5b\x5b([^|\x5d]+)\|([^\x5d]+)\x5d\x5d", r"\2", cleaned)
    cleaned = re.sub(r"\x5b\x5b([^\x5d]+)\x5d\x5d", r"\1", cleaned)
    cleaned = re.sub(r"[`*_~]", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().lower()
    return cleaned


def slugify_heading(text: str) -> str:
    norm = normalize_heading(text)
    slug = re.sub(r"[^\w\s\-\u4e00-\u9fff]", "", norm)
    slug = re.sub(r"\s+", "-", slug).strip("-")
    return slug


def parse_frontmatter(text: str) -> tuple[dict[str, str], int]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}, 0
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, min(len(lines), 120)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, 0

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line or line.startswith((" ", "\t", "-")):
            continue
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip().lower()
        val = raw_val.strip().strip('"').strip("'")
        if key and val:
            meta[key] = val
    return meta, end_idx + 1


def is_hidden_or_skipped(parts: tuple[str, ...]) -> bool:
    for part in parts:
        if part.startswith(".") or part in SKIP_DIRS:
            return True
    return False


def is_passive_path(rel_parts: tuple[str, ...], passive_dirs: set[str]) -> bool:
    for part in rel_parts[:-1]:
        if part.lower() in passive_dirs:
            return True
    return False


def matches_scopes(rel: str, scopes: list[str]) -> bool:
    if not scopes:
        return True
    for scope in scopes:
        norm = scope.strip("/")
        if not norm or rel == norm or rel.startswith(norm + "/"):
            return True
    return False


def detect_existing_guards(root: Path) -> list[str]:
    guards: list[str] = []
    pkg_json = root / "package.json"
    if pkg_json.is_file():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8", errors="ignore"))
            scripts = data.get("scripts") or {}
            for name in sorted(scripts):
                low = name.lower()
                if any(k in low for k in ("doc", "lint:md", "markdown", "link", "manifest", "portability", "frontmatter")):
                    guards.append(f"package.json script `{name}`")
        except Exception:
            pass

    for candidate in (
        "docs/manifest.json",
        "scripts/ci/docs-behavior-binding.mjs",
        "scripts/ci/docs-portability.contract.test.mjs",
        ".markdownlint.json",
        ".markdownlint-cli2.jsonc",
        ".vale.ini",
        "lychee.toml",
    ):
        if (root / candidate).exists():
            guards.append(candidate)

    for pattern in ("*wikilink*.py", "*hygiene*.py", "run_workflow_tests.py", "docs-*.mjs"):
        for hit in sorted(root.rglob(pattern)):
            rel = hit.relative_to(root)
            if is_hidden_or_skipped(rel.parts):
                continue
            rel_str = rel.as_posix()
            if rel_str not in guards:
                guards.append(rel_str)
                if len(guards) >= 20:
                    return guards
    return guards


def run_git(root: Path, args: list[str]) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return proc.returncode, proc.stdout.strip()
    except Exception:
        return 1, ""


def looks_like_placeholder(target: str) -> bool:
    low = target.lower()
    if any(tok in low for tok in PLACEHOLDER_TOKENS):
        return True
    if low in {"url", "link", "path", "file", "note", "target", "doc"}:
        return True
    return False


def scan_tree(
    root: Path,
    scopes: list[str],
    extra_excludes: list[str],
    stale_draft_days: int,
    min_pin_lag: int,
    use_git: bool,
) -> dict:
    started = time.monotonic()
    root = root.resolve()
    passive_dirs = set(DEFAULT_PASSIVE_DIRS) | {e.strip("/").lower() for e in extra_excludes if e.strip("/")}
    is_git = use_git and (root / ".git").exists()

    all_files: set[str] = set()
    all_files_lower: dict[str, list[str]] = defaultdict(list)
    md_by_stem: dict[str, list[str]] = defaultdict(list)
    md_by_rel_no_ext: set[str] = set()
    records: list[DocRecord] = []
    dir_counts: dict[str, int] = defaultdict(int)
    artifact_dirs: list[Path] = []

    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = Path(dirpath).relative_to(root)
        dirnames[:] = sorted(
            d for d in dirnames if not d.startswith(".") and d not in SKIP_DIRS
        )

        if rel_dir.parts and rel_dir.parts[-1].lower() in ASSET_PARENT_NAMES:
            if not is_passive_path((*rel_dir.parts, "_"), passive_dirs):
                for sub in dirnames:
                    artifact_dirs.append(Path(dirpath) / sub)

        for fname in filenames:
            if fname.startswith("."):
                continue
            full = Path(dirpath) / fname
            rel = full.relative_to(root).as_posix()
            all_files.add(rel)
            all_files_lower[fname.lower()].append(rel)

            if not fname.lower().endswith(".md"):
                continue

            rel_parts = full.relative_to(root).parts
            top_bucket = rel_parts[0] if len(rel_parts) > 1 else "(root)"
            dir_counts[top_bucket] += 1
            md_by_stem[full.stem.lower()].append(rel)
            md_by_rel_no_ext.add(rel[:-3].lower())

            if full.is_symlink():
                continue

            in_scope = matches_scopes(rel, scopes)
            passive = is_passive_path(rel_parts, passive_dirs)

            try:
                st = full.stat()
                text = full.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue

            fm, body_start = parse_frontmatter(text)
            lines = text.splitlines()
            body_lines = lines[body_start:]
            body_nonempty = sum(1 for ln in body_lines if ln.strip())
            h1: str | None = None
            headings: set[str] = set()
            in_fence = False
            for line in body_lines:
                if FENCE_RE.match(line):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                m = HEADING_RE.match(line)
                if m:
                    level, htext = len(m.group(1)), m.group(2).strip()
                    if level == 1 and h1 is None:
                        h1 = htext
                    headings.add(normalize_heading(htext))
                    headings.add(slugify_heading(htext))

            body_bytes = "\n".join(body_lines).strip().encode("utf-8")
            content_hash = hashlib.sha256(body_bytes).hexdigest()[:16] if len(body_bytes) >= 80 else ""

            records.append(
                DocRecord(
                    rel=rel,
                    path=full,
                    in_scope=in_scope,
                    passive=passive,
                    mtime=st.st_mtime,
                    size=st.st_size,
                    body_nonempty_lines=body_nonempty,
                    frontmatter=fm,
                    h1=h1,
                    content_hash=content_hash,
                    headings=headings,
                )
            )

    records_by_rel_lower = {r.rel.lower(): r for r in records}
    active_records = [r for r in records if r.in_scope and not r.passive]
    now = time.time()

    # 1. Stage / status mismatches in active directories
    stage_archived_in_active: list[dict] = []
    compat_stubs_skipped = 0
    done_tasks_in_active: list[dict] = []
    stale_drafts: list[dict] = []
    for rec in active_records:
        stage = rec.frontmatter.get("stage", "").lower()
        status = rec.frontmatter.get("status", "").lower()
        parts_lower = [p.lower() for p in Path(rec.rel).parts[:-1]]
        age_days = int((now - rec.mtime) / 86400)

        if stage == "archived":
            # A short archived file carrying superseded_by is an intentional compatibility pointer.
            if "superseded_by" in rec.frontmatter and rec.body_nonempty_lines <= COMPAT_STUB_MAX_BODY_LINES:
                compat_stubs_skipped += 1
            else:
                stage_archived_in_active.append(
                    {
                        "path": rec.rel,
                        "age_days": age_days,
                        "body_lines": rec.body_nonempty_lines,
                        "has_superseded_by": "superseded_by" in rec.frontmatter,
                    }
                )
        elif stage == "draft" and age_days >= stale_draft_days:
            stale_drafts.append({"path": rec.rel, "age_days": age_days})

        if any(p in TASK_DIR_NAMES for p in parts_lower) and status in {"done", "canceled", "cancelled"}:
            if "recurrence" not in rec.frontmatter and rec.frontmatter.get("type", "").lower() != "template":
                done_tasks_in_active.append({"path": rec.rel, "status": status, "age_days": age_days})

    stage_archived_in_active.sort(key=lambda x: (-x["body_lines"], -x["age_days"], x["path"]))
    done_tasks_in_active.sort(key=lambda x: (-x["age_days"], x["path"]))
    stale_drafts.sort(key=lambda x: (-x["age_days"], x["path"]))

    # 2. Broken Markdown links, path-qualified wikilinks, and heading anchors
    broken_links: list[dict] = []
    uncreated_bare_wikilinks = 0
    wikilink_count = 0
    mdlink_count = 0
    for rec in active_records:
        try:
            text = rec.path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        lines = text.splitlines()
        _, body_start = parse_frontmatter(text)
        in_fence = False
        in_historical = False
        historical_level = 0

        for line_no, raw_line in enumerate(lines, start=1):
            if line_no <= body_start:
                continue
            if FENCE_RE.match(raw_line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            hm = HEADING_RE.match(raw_line)
            if hm:
                lvl = len(hm.group(1))
                if HISTORICAL_HEADING_RE.match(raw_line):
                    in_historical = True
                    historical_level = lvl
                elif in_historical and lvl <= historical_level:
                    in_historical = False
                continue
            if in_historical:
                continue

            line = INLINE_CODE_RE.sub("", raw_line)

            for m in MD_LINK_RE.finditer(line):
                raw_target = m.group(1).strip()
                if not raw_target or raw_target.startswith("#"):
                    continue
                target_part = raw_target.split()[0].strip("<>")
                if SCHEME_RE.match(target_part) or looks_like_placeholder(target_part):
                    continue
                mdlink_count += 1
                file_part = target_part.partition("#")[0].partition("?")[0]
                file_part = unquote(file_part)
                if not file_part:
                    continue
                if file_part.startswith("/"):
                    # Absolute local machine paths inside docs are always broken/non-portable links.
                    if file_part.startswith(("/Users/", "/home/", "/tmp/", "/var/", "/private/")):
                        broken_links.append(
                            {
                                "source": rec.rel,
                                "line": line_no,
                                "kind": "markdown-local-path",
                                "target": target_part,
                            }
                        )
                        continue
                    resolved = (root / file_part.lstrip("/")).resolve()
                else:
                    resolved = (rec.path.parent / file_part).resolve()
                try:
                    resolved.relative_to(root)
                except ValueError:
                    continue
                if not resolved.exists():
                    broken_links.append(
                        {
                            "source": rec.rel,
                            "line": line_no,
                            "kind": "markdown-link",
                            "target": target_part,
                        }
                    )

            for m in WIKI_LINK_RE.finditer(line):
                raw_inner = m.group(1).strip()
                if not raw_inner or looks_like_placeholder(raw_inner):
                    continue
                target_only = re.split(r"\\?\|", raw_inner, maxsplit=1)[0].strip()
                if not target_only or target_only.startswith("#"):
                    continue
                wikilink_count += 1
                if "#^" in target_only:
                    file_part, heading_part = target_only.split("#^", 1)[0].strip(), ""
                else:
                    file_part, _, heading_part = target_only.partition("#")
                    file_part = file_part.strip()
                if not file_part:
                    continue
                norm = file_part[:-3] if file_part.lower().endswith(".md") else file_part
                norm_low = norm.lower()

                target_exists = (
                    norm_low in md_by_rel_no_ext
                    or file_part in all_files
                    or norm_low in md_by_stem
                    or Path(file_part).name.lower() in all_files_lower
                )
                if not target_exists:
                    # Bare single-token wikilinks without `/` are commonly intentional PKM topic stubs.
                    if "/" not in file_part:
                        uncreated_bare_wikilinks += 1
                    else:
                        broken_links.append(
                            {
                                "source": rec.rel,
                                "line": line_no,
                                "kind": "wikilink-missing",
                                "target": target_only,
                            }
                        )
                elif heading_part and norm_low in md_by_rel_no_ext:
                    target_rec = records_by_rel_lower.get(norm_low + ".md")
                    if target_rec is not None:
                        hnorm = normalize_heading(heading_part)
                        hslug = slugify_heading(heading_part)
                        if hnorm and hnorm not in target_rec.headings and hslug not in target_rec.headings:
                            broken_links.append(
                                {
                                    "source": rec.rel,
                                    "line": line_no,
                                    "kind": "wikilink-heading",
                                    "target": target_only,
                                }
                            )

    # Group broken links by source file so one noisy file does not crowd top findings
    broken_by_source: dict[str, list[dict]] = defaultdict(list)
    for item in broken_links:
        broken_by_source[item["source"]].append(item)
    broken_link_groups = [
        {
            "source": src,
            "count": len(items),
            "first_line": items[0]["line"],
            "sample_kind": items[0]["kind"],
            "sample_target": items[0]["target"],
        }
        for src, items in broken_by_source.items()
    ]
    broken_link_groups.sort(key=lambda x: (-x["count"], x["source"]))

    # 3. Exact content duplicates and active title collisions
    by_hash: dict[str, list[str]] = defaultdict(list)
    by_title: dict[str, list[str]] = defaultdict(list)
    for rec in active_records:
        if rec.content_hash:
            by_hash[rec.content_hash].append(rec.rel)
        if rec.path.name.lower() in PER_PACKAGE_FILENAMES:
            continue
        title_source = rec.frontmatter.get("title") or rec.h1
        if title_source:
            tnorm = normalize_heading(title_source)
            if len(tnorm) >= 6 and tnorm not in GENERIC_TITLES:
                by_title[tnorm].append(rec.rel)

    exact_duplicates = [
        {"files": sorted(paths)}
        for paths in by_hash.values()
        if len(paths) > 1
    ]
    exact_duplicates.sort(key=lambda x: (-len(x["files"]), x["files"][0]))

    title_collisions = [
        {"title": title, "files": sorted(paths)}
        for title, paths in by_title.items()
        if len(paths) > 1
    ]
    title_collisions.sort(key=lambda x: (-len(x["files"]), x["title"]))

    # 4. Git verification-pin drift (verified-at / verified_at / verified_commit)
    stale_verified_pins: list[dict] = []
    if is_git:
        sha_cache: dict[str, tuple[bool, int | None]] = {}
        for rec in active_records:
            pin = (
                rec.frontmatter.get("verified-at")
                or rec.frontmatter.get("verified_at")
                or rec.frontmatter.get("verified_commit")
            )
            if not pin or not SHA_RE.match(pin):
                continue
            if pin not in sha_cache:
                rc, out = run_git(root, ["rev-list", "--count", f"{pin}..HEAD"])
                if rc == 0 and out.isdigit():
                    sha_cache[pin] = (True, int(out))
                else:
                    sha_cache[pin] = (False, None)
            reachable, behind = sha_cache[pin]
            if not reachable:
                stale_verified_pins.append(
                    {"path": rec.rel, "sha": pin[:10], "status": "unreachable", "commits_behind": None}
                )
            elif behind is not None and behind >= min_pin_lag:
                stale_verified_pins.append(
                    {"path": rec.rel, "sha": pin[:10], "status": "lagging", "commits_behind": behind}
                )
        stale_verified_pins.sort(
            key=lambda x: (0 if x["status"] == "unreachable" else 1, -(x["commits_behind"] or 0), x["path"])
        )

    # 5. Unreferenced mockup / prototype directories
    unreferenced_artifact_dirs: list[dict] = []
    if artifact_dirs:
        scoped_artifacts = [
            d for d in artifact_dirs if matches_scopes(d.relative_to(root).as_posix(), scopes)
        ]
        if scoped_artifacts:
            corpus_chunks: list[tuple[str, str]] = []
            for rec in records:
                if rec.passive:
                    continue
                try:
                    corpus_chunks.append((rec.rel, rec.path.read_text(encoding="utf-8", errors="ignore")))
                except OSError:
                    continue
            for adir in sorted(scoped_artifacts):
                arel = adir.relative_to(root).as_posix()
                name = adir.name
                referenced = any(
                    (not rel.startswith(arel + "/")) and (name in txt)
                    for rel, txt in corpus_chunks
                )
                if not referenced:
                    files_in = [p for p in adir.rglob("*") if p.is_file() and not p.name.startswith(".")]
                    latest_mtime = max((p.stat().st_mtime for p in files_in), default=adir.stat().st_mtime)
                    unreferenced_artifact_dirs.append(
                        {
                            "path": arel,
                            "file_count": len(files_in),
                            "age_days": int((now - latest_mtime) / 86400),
                        }
                    )
            unreferenced_artifact_dirs.sort(key=lambda x: (-x["age_days"], -x["file_count"], x["path"]))

    # Build ranked top_findings summary (highest leverage first, grouped per file for links)
    top_findings: list[dict] = []
    for item in stale_verified_pins[:8]:
        detail = (
            f"verified-at {item['sha']} is unreachable in Git history"
            if item["status"] == "unreachable"
            else f"verified-at {item['sha']} is {item['commits_behind']} commits behind HEAD"
        )
        top_findings.append({"priority": "high", "class": "truth-drift", "target": item["path"], "detail": detail})
    for item in stage_archived_in_active[:6]:
        suffix = "with superseded_by but full body" if item["has_superseded_by"] else "without superseded_by"
        top_findings.append(
            {
                "priority": "high",
                "class": "zombie-surface",
                "target": item["path"],
                "detail": f"stage: archived in active dir ({item['body_lines']} lines, {suffix}, {item['age_days']}d)",
            }
        )
    for item in done_tasks_in_active[:6]:
        top_findings.append(
            {
                "priority": "high",
                "class": "zombie-surface",
                "target": item["path"],
                "detail": f"status: {item['status']} still in active task directory ({item['age_days']}d)",
            }
        )
    for item in exact_duplicates[:4]:
        top_findings.append(
            {
                "priority": "high",
                "class": "authority-collision",
                "target": item["files"][0],
                "detail": f"exact body duplicate with {len(item['files']) - 1} sibling(s): {', '.join(item['files'][1:3])}",
            }
        )
    for item in broken_link_groups[:8]:
        plural = f"{item['count']} broken links" if item["count"] > 1 else "1 broken link"
        top_findings.append(
            {
                "priority": "medium",
                "class": "navigation-break",
                "target": f"{item['source']}:{item['first_line']}",
                "detail": f"{plural} ({item['sample_kind']} -> {item['sample_target']})",
            }
        )
    for item in unreferenced_artifact_dirs[:8]:
        top_findings.append(
            {
                "priority": "medium",
                "class": "zombie-surface",
                "target": item["path"],
                "detail": f"unreferenced artifact dir ({item['file_count']} files, {item['age_days']}d old)",
            }
        )
    for item in title_collisions[:4]:
        top_findings.append(
            {
                "priority": "medium",
                "class": "authority-collision",
                "target": item["files"][0],
                "detail": f"shared active title '{item['title']}' across {len(item['files'])} files",
            }
        )
    for item in stale_drafts[:5]:
        top_findings.append(
            {
                "priority": "low",
                "class": "zombie-surface",
                "target": item["path"],
                "detail": f"stage: draft unchanged for {item['age_days']}d",
            }
        )

    surface_kind = "git-repository" if is_git else "knowledge-base"
    if not is_git and wikilink_count > 0:
        surface_kind = "wikilink-knowledge-base"

    elapsed_ms = int((time.monotonic() - started) * 1000)
    return {
        "root": str(root),
        "surface_kind": surface_kind,
        "scopes": scopes or ["(all active)"],
        "elapsed_ms": elapsed_ms,
        "inventory": {
            "total_markdown": len(records),
            "active_scanned": len(active_records),
            "passive_excluded": len(records) - len(active_records),
            "compat_stubs_skipped": compat_stubs_skipped,
            "uncreated_bare_wikilinks": uncreated_bare_wikilinks,
            "top_directories": dict(sorted(dir_counts.items(), key=lambda x: -x[1])[:12]),
            "links_checked": {"markdown": mdlink_count, "wikilinks": wikilink_count},
        },
        "existing_guards": detect_existing_guards(root),
        "counts": {
            "stale_verified_pins": len(stale_verified_pins),
            "stage_archived_in_active": len(stage_archived_in_active),
            "done_tasks_in_active": len(done_tasks_in_active),
            "broken_link_files": len(broken_link_groups),
            "broken_links": len(broken_links),
            "exact_duplicates": len(exact_duplicates),
            "title_collisions": len(title_collisions),
            "unreferenced_artifact_dirs": len(unreferenced_artifact_dirs),
            "stale_drafts": len(stale_drafts),
        },
        "signals": {
            "stale_verified_pins": stale_verified_pins,
            "stage_archived_in_active": stage_archived_in_active,
            "done_tasks_in_active": done_tasks_in_active,
            "broken_link_groups": broken_link_groups,
            "broken_links": broken_links,
            "exact_duplicates": exact_duplicates,
            "title_collisions": title_collisions,
            "unreferenced_artifact_dirs": unreferenced_artifact_dirs,
            "stale_drafts": stale_drafts,
        },
        "top_findings": top_findings,
    }


def render_text(result: dict, top_n: int) -> str:
    inv = result["inventory"]
    counts = result["counts"]
    out: list[str] = [
        f"docs-audit signal probe ({result['surface_kind']}, {result['elapsed_ms']} ms)",
        f"Scope: {', '.join(result['scopes'])} | Active md: {inv['active_scanned']} / {inv['total_markdown']} total "
        f"(passive/excluded: {inv['passive_excluded']}, compat stubs skipped: {inv['compat_stubs_skipped']})",
        f"Links scanned: {inv['links_checked']['markdown']} markdown, {inv['links_checked']['wikilinks']} wikilinks "
        f"(uncreated bare topic stubs skipped: {inv['uncreated_bare_wikilinks']})",
    ]
    if result["existing_guards"]:
        out.append("Existing guards: " + ", ".join(result["existing_guards"][:10]))
    else:
        out.append("Existing guards: none detected")

    out.append(
        "Counts: "
        + ", ".join(f"{k}={v}" for k, v in counts.items() if v > 0)
        if any(counts.values())
        else "Counts: 0 signals (clean)"
    )

    if result["top_findings"]:
        out.append("")
        out.append(f"Top candidate findings (showing up to {top_n}):")
        for idx, item in enumerate(result["top_findings"][:top_n], start=1):
            out.append(f"  {idx:2d}. [{item['priority']}] ({item['class']}) {item['target']} — {item['detail']}")

    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only documentation entropy signal probe.")
    parser.add_argument("root", nargs="?", default=".", help="Target repository or knowledge-base root")
    parser.add_argument("--scope", action="append", default=[], help="Relative subdirectory to scan (repeatable)")
    parser.add_argument("--exclude", action="append", default=[], help="Extra directory name to treat as passive")
    parser.add_argument("--stale-draft-days", type=int, default=30, help="Age threshold for stage: draft alerts")
    parser.add_argument("--min-pin-lag", type=int, default=50, help="Commit-lag threshold for verified-at pins")
    parser.add_argument("--top", type=int, default=15, help="Max top findings to display in text mode")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Output format")
    parser.add_argument("--no-git", action="store_true", help="Skip Git history queries")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.is_dir():
        print(f"doc_signals: target directory not found: {root}", file=sys.stderr)
        return 2

    result = scan_tree(
        root=root,
        scopes=args.scope,
        extra_excludes=args.exclude,
        stale_draft_days=args.stale_draft_days,
        min_pin_lag=args.min_pin_lag,
        use_git=not args.no_git,
    )
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result, args.top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
