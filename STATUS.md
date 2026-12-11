# STATUS

## What was built

`kdp-description-formatter` — a local-first Python CLI (package `kdp_fmt`)
that converts plain text with simple markup into Amazon-KDP-compatible HTML for
book descriptions, and saves the output locally.

Files:
- `kdp_fmt/__init__.py` — package marker, version 1.0.0
- `kdp_fmt/__main__.py` — enables `python3 -m kdp_fmt`
- `kdp_fmt/cli.py` — argparse CLI: `kdp-fmt INPUT [--output FILE]`, supports stdin via `-`
- `kdp_fmt/formatter.py` — `format_description()`, `format_inline()`, `escape()`, `save_html()`
- `tests/test_formatter.py` — 13 tests (bold, italic, bullets, paragraphs, line breaks, HTML escaping, empty input, file save)
- `pyproject.toml` — project metadata + `kdp-fmt` console script entry point
- `README.md` — beginner-friendly guide, conventions table, Usage section with copy-paste commands, license credit
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — quality-gate idea record, VERDICT: BUILD
- `STATUS.md` — this file
- `.gitignore` — ignores `__pycache__/`, `*.pyc`, `.pytest_cache/`

Supported conventions: `**bold**` → `<b>`, `*italic*` → `<i>`, `- item`
lists → `<ul><li>`, blank lines → `<p>`, in-paragraph breaks → `<br>`.
`&`, `<`, `>` are escaped. Only KDP-accepted tags are emitted.

## How to run

```bash
# From the repo root (installs the kdp-fmt command):
python3 -m pip install --user .
kdp-fmt my_blurb.txt --output my_blurb.html

# Or read from stdin:
cat my_blurb.txt | kdp-fmt - -o my_blurb.html

# Or without installing:
python3 -m kdp_fmt my_blurb.txt --output my_blurb.html
```

Then paste the contents of the produced `.html` file into the KDP book
description field.

## Verification results

- `python3 -m pytest -q`: 13 passed (offline, no network)
- `python3 -m venv /tmp/kilo/venv && pip install .`: package builds and installs cleanly in an isolated venv
- `kdp-fmt --help` works after install
- End-to-end smoke test: file input and stdin input both produced correct KDP HTML (`<p>`, `<b>`, `<ul><li>`, `<br>`) written to local `.html` files

## Known gaps

- No numbered-list (`<ol>`) support yet (only `- ` / `* ` bullets)
- Markers require a space (`- item`, not `-item`)
- `pip install --user .` may be blocked on PEP 668-managed system Pythons; use a venv instead
- No packaging/distribution artifacts built; intended for local/repo use
