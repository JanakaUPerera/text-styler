"""Parser and converter for a small, safe subset of Markdown styling."""

from __future__ import annotations

from dataclasses import dataclass

from .styles import apply_strikethrough, apply_style


class ConversionError(Exception):
    """Raised when CLI input cannot be read or interpreted."""


@dataclass(frozen=True)
class _Delimiter:
    marker: str
    style: str


DELIMITERS = (
    _Delimiter("```", "monospace"),
    _Delimiter("***", "bold_italic"),
    _Delimiter("___", "bold_italic"),
    _Delimiter("**", "bold"),
    _Delimiter("__", "bold"),
    _Delimiter("~~", "strikethrough"),
    _Delimiter("`", "monospace"),
    _Delimiter("*", "italic"),
    _Delimiter("_", "italic"),
)


def convert(text: str) -> str:
    """Convert supported Markdown markers in *text* to Unicode styled text.

    The converter scans left-to-right and converts only balanced marker pairs.
    Inline code is handled as a single monospace span, so markdown markers inside
    backticks are preserved as literal characters before monospace conversion.
    Unmatched or overlapping markers are left unchanged.
    """
    if not isinstance(text, str):
        raise ConversionError("Input must be text.")
    return _convert_range(text, 0, len(text), allow_code=True)


def _convert_range(text: str, start: int, end: int, *, allow_code: bool) -> str:
    output: list[str] = []
    index = start

    while index < end:
        delimiter = _match_delimiter(text, index, end, allow_code=allow_code)
        if delimiter is None:
            output.append(text[index])
            index += 1
            continue

        close = _find_closing_marker(text, index + len(delimiter.marker), end, delimiter.marker)
        if close == -1:
            output.append(text[index])
            index += 1
            continue

        inner_start = index + len(delimiter.marker)
        raw_inner = text[inner_start:close]
        converted_inner = (
            raw_inner
            if delimiter.style == "monospace"
            else _convert_range(text, inner_start, close, allow_code=True)
        )
        output.append(_apply_style(converted_inner, delimiter.style))
        index = close + len(delimiter.marker)

    return "".join(output)


def _match_delimiter(
    text: str, index: int, end: int, *, allow_code: bool
) -> _Delimiter | None:
    for delimiter in DELIMITERS:
        if delimiter.style == "monospace" and not allow_code:
            continue
        if text.startswith(delimiter.marker, index) and index + len(delimiter.marker) < end:
            return delimiter
    return None


def _find_closing_marker(text: str, start: int, end: int, marker: str) -> int:
    """Find the next usable closing marker, skipping escaped characters."""
    index = start
    while index < end:
        if text[index] == "\\":
            index += 2
            continue
        if text.startswith(marker, index):
            if len(set(marker)) == 1:
                run_end = index
                while run_end < end and text[run_end] == marker[0]:
                    run_end += 1
                run_length = run_end - index
                if run_length >= len(marker):
                    return index + run_length - len(marker)
            return index
        index += 1
    return -1


def _apply_style(text: str, style: str) -> str:
    if style == "strikethrough":
        return apply_strikethrough(text)
    return apply_style(text, style)
