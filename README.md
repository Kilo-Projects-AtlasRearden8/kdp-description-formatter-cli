# kdp-description-formatter

A local-first Python CLI that helps indie authors turn a plain book blurb into
clean, Amazon-KDP-compatible HTML — bold text, bullet lists, and line breaks —
and save it to a file on their own computer. Nothing leaves your machine; no
accounts, API keys, or internet connection needed.

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and
practical tools for authors and small businesses. Part of the tooling behind
Dylan Asdale's *The Massive AI Manual* (dylanasdale.github.io).

## The problem

Amazon KDP's book description box shows plain text as one solid wall of text:
no bold, no bullets, no line breaks. Indie authors are left with two bad
options: hand-write HTML and guess what Amazon accepts, or pay someone $25-50
per blurb — then discover invalid tags got stripped after the book goes live.

This tool is the third option: paste your blurb in plain text with a few simple
markers, run the command, and get a ready-to-paste HTML file saved locally.

## Who this is for

Self-published indie authors using KDP (ebook and print), especially anyone who
wants to keep control of their files and work offline. If you're publishing a
book like *The Massive AI Manual* and want your description to look clean and
scannable on Amazon, this is for you.

## Usage

### Step 1: Get the tool

From this folder, run:

```bash
python3 -m pip install --user .
```

This installs the `kdp-fmt` command on your system.

### Step 2: Write your blurb

Create a text file (for example `my_blurb.txt`) with your description. Use
these simple markers:

| What you type | What you get |
|---------------|--------------|
| `**bold**` | `<b>bold</b>` |
| `*italic*` | `<i>italic</i>` |
| `- item` (one per line) | a bulleted `<ul>` list |
| a blank line | a new paragraph `<p>` |
| a line break inside a paragraph | `<br>` |

Characters like `&`, `<`, and `>` are escaped automatically, so your text stays
safe.

Example `my_blurb.txt`:

```text
**Gripping.** Fast-paced. Unputdownable.

- A nurse turned AI author explains it like a friend would
- Plain English, step by step, never condescending
- A second-chance romance you won't forget

Grab your copy today.
```

### Step 3: Format it

```bash
kdp-fmt my_blurb.txt --output my_blurb.html
```

Or read from standard input:

```bash
cat my_blurb.txt | kdp-fmt - -o my_blurb.html
```

### Step 4: Paste it into KDP

Open `my_blurb.html`, copy its contents, and paste them into the book
description field in your KDP dashboard. Amazon renders `<b>`, `<i>`, `<ul>`,
`<li>`, `<p>`, and `<br>` natively.

## Example output

For the blurb above, `my_blurb.html` contains:

```html
<p><b>Gripping.</b> Fast-paced. Unputdownable.</p>
<ul><li>A nurse turned AI author explains it like a friend would</li><li>Plain English, step by step, never condescending</li><li>A second-chance romance you won't forget</li></ul>
<p>Grab your copy today.</p>
```

## Tests

This project is tested. Run the test suite offline:

```bash
python3 -m pytest
```

All 13 tests pass. They cover bold, italic, bullets, paragraphs, line breaks,
HTML escaping, empty input, and file saving.

## Local-first

Everything runs on your computer. The tool reads a local file and writes a
local `.html` file. No network requests, no API keys, no accounts, no personal
data ever leaves your machine.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: Asdale Dynamics, LLC.
