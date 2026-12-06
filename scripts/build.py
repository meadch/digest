#!/usr/bin/env python3
"""Build index.html (the GitHub Pages site) from days/*.html + templates/page.html.

Each day file is days/YYYY-MM-DD.html holding that day's whole block:
<div class="day" id="d-YYYY-MM-DD"> ... </div>. Images live in img/ and are
referenced as img/<name>.webp.

Refuses to overwrite index.html if it was edited by hand since the last build
(run scripts/split.py first to pull those edits into days/).

Usage: python3 scripts/build.py [--check] [--force]
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "index.html"
STAMP = ROOT / ".last-build"
DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
IMG_RE = re.compile(r'src="(img/[^"]+)"')
BANNER = "<!-- built by scripts/build.py from days/ and templates/page.html; do not edit by hand -->\n"


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def main() -> int:
    check_only, force = "--check" in sys.argv, "--force" in sys.argv
    template = (ROOT / "templates/page.html").read_text()
    days = sorted(
        (p for p in (ROOT / "days").glob("*.html") if DAY_RE.match(p.stem)),
        key=lambda p: p.stem,
        reverse=True,
    )

    errors, blocks, nav = [], [], []
    for p in days:
        body = p.read_text().rstrip("\n")
        if f'id="d-{p.stem}"' not in body:
            errors.append(f'{p.name}: must contain <div class="day" id="d-{p.stem}">')
        if "data:image" in body:
            errors.append(f"{p.name}: embedded base64 image; save it as a file in img/")
        for src in IMG_RE.findall(body):
            if not (ROOT / src).is_file():
                errors.append(f"{p.name}: missing image {src}")
        y, m, d = p.stem.split("-")
        month = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1]
        nav.append(f'<a href="#d-{p.stem}">{month} {int(d)}</a>')
        blocks.append(f"<!-- day:{p.stem} -->\n{body}\n<!-- /day:{p.stem} -->\n")

    ids = re.findall(r'id="(sn-[^"]+)"', "".join(blocks))
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        errors.append(f"duplicate sidenote ids: {', '.join(dupes)}")

    if OUT.exists() and STAMP.exists() and not force:
        if sha(OUT.read_text()) != STAMP.read_text().strip():
            errors.append("index.html was edited by hand since the last build. "
                          "Run scripts/split.py to pull those edits into days/, then build again.")

    html = template.replace("{{NAV}}", " · ".join(nav)).replace("{{DAYS}}", "".join(blocks))
    html = html.replace("<html", BANNER + "<html", 1) if BANNER not in html else html

    for e in errors:
        print("ERROR:", e, file=sys.stderr)
    if errors:
        return 1
    if not check_only:
        OUT.write_text(html)
        STAMP.write_text(sha(html) + "\n")
    print(f"ok: {len(days)} day(s)" + ("" if check_only else " -> index.html"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
