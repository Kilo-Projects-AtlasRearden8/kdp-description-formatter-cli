"""Command-line interface for the KDP description formatter."""

import argparse
import sys

from .formatter import format_description, save_html


def read_input(source: str) -> str:
    """Read text from a file path, or from stdin when source is '-'."""
    if source == "-":
        return sys.stdin.read()
    with open(source, "r", encoding="utf-8") as handle:
        return handle.read()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kdp-fmt",
        description=(
            "Format a KDP book description from plain text into "
            "Amazon-compatible HTML (bold, bullets, line breaks) and "
            "save it locally."
        ),
    )
    parser.add_argument(
        "input",
        help="Input text file containing the raw description, or '-' for stdin",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="kdp_description.html",
        help="Output HTML file path (default: kdp_description.html)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        text = read_input(args.input)
    except OSError as exc:
        print(f"kdp-fmt: error reading input: {exc}", file=sys.stderr)
        return 1
    html = format_description(text)
    try:
        save_html(html, args.output)
    except OSError as exc:
        print(f"kdp-fmt: error writing output: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
