"""Tests for kdp_fmt.formatter"""

import pytest

from kdp_fmt.formatter import escape, format_inline, format_description, save_html


def test_escape_basic():
    assert escape("a & b") == "a &amp; b"
    assert escape("<b>raw</b>") == "&lt;b&gt;raw&lt;/b&gt;"
    assert escape("x > y") == "x &gt; y"


def test_format_inline_bold():
    assert format_inline("**bold**") == "<b>bold</b>"
    assert format_inline("lead **bold** tail") == "lead <b>bold</b> tail"
    assert format_inline("**one** and **two**") == "<b>one</b> and <b>two</b>"


def test_format_inline_italic():
    assert format_inline("*italic*") == "<i>italic</i>"
    assert format_inline("a *italic* b") == "a <i>italic</i> b"


def test_format_inline_bold_before_italic():
    assert format_inline("**bold** then *italic*") == "<b>bold</b> then <i>italic</i>"


def test_paragraphs_split_on_blank_lines():
    text = "First paragraph.\n\nSecond paragraph."
    assert format_description(text) == (
        "<p>First paragraph.</p>\n<p>Second paragraph.</p>"
    )


def test_line_breaks_inside_paragraph():
    text = "Line one.\nLine two."
    assert format_description(text) == "<p>Line one.<br>Line two.</p>"


def test_bullets_become_list():
    text = "- First item\n- Second item\n- Third item"
    assert format_description(text) == (
        "<ul><li>First item</li><li>Second item</li><li>Third item</li></ul>"
    )


def test_mixed_content():
    text = (
        "**Gripping.** Fast-paced.\n\n"
        "- Heroine with a secret\n"
        "- A second-chance romance\n\n"
        "Buy it today."
    )
    result = format_description(text)
    assert result == (
        "<p><b>Gripping.</b> Fast-paced.</p>\n"
        "<ul><li>Heroine with a secret</li><li>A second-chance romance</li></ul>\n"
        "<p>Buy it today.</p>"
    )


def test_html_is_escaped_inside_tags():
    text = "<script>alert('x')</script>"
    assert format_description(text) == (
        "<p>&lt;script&gt;alert('x')&lt;/script&gt;</p>"
    )


def test_ampersand_escaped():
    text = "Rock & Roll"
    assert format_description(text) == "<p>Rock &amp; Roll</p>"


def test_empty_input():
    assert format_description("") == ""
    assert format_description("\n\n") == ""


def test_save_html_writes_file(tmp_path):
    target = tmp_path / "out.html"
    save_html("<p>hello</p>", str(target))
    assert target.read_text(encoding="utf-8") == "<p>hello</p>\n"


def test_markers_without_space_stay_plain_text():
    # "-item" (no space) is not a list marker
    assert format_description("-item") == "<p>-item</p>"
