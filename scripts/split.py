#!/usr/bin/env python3
"""Split index.html back into days/*.html and templates/page.html.

Used for the one-time migration, and to recover if index.html was edited
directly (build.py refuses to overwrite such edits). After splitting, run
build.py and confirm `git diff index.html` is empty.

Usage: python3 scripts/split.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAY_RE = re.compile(r"<!-- day:(\d{4}-\d{2}-\d{2}) -->\n(.*?)\n<!-- /day:\1 -->\n", re.S)
NAV_RE = re.compile(r"<!-- nav -->.*?<!-- /nav -->", re.S)
BUILT_RE = re.compile(r"<!-- built by scripts/build\.py.*?-->\n")


def main() -> int:
    html = BUILT_RE.sub("", (ROOT / "index.html").read_text())
    days = DAY_RE.findall(html)
    if not days:
        print("ERROR: no <!-- day:YYYY-MM-DD --> blocks found", file=sys.stderr)
        return 1

    first = DAY_RE.search(html).start()
    last = list(DAY_RE.finditer(html))[-1].end()
    template = html[:first] + "{{DAYS}}" + html[last:]
    template, n = NAV_RE.subn("<!-- nav -->{{NAV}}<!-- /nav -->", template)
    if n != 1:
        print("ERROR: expected exactly one <!-- nav --> block", file=sys.stderr)
        return 1

    (ROOT / "days").mkdir(exist_ok=True)
    for date, body in days:
        (ROOT / "days" / f"{date}.html").write_text(body + "\n")
    (ROOT / "templates").mkdir(exist_ok=True)
    (ROOT / "templates" / "page.html").write_text(template)
    print(f"split {len(days)} day(s): {days[-1][0]} .. {days[0][0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
