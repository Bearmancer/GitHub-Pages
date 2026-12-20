"""Rebuild the home page and site feed from the published pages.

uv run build.py          write index.html and assets/course-index.js
uv run build.py --check  fail on stale output, broken local links or course table drift
"""

import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
HUB = ROOT / "index.html"
FEED = ROOT / "assets" / "course-index.js"


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def formatted(path: Path, text: str) -> str:
    tool = shutil.which("dprint")
    if not tool:
        sys.exit("dprint is not on PATH; build.py formats its output with it")
    done = subprocess.run([tool, "fmt", "--stdin", str(path)], input=text.encode("utf-8"), capture_output=True)
    if done.returncode:
        sys.exit(f"dprint failed on {path.name}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8").replace("\r\n", "\n")


def heading(page: Path) -> str:
    match = re.search(r"<h1[^>]*>(.*?)</h1>", read(page), re.S)
    if not match:
        sys.exit(f"no <h1>: {page.relative_to(ROOT)}")
    return " ".join(html.unescape(match[1]).split())


def meta(page: Path, name: str) -> str | None:
    match = re.search(rf'<meta\s+name="{name}"\s+content="([^"]*)"', read(page))
    return html.unescape(match[1]) if match else None


def entry(page: Path, ident: str) -> dict:
    return {"id": ident, "label": heading(page), "href": page.relative_to(ROOT).as_posix()}


def lesson(page: Path) -> dict:
    """Feed entry for one chapter: course lessons are 01-ch1-slug.html, teach lessons are 0001-slug.html."""
    learn = re.match(r"(\d+)-(ch\d+)-", page.name)
    teach = re.match(r"(\d{4})-", page.name)
    if learn:
        item = entry(page, learn[2])
    elif teach:
        item = entry(page, f"ch{int(teach[1])}")
    else:
        sys.exit(f"lesson name must look like 01-ch1-slug.html (course) or 0001-slug.html (teach): {page.relative_to(ROOT)}")
    item["label"] = f"{int(teach[1] if teach else learn[1])} · {item['label']}"
    return item


def pieces() -> list[tuple[str, dict]]:
    """(subject, feed entry) for each course or teach piece, then each listed answer."""
    found = []
    for index in sorted(ROOT.glob("*/index.html")):
        folder = index.parent
        item = entry(index, folder.name)
        item["chapters"] = [lesson(p) for p in sorted(folder.glob("lessons/*.html"))]
        found.append((meta(index, "subject") or "Other", item))
    for page in sorted(ROOT.glob("answers/*.html")):
        if meta(page, "robots") != "noindex":
            found.append((meta(page, "subject") or "Other", entry(page, page.stem)))
    return found


def render_feed(found: list[tuple[str, dict]]) -> str:
    rows = [json.dumps(item, ensure_ascii=False) for _, item in found]
    return "window.COURSE_INDEX = [\n" + ",\n".join(rows) + "\n];\n"


def render_hub(found: list[tuple[str, dict]]) -> str:
    sections = []
    for subject in sorted({s for s, _ in found}):
        items = sorted((i for s, i in found if s == subject), key=lambda i: i["label"])
        rows = "".join(f'<tr><td>{n}</td><td><a href="{item["href"]}">{html.escape(item["label"], quote=False)}</a></td></tr>' for n, item in enumerate(items, 1))
        sections.append(f'<h2 class="subject-heading">{html.escape(subject)}</h2>\n<table class="hub-table numbered"><tr><th>#</th><th>Topic</th></tr>{rows}</table>\n')
    new, count = re.subn(
        r"(<h1>Index</h1>\n).*?(?=[ \t]*<script src=)",
        lambda m: m[1] + "".join(sections),
        read(HUB),
        flags=re.S,
    )
    if count != 1:
        sys.exit("index.html: cannot find the block between <h1>Index</h1> and the scripts")
    return new


def broken_links() -> list[str]:
    broken = []
    for page in ROOT.rglob("*.html"):
        if ROOT / "assets" in page.parents:
            continue  # assets/*.html are templates (lesson.stencil.html), not published pages
        for link in re.findall(r'\s(?:href|src)="([^"#?]+)', read(page)):
            if re.match(r"[a-z]+:|//", link):
                continue
            if not (page.parent / link).exists():
                broken.append(f"broken link: {page.relative_to(ROOT).as_posix()} -> {link}")
    return broken


def stale_courses() -> list[str]:
    text = read(ROOT / "CLAUDE.md")
    listed: set[str] = set()
    for section in ("Courses", "Teach pages"):
        match = re.search(rf"^## {section}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not match:
            return [f"CLAUDE.md: missing {section} section"]
        listed |= set(re.findall(r"^\|\s*`([^`/]+)/`", match[1], re.M))
    present = {index.parent.name for index in ROOT.glob("*/index.html")}
    return [f"CLAUDE.md: stale course row: {name}/" for name in sorted(listed - present)] + [f"CLAUDE.md: missing course row: {name}/" for name in sorted(present - listed)]


def main() -> None:
    found = pieces()
    outputs = {FEED: formatted(FEED, render_feed(found)), HUB: formatted(HUB, render_hub(found))}
    check = "--check" in sys.argv[1:]
    problems = stale_courses()
    for path, text in outputs.items():
        if read(path) == text:
            continue
        if check:
            problems.append(f"stale: {path.relative_to(ROOT).as_posix()} (run: uv run build.py)")
        else:
            path.write_bytes(text.encode("utf-8"))
            print(f"wrote {path.relative_to(ROOT).as_posix()}")
    problems += broken_links()
    if problems:
        sys.exit("\n".join(problems))
    print(f"ok: {len(found)} pieces")


if __name__ == "__main__":
    main()
