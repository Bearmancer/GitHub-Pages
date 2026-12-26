# bearmancer.github.io

A static GitHub Pages site of independent pieces: courses, teach pieces and answers. A push to `master` publishes it.

Before adding, renaming, removing or restructuring a piece, or touching the generator, read `docs/adr/0001-site-structure.md`: it defines the page types, the filenames the generator parses and what a removal takes with it.

## Build

After changing a page, run `uv run build.py` (it needs `dprint` on PATH), then `uv run build.py --check`. The change is done when the check exits 0.

The hub tables in `index.html` and all of `assets/course-index.js` are generated: to change what they say, change the page they are read from.

## Pages

- Every page body starts with an empty `<header class="A-bar"></header>` and loads `lesson.css`, `course-index.js` and `shell.js` from `assets/` by relative path. `shell.js` fills the bar.
- A teach chapter starts from `assets/lesson.stencil.html`: fill every `{{PLACEHOLDER}}` and remove the links to reference pages the piece lacks.
- An answer is `answers/answer-<slug>.html`. A verdict page is `answers/verify-<slug>.html` with `<meta name="robots" content="noindex">`.

## Agent skills

### Issue tracker

Fibery, for issues, plans and specs. See `docs/agents/issue-tracker.md`.

### Triage labels

Default triage label names, in Fibery's `Dev/Labels`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: decisions in `docs/adr/`, the next one numbered `NNNN-slug.md`. A changed decision rewrites its ADR and every doc that states it. See `docs/agents/domain.md`.
