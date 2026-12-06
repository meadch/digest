# Digest

A digest of posts from Charlie's X list **"Worth My Time"**, published as a public
GitHub Pages site: https://meadch.github.io/digest/ (this repo, `main`, root).
The Studio (always on) runs the passes each day. The Framework is used for
development. Both work on this repo: **`git pull` before starting, push when done.**

## Layout

- `days/YYYY-MM-DD.html`: the whole block for one day, `<div class="day" id="d-YYYY-MM-DD">` … `</div>`.
- `img/*.webp`: screenshots of cited posts, referenced as `img/<name>.webp`.
- `templates/page.html`: page shell, CSS, and the two side panels (MEDIA front pages, AI 2027 notes).
- `index.html`: **build output, served by Pages. Never edit it by hand.**
- `scripts/build.py`: builds `index.html` (`--check` validates only).
- `scripts/split.py`: rebuilds `days/` and the template from `index.html`. Use it only to recover hand edits.

## A pass

1. `git pull`.
2. Read the newest day file to find where the last pass ended (its time is in the day-foot).
3. Open the "Worth My Time" list on x.com with Claude in Chrome. Review posts since then;
   open threads and quoted posts when the point depends on them.
4. Edit `days/<today>.html`, creating it on the first pass of a day:
   - Add the new pass **at the top** of the day, under the day heading, as a
     `<section>` with `<h2>` named for the time of day (Morning, Midday, Afternoon,
     Evening, Evening and overnight), then `<h3>Voices</h3>` and/or `<h3>Items</h3>`.
   - Add a line to the day's single `<section class="day-foot">` at the bottom:
     "<Pass> read at about H:MM AM ET, covering posts since H:MM PM ET <day>."
5. Save each cited post's screenshot to `img/` as WebP (crop to the post, ~470px wide)
   and show it beneath its item: `<figure class="tweet"><img src="img/<name>.webp" alt="…" width="…" height="…" loading="lazy"></figure>`.
6. If the MEDIA or AI 2027 panel needs today's entry, edit it in `templates/page.html`.
7. `python3 scripts/build.py`. Fix any errors.
8. Commit (`Dec 7 morning pass`, etc.) and `git push`. Pages republishes within a minute or two.

Copy the structure of the most recent day file; it's the reference for markup.

## Conventions

- Sidenotes: `sn-YYYYMMDD-<letter><n>`, unique across the page. Letters already in
  use: `v` (voices), `i` (items), `m`, `e`, `a`, `b`, `n`, `p`. Pick a fresh one when in doubt.
- Day heading: `<h2 class="day-head">Sunday, December 6, 2026</h2>`.
- No base64 images in day files. The build rejects them.

## Voice and accuracy

- Quiet and scholarly. A printed page of notes, not a newsletter. No hype, no emoji.
- Quote exactly. Say when something is a repost, a reply or a quote-post.
- Note when someone discloses an interest (investments, employer).
- Claims without a primary source get a numbered sidenote; don't settle them in the main text.
- Leave out what isn't worth the reader's time. Saying a pass was quiet is fine.

## If the build says index.html was edited by hand

Something edited `index.html` directly (probably an old-style pass). Run
`python3 scripts/split.py`, then `python3 scripts/build.py`, check `git diff`, then commit.
