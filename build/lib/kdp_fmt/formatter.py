"""Convert plain text with simple markup into KDP-compatible HTML.

Supported input conventions:
- **bold**  -> <b>bold</b>
- *italic*  -> <i>italic</i>
- - item    -> <ul><li>item</li></ul> (consecutive list lines share one <ul>)
- blank line -> new <p> paragraph

Only tags Amazon KDP accepts in book descriptions are emitted.
"""

import re

_LIST_MARKER = re.compile(r"^[\-\*]\s+(.*)$")
_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITALIC = re.compile(r"\*(.+?)\*")


def escape(text: str) -> str:
    """Escape HTML special characters so user text is safe."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def format_inline(text: str) -> str:
    """Apply bold/italic markup to already-escaped plain text."""
    text = _BOLD.sub(r"<b>\1</b>", text)
    text = _ITALIC.sub(r"<i>\1</i>", text)
    return text


def format_description(text: str) -> str:
    """Format a full book description into KDP-compatible HTML.

    Paragraphs are split on blank lines. Consecutive lines beginning with
    "- " or "* " form a bulleted list. All other text is wrapped in
    <p> tags, with line breaks inside a paragraph rendered as <br>.
    """
    if text is None:
        return ""

    blocks: list[list[str]] = []
    current: list[str] = []
    for line in text.split("\n"):
        if line.strip() == "":
            if current:
                blocks.append(current)
                current = []
        else:
            current.append(line)
    if current:
        blocks.append(current)

    parts: list[str] = []
    for block in blocks:
        items: list[str] = []
        for line in block:
            match = _LIST_MARKER.match(line)
            if match is None:
                items = []
                break
            items.append(format_inline(escape(match.group(1))))
        if items:
            lis = "".join(f"<li>{item}</li>" for item in items)
            parts.append(f"<ul>{lis}</ul>")
        else:
            body = "<br>".join(format_inline(escape(line)) for line in block)
            parts.append(f"<p>{body}</p>")

    return "\n".join(parts)


def save_html(html: str, path: str) -> None:
    """Write formatted HTML to a local file."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(html)
        handle.write("\n")
