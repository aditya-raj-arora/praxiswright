#!/usr/bin/env python3
"""List requirements that no design, code or test mentions.

Reads requirements.md, then looks for each requirement ID in the project.
It only reads files: no network calls, nothing written, nothing installed.

Usage:
  python trace_check.py [--root DIR] [--requirements FILE] [--prefix BR,F] [--json]

A requirement is a heading or a table row that starts with its ID:

  ### REQ-001: Reset a forgotten password      | ID | Requirement | Status |
  - Status: Agreed                             | REQ-001 | Reset ... | Agreed |
  - Code: `src/auth/reset.py`   (optional)

Exit code: 0 = no gaps, 1 = something to look at, 2 = could not run.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

DEFAULT_PREFIXES = ["REQ", "NFR", "FR", "BR"]
UNCHECKED = {"proposed", "deferred", "dropped"}
MAX_BYTES = 1_000_000
SKIP_DIRS = {
    ".git", ".hg", ".svn", ".idea", ".vscode", ".next", ".tox", ".venv", "venv", "env",
    "node_modules", "vendor", "dist", "build", "target", "coverage", "htmlcov", "__pycache__",
}
CODE_EXT = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".java", ".kt", ".kts",
    ".scala", ".c", ".h", ".cc", ".cpp", ".hpp", ".ino", ".cs", ".go", ".rs", ".rb", ".php", ".swift",
    ".m", ".dart", ".r", ".jl", ".lua", ".pl", ".ex", ".exs", ".sql", ".sh", ".ps1", ".html", ".css",
    ".scss", ".tf", ".yaml", ".yml", ".ipynb",
}
TEST_DIRS = {"test", "tests", "__tests__", "spec", "specs", "e2e", "cypress"}
DOC_EXT = {".md", ".rst", ".txt", ".adoc"}


def read_text(path):
    """Return a file's text, coping with the encodings Windows editors produce."""
    raw = path.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8-sig", errors="replace")


class IdFinder:
    """Finds IDs such as REQ-012.

    Separated IDs match loosely (REQ-1, REQ-001 and test_req_001 are the same).
    IDs with no separator, such as F1.1, match only exactly, because F1 is also
    part of colours, key names and ordinary words.
    """

    def __init__(self, prefixes):
        names = "|".join(sorted((re.escape(p) for p in prefixes), key=len, reverse=True))
        number = r"(\d+(?:\.\d+)*)(?![A-Za-z0-9])"
        self.loose = re.compile(rf"(?<![A-Za-z0-9])({names})[-_]{number}", re.I)
        self.exact = re.compile(rf"(?<![A-Za-z0-9#])({names}){number}")

    @staticmethod
    def key(match, separated):
        numbers = tuple(int(n) for n in match.group(2).split("."))
        prefix = match.group(1)
        return (prefix.upper() if separated else prefix, numbers, separated)

    def at_start(self, text):
        for pattern, separated in ((self.loose, True), (self.exact, False)):
            match = pattern.match(text)
            if match:
                return self.key(match, separated), match.group(0), text[match.end():]
        return None

    def all(self, text):
        for pattern, separated in ((self.loose, True), (self.exact, False)):
            for match in pattern.finditer(text):
                yield self.key(match, separated), match.group(0)


def clean(text):
    return text.strip().strip("*`").strip()


def split_row(line):
    return [clean(c) for c in line.strip().strip("|").split("|")]


def parse_requirements(text, finder):
    """Return (requirements, duplicate ids)."""
    found, duplicates = {}, []
    current = header = fence = None

    def add(start, title, fields, form):
        """Record a requirement. A summary table plus one heading each is fine; the same form twice is not."""
        key, shown, _ = start
        if key not in found:
            found[key] = {"id": shown, "title": title, "fields": fields, "forms": {form}}
        elif form in found[key]["forms"]:
            duplicates.append(found[key]["id"])
            return None
        else:
            found[key]["forms"].add(form)
            found[key]["fields"].update(fields)
        return found[key]

    for line in text.splitlines():
        stripped = line.strip()
        marker = re.match(r"(`{3,}(?!.*`)|~{3,})(.*)", stripped)
        if fence:  # ends only at a line with the same mark, at least as long, and nothing after it
            if marker and marker.group(1).startswith(fence) and not marker.group(2):
                fence = None
            continue
        if marker:
            fence = marker.group(1)
            continue

        heading = re.match(r"#{1,6}\s+(.*)", stripped)
        if heading:
            header = None
            start = finder.at_start(clean(heading.group(1)))
            current = add(start, clean(start[2].lstrip(" :.-\u2013\u2014*")), {}, "heading") if start else None
        elif stripped.startswith("|"):
            cells = split_row(stripped)
            start = finder.at_start(cells[0]) if cells else None
            if start and not start[2]:
                names = header or []
                fields = dict(zip(names[1:], cells[1:]))
                add(start, cells[1] if len(cells) > 1 else "", fields, "table")
            elif header is None and not start:
                header = [c.lower() for c in cells]
        else:
            if not stripped:
                header = None
            field = re.match(r"[-*+]\s+\**([A-Za-z ]+?)\**\s*:\**\s*(.*)", stripped)
            if field and current:
                current["fields"][field.group(1).lower()] = field.group(2)
    return found, duplicates


def classify(path):
    """Say whether a file counts as design, plan, test, code or nothing."""
    name, ext = path.name.lower(), path.suffix.lower()
    folders = {p.lower() for p in path.parts[:-1]}
    if ext in DOC_EXT:
        if name.startswith(("test-plan", "test_plan")):
            return "plan"
        if folders & {"adr", "adrs", "decisions"} or re.search(r"design|architecture|threats", name):
            return "design"
        return None
    if ext not in CODE_EXT:
        return None
    if folders & TEST_DIRS or re.search(r"^test_|_test\.|\.test\.|\.spec\.|tests?\.(java|kt|cs|swift)$", name):
        return "test"
    return "code"


