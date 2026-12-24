# bearmancer.github.io

A static GitHub Pages site of independent pieces: courses, teach pieces and answers. A push to `master` publishes it.

Read `docs/adr/0001-site-structure.md` before you add, rename, remove or restructure a piece, or touch the generator: it defines the page types, the filenames the generator parses, and what a removal must take with it.

## Build

1. After any change to a page, run `uv run build.py`. It needs `dprint` on `PATH`.
2. Run `uv run build.py --check`. The change is done when it exits 0.

The hub tables in `index.html` and all of `assets/course-index.js` are build output. To change what they say, change the page they are read from.

## Pages

- **Every page** starts its body with an empty `<header class="A-bar"></header>` and loads `lesson.css`, `course-index.js` and `shell.js` from `assets/` by relative path. `shell.js` fills the bar.
- **Teach chapters** start from `assets/lesson.stencil.html`, with every `{{PLACEHOLDER}}` filled and the links to reference pages the piece lacks removed.
- **Answers** are `answers/answer-<slug>.html`. A verdict page is `answers/verify-<slug>.html` with `<meta name="robots" content="noindex">`.

## Agent skills

### Issue tracker

Fibery, for issues, plans and specs. See `docs/agents/issue-tracker.md`.

### Triage labels

Default triage label strings, in Fibery's `Dev/Labels`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context. A new decision is the next `docs/adr/NNNN-slug.md`; a changed one rewrites its ADR, and every doc that states it, in place. See `docs/agents/domain.md`.
