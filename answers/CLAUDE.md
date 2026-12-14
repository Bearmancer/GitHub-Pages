**Parent context:** `../CLAUDE.md`

# answers

## Purpose

Short standalone findings and verdicts, one HTML page each. `answer-*.html` pages are listed on the hub under their `subject` meta. `verify-*.html` pages carry `<meta name="robots" content="noindex">`: they stay off the hub and out of the site feed, and are reached by direct link only (ADR 0001).

## Key Files

| File                                                            | Description                                                                      |
| --------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `answer-shivaji-memory-and-reality.html`                        | Listed (History): Shivaji, nationalist memory and the seventeenth-century record |
| `answer-sony-columbia-cbs-rca-victor-who-owns-which-label.html` | Listed (Music): which company owns which record label                            |
| `verify-did-kim-jong-il-kill-his-father.html`                   | Verdict, noindex: whether Kim Jong-il killed his father                          |
| `verify-everest-and-moon-distance-<date>.html`                  | Verdict, noindex: Everest and Moon distance claims                               |

## For AI Agents

### Working In This Directory

- Keep the `noindex` meta on every `verify-*` page. `build.py` leaves such pages out of the feed.
- A listed `answer-*` page needs an `<h1>` and a `<meta name="subject">`. Without the subject, `build.py` files it under "Other".
- After adding or changing a listed page, run `uv run build.py` from the repo root.

### Testing Requirements

- From the repo root: `uv run build.py --check`.

## Dependencies

### Internal

- `../assets/` (lesson.css, shell.js, course-index.js), linked by relative path.

## Manual Notes

Notes under this heading are written by humans and preserved on regeneration.
