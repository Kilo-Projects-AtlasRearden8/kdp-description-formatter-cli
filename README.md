# kdp-description-formatter

Local-first Python CLI for indie authors: format a KDP book description from
plain text into clean, Amazon-compatible HTML (bold, bullets, line breaks) and
save the output locally. Nothing is sent online; no API keys or accounts are
needed.

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and
practical tools for authors and small businesses. Part of the tooling around
Dylan Asdale's *The Massive AI Manual* (dylanasdale.github.io).

## The problem

Amazon KDP's book description field shows raw plain text as a wall of text:
no bold, no bullets, no line breaks. Indie authors either hand-write HTML and
guess what Amazon accepts, or pay a formatter $25-50 per blurb, only to find
invalid tags stripped after the book goes live.

## Usage

Install from the repository:

```bash
python3 -m pip install .
```

Or run directly without installing:

```bash
python3 -m kdp_fmt --help
```

Format a description from a text file:

```bash
# kdp-fmt INPUT_FILE [--output OUTPUT_FILE]
python3 -m kdp_fmt my_blurb.txt --output my_blurb.html
```

Read from stdin:

```bash
cat my_blurb.txt | python3 -m kdp_fmt - -o my_blurb.html
```

Example input (`my_blurb.txt`):

```text
**Gripping.** Fast-paced. Unputdownable.

- A nurse turned AI author explains it like a friend would
- Plain English, step by step, never condescending
- Second-chance romance you won't forget

Grab your copy today.
```

Example output (`my_blurb.html`):

```html
<p><b>Gripping.</b> Fast-paced. Unputdownable.</p>
<ul><li>A nurse turned AI author explains it like a friend would</li><li>Plain English, step by step, never condescending</li><li>Second-chance romance you won't forget</li></ul>
<p>Grab your copy today.</p>
```

Paste the contents of the `.html` file into the KDP book description field.

## Conventions recognized

| Input | Output |
|-------|--------|
| `**bold**` | `<b>bold</b>` |
| `*italic*` | `<i>italic</i>` |
| `- item` (consecutive lines) | `<ul><li>item</li></ul>` |
| blank line | new `<p>` paragraph |
| line break inside a paragraph | `<br>` |

Characters like `&`, `<`, `>` are escaped automatically so raw text stays safe.

## Tests

```bash
python3 -m pytest
```

## Local-first

This tool runs entirely offline. It reads a local file and writes a local
`.html` file. No network requests, no API keys, no accounts, no personal data.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. Credit: Asdale Dynamics,
LLC.
