# 0001. One directory per published piece behind a hub index

## Status

Accepted.

## Context

The site publishes independent pieces (courses, findings, verdicts) that must stay linkable and self-contained.

## Decision

- Each published piece lives in its own top-level directory (for example `kant-ethics/`), or as a page under `answers/` for short findings and verdicts.
- The root `index.html` is the hub that links every piece. Search-excluded verdict pages (`<meta name="robots" content="noindex">`) are deliberately kept off the hub and out of the site index; they are served by direct link.
- Shared styles and scripts live in `assets/`; pieces do not copy them.
- The pages are the only source of truth. `uv run build.py` generates the hub tables and `assets/course-index.js`, the one site feed behind every topic and chapter picker; neither is edited by hand, and pieces carry no manifest of their own.
- The generator reads a piece's name from its `<h1>`, its hub section from `<meta name="subject">` (`Other` when absent), and chapter order from lesson filenames (`01-ch1-slug.html`).
- Ledgers and raw research state live outside the repository (`~/.rigor`); only published artifacts are tracked here.
- No markdown plans, drafts or dossiers are tracked; standing decisions are ADRs in `docs/adr/`.

## Consequences

Adding or removing a piece means changing its files, then running `uv run build.py`. `uv run build.py --check` fails on stale output or broken local links. A publisher must run the generator inside a full clone, never from a single piece's render directory. Removing a piece never breaks another.
