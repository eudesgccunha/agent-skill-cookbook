#!/usr/bin/env python3
"""Check the guide: links, anchors, verification lines and scenario pages.

Usage: python3 scripts/check.py [--root DIR] [--max-age-days N]
Exit code 1 if any check fails. Standard library only.
"""
import argparse, datetime, pathlib, re, sys

LEVELS = {"tested", "read", "web"}
STATUS = re.compile(r"> Last verified: (\d{4}-\d{2}-\d{2}) · Level: (\w+) · Basis: .+")
EXEMPT = ("README.md", "CONTRIBUTING.md", "SCOPE.md", "SECURITY.md")
SCENARIO_PARTS = ("Goal:", "Harness notes:", "Done when")
# Names in backticks inside scenarios that are not skills.
NOT_SKILLS = {"dataviz", "kubeconform", "latest"}
NAME = re.compile(r"`([a-z]+(?:-[a-z]+)*)`")


def slug(heading: str) -> str:
    h = re.sub(r"[`*]", "", heading.strip().lower())
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", h))


def prose(text: str) -> str:
    """Return the text without fenced code blocks."""
    kept, fence = [], None
    for line in text.split("\n"):
        mark = line.lstrip()[:3]
        if fence is None and mark in ("```", "~~~"):
            fence = mark
        elif fence is not None:
            if mark == fence:
                fence = None
        else:
            kept.append(line)
    return "\n".join(kept)


def check_links(root: pathlib.Path, page: pathlib.Path, text: str) -> list[str]:
    found = []
    rel = page.relative_to(root)
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        target = m.group(1)
        if target.startswith(("http", "mailto")):
            continue
        path, _, anchor = target.partition("#")
        linked = (page.parent / path).resolve() if path else page
        if not linked.exists():
            found.append(f"BROKEN  {rel} -> {target}")
        elif anchor and linked.suffix == ".md":
            body = prose(linked.read_text(encoding="utf-8"))
            if anchor not in {slug(l.lstrip("#")) for l in body.split("\n") if l.startswith("#")}:
                found.append(f"ANCHOR  {rel} -> {target}")
    return found


def check_status(rel: pathlib.Path, text: str, max_age: int | None) -> list[str]:
    lines = [l for l in text.split("\n") if l.startswith("> Last verified")]
    if not lines:
        return [f"STATUS  {rel}: missing 'Last verified' line"]
    found = []
    for line in lines:
        m = STATUS.fullmatch(line)
        if not m:
            found.append(f"STATUS  {rel}: malformed line: {line}")
            continue
        if m.group(2) not in LEVELS:
            found.append(f"LEVEL   {rel}: level must be one of {sorted(LEVELS)}")
        try:
            age = (datetime.date.today() - datetime.date.fromisoformat(m.group(1))).days
        except ValueError:
            found.append(f"STATUS  {rel}: not a date: {m.group(1)}")
            continue
        if max_age is not None and age > max_age:
            found.append(f"STALE   {rel}: verified {age} days ago")
    return found


def check_scenario(rel: pathlib.Path, text: str, catalog: set[str]) -> list[str]:
    found = [f"SCENARIO {rel}: missing '{part}'" for part in SCENARIO_PARTS if part not in text]
    unknown = sorted(set(NAME.findall(text)) - catalog - NOT_SKILLS)
    found += [f"SKILL   {rel}: `{name}` is not in skills/README.md" for name in unknown]
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the guide.")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).parent.parent)
    parser.add_argument("--max-age-days", type=int)
    args = parser.parse_args()
    root = args.root.resolve()
    catalog_page = root / "skills/README.md"
    catalog = set(NAME.findall(prose(catalog_page.read_text(encoding="utf-8")))) if catalog_page.exists() else set()
    found = []
    for page in sorted(root.rglob("*.md")):
        rel = page.relative_to(root)
        if ".git" in rel.parts or ".github" in rel.parts:
            continue
        text = prose(page.read_text(encoding="utf-8"))
        found += check_links(root, page, text)
        if str(rel) in EXEMPT:
            continue
        found += check_status(rel, text, args.max_age_days)
        if rel.parts[0] == "scenarios" and rel.name != "README.md":
            found += check_scenario(rel, text, catalog)
    for line in found:
        print(line)
    print("PASS" if not found else f"FAIL ({len(found)})")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