def project_files(root):
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(names):
            path = Path(folder, name)
            kind = classify(path.relative_to(root))
            if not kind:
                continue
            try:
                if path.is_file() and path.stat().st_size <= MAX_BYTES:
                    yield path, kind, read_text(path)
            except OSError:
                continue


def code_links(value):
    """Split a Code field into paths, dropping line numbers."""
    for part in re.split(r"[,;]", value):
        path = re.sub(r"(:\d+(-\d+)?|#.*)$", "", clean(part))
        if path and path.lower() not in {"-", "none", "tbd"}:
            yield path


def check(root, req_file, prefixes):
    finder = IdFinder(prefixes)
    reqs, duplicates = parse_requirements(read_text(req_file), finder)
    if not reqs:
        raise ValueError(
            f"No requirements found in {req_file}. Expected headings or table rows that start with an ID "
            f"such as {prefixes[0]}-001. For another style, use --prefix."
        )

    seen = {key: {"design": set(), "plan": set(), "test": set(), "code": set()} for key in reqs}
    unknown, has_design = {}, False
    for path, kind, text in project_files(root):
        if path.resolve() == req_file.resolve():
            continue
        has_design = has_design or (kind == "design" and "threats" not in path.name.lower())
        where = path.relative_to(root).as_posix()
        for key, shown in finder.all(text):
            if key in seen:
                seen[key][kind].add(where)
            elif key[2]:
                unknown.setdefault(key, {"id": shown.upper(), "files": set()})["files"].add(where)

    rows, stale = [], []
    for key, item in reqs.items():
        links = seen[key]
        for path in code_links(item["fields"].get("code", "")):
            if (root / path).exists():
                links["code"].add(path)
            else:
                stale.append({"id": item["id"], "path": path})
        status = clean(item["fields"].get("status", "")) or "Not set"
        checked = status.lower() not in UNCHECKED
        tested = links["test"] or links["plan"]
        missing = []
        if checked:
            missing += ["design"] if has_design and not links["design"] else []
            # A quality such as speed has no single place in the code, so only its test is required.
            missing += [] if links["code"] or key[0].upper() == "NFR" else ["code"]
            missing += [] if tested else ["test"]
        rows.append({
            "id": item["id"], "title": item["title"], "status": status,
            "priority": clean(item["fields"].get("priority", "")), "checked": checked,
            "missing": missing, "plan_only": bool(links["plan"] and not links["test"]),
            "design": sorted(links["design"]), "code": sorted(links["code"]),
            "tests": sorted(links["test"] or links["plan"]),
        })
    return {
        "requirements": rows,
        "duplicates": sorted(set(duplicates)),
        "unknown": [{"id": u["id"], "files": sorted(u["files"])} for _, u in sorted(unknown.items())],
        "stale_links": stale,
        "nothing_agreed": not any(r["checked"] for r in rows),
    }


def needs_attention(report):
    return bool(
        any(r["missing"] for r in report["requirements"]) or report["duplicates"]
        or report["unknown"] or report["stale_links"] or report["nothing_agreed"]
    )


def print_text(report):
    rows = report["requirements"]
    active = [r for r in rows if r["checked"]]
    gaps = [r for r in active if r["missing"]]
    print(f"{len(rows)} requirements: {len(active)} checked, {len(rows) - len(active)} not checked "
          "(proposed, deferred or dropped)")
    if report["nothing_agreed"]:
        print("\nNo requirement is agreed yet, so there was nothing to check.")
    if gaps:
        print("\nGaps:")
        for r in gaps:
            print(f"  {r['id']}  missing {', '.join(r['missing'])}  - {r['title']}")
    planned = [r["id"] for r in active if r["plan_only"]]
    if planned:
        print(f"\nIn the test plan, but no test file names them: {', '.join(planned)}")
    for u in report["unknown"]:
        print(f"\nUnknown ID {u['id']} in {', '.join(u['files'])}")
    for d in report["duplicates"]:
        print(f"\nDuplicate ID {d} in the requirements file")
    for s in report["stale_links"]:
        print(f"\n{s['id']} points to a file that does not exist: {s['path']}")
    if not needs_attention(report):
        print("\nEvery checked requirement is linked to a test, and every feature to code.")
    print("\nA link shows that a file names the requirement, not that the work is correct.")


def main():
    parser = argparse.ArgumentParser(description="List requirements that no design, code or test mentions.")
    parser.add_argument("--root", default=".", help="project folder (default: current folder)")
    parser.add_argument("--requirements", help="default: docs/engineering/requirements.md under the root")
    parser.add_argument("--prefix", help="ID prefixes, comma separated (default: %s)" % ",".join(DEFAULT_PREFIXES))
    parser.add_argument("--json", action="store_true", help="print the full result as JSON")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")

    root = Path(args.root)
    req_file = Path(args.requirements) if args.requirements else root / "docs/engineering/requirements.md"
    prefixes = [p.strip().rstrip("-_") for p in (args.prefix or "").split(",") if p.strip()] or DEFAULT_PREFIXES
    if not req_file.is_file():
        print(f"Cannot find {req_file}. Use --requirements to give its path.", file=sys.stderr)
        return 2
    try:
        report = check(root, req_file, prefixes)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_text(report)
    return 1 if needs_attention(report) else 0


if __name__ == "__main__":
    sys.exit(main())
