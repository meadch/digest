# Digest

A digest of the X list "Worth My Time", published at
**https://meadch.github.io/digest/** (GitHub Pages, `main`, root).
Agent instructions are in `CLAUDE.md`.

## Machines

| Machine | Role |
|---|---|
| **Studio** (always on) | Runs the passes each day |
| **Framework** | Development: template, scripts, process changes |

Both clone this repo, `git pull` before working and push when done. Running a
pass needs Chrome signed in to x.com with Claude in Chrome, and Claude Code
started with `claude --chrome` in this folder.

## Build

```bash
python3 scripts/build.py          # days/ + templates/page.html -> index.html
python3 scripts/build.py --check  # validate only
```

Python 3 standard library only, so nothing to install.
