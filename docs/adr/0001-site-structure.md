# 0001. One directory per published piece behind a hub index

## Status

Accepted.

## Context

The site publishes independent pieces (courses, teach workspaces, findings, verdicts) that must stay linkable and self-contained.

## Decision

- Each published piece lives in its own top-level directory (for example `kant-ethics/`), or as a page under `answers/` for short findings and verdicts.
- The root `index.html` is the hub that links every piece. Search-excluded verdict pages (`<meta name="robots" content="noindex">`) are deliberately kept off the hub and out of the feed (`assets/course-index.js`); they are served by direct link.
- Shared styles and scripts live in `assets/`; pieces do not copy them. `assets/shell.js` renders the shared A-bar header with its font list, and fills the topic and chapter pickers from `assets/course-index.js`; pages keep only an empty `<header class="A-bar"></header>` mount point.
- The pages are the only source of truth, so no doc lists the pieces. `uv run build.py` generates the hub tables and `assets/course-index.js`, the one site feed behind every topic and chapter picker; neither is edited by hand, and pieces carry no manifest of their own.
- The generator reads a piece's name from its `<h1>`, its hub section from `<meta name="subject">` (`Other` when absent), and chapter order from lesson filenames (`01-ch1-slug.html` for courses, `0001-slug.html` for teach pieces, whose chapter id comes from the number).
- `.nojekyll` makes GitHub Pages serve the files as they are, without a Jekyll build.
- Ledgers and raw research state live outside the repository (`~/.rigor`); only published artifacts are tracked here.
- No markdown plans, drafts or dossiers are tracked; standing decisions are ADRs in `docs/adr/`.
- Removing a piece purges that piece only: delete its directory or page and every reference to it. Page types are not purge targets: course pages (`<course>/index.html` and `lessons/`), teach pages (`<teach>/index.html`, `<teach>/lessons/NNNN-slug.html` and optional `<teach>/reference/*.html` and `<teach>/learning-records/`), answer and verdict pages (`answers/`, including `noindex` handling), and their generator, shell, style and template support stay even when no pieces of a type exist today.

## Consequences

Adding or removing a piece means changing its files, purging references to that piece, then running `uv run build.py`. Removing a piece never removes a page type or its support. `uv run build.py --check` fails on stale output or broken local links. A publisher must run the generator inside a full clone, never from a single piece's render directory. Removing a piece never breaks another.
