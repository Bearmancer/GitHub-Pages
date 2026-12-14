# bearmancer.github.io

Static GitHub Pages site; layout in `docs/adr/0001-site-structure.md`.

## Agent skills

### Issue tracker

Issues and specs are Fibery `Dev/Issue`s in space `Dev`, under the top-level project `bearmancer.github.io`. Call shapes are in `~/.agents/references/fibery-mcp.md`.

### Triage labels

Four-role vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`.

### Domain docs

Decisions are ADRs in `docs/adr/` (site structure: `docs/adr/0001-site-structure.md`). Glossary: `GLOSSARY.md`.

## Courses

Each course directory holds an `index.html` landing page and a `lessons/` folder of chapter pages named `NN-chN-slug.html`; `lessons/CLAUDE.md` lists the chapters.

| Directory                 | Course                        | Subject      | Covers                                                                                                |
| ------------------------- | ----------------------------- | ------------ | ----------------------------------------------------------------------------------------------------- |
| `ark-nova/`               | Ark Nova                      | Board gaming | the Ark Nova board game; also holds `reference/` (cheat sheet, game glossary, icon reference)         |
| `cannabis/`               | Cannabis                      | Health       | one chapter per substance: cannabis, psilocybin, MDMA, ketamine, LSD, ibogaine, and DMT and ayahuasca |
| `kant-ethics/`            | Kant and the Rivals of Ethics | Philosophy   | Kant set against rival accounts of moral action                                                       |
| `the-soph-family/`        | The Soph Family               | Etymology    | the etymology of the "soph" word family                                                               |
| `what-comedy-means/`      | What Comedy Means             | Philosophy   | the shape, permission and rules of comedy, with Kant                                                  |
| `jk-rowling-trans-views/` | J.K. Rowling and Trans People | History      | documented statements on trans people, 2017–2026, with a corrections register                         |

Rules for every course:

- Name every chapter `NN-chN-slug.html`. `build.py` exits on any other name, and the number sets the order and the "N ·" prefix in the hub.
- Keep the `<h1>` and `<meta name="subject">` in each page; the hub generator reads both.
- After changing pages or the chapter list, run `uv run build.py` from the repo root. Never hand-edit the generated hub tables or `assets/course-index.js`.
- Link shared assets (`lesson.css`, `shell.js`, `course-index.js`) from `assets/` by relative path.
- `build.py` formats its output with `dprint`, so `dprint` must be on `PATH`; `--check` then matches the committed files.
- Test with `uv run build.py --check` from the repo root.

## Subdirectories

| Directory    | Purpose                                                                             |
| ------------ | ----------------------------------------------------------------------------------- |
| `.githooks/` | Git pre-commit hook that runs `dprint fmt` (see `.githooks/CLAUDE.md`)              |
| `answers/`   | Short findings and noindex verdict pages (see `answers/CLAUDE.md`)                  |
| `assets/`    | Shared stylesheet, reader script and generated course feed (see `assets/CLAUDE.md`) |
| `docs/`      | Project documentation and ADRs (see `docs/CLAUDE.md`)                               |
