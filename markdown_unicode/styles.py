"""Unicode character maps for text styling.

Unicode styled text is created by replacing plain ASCII characters with
similar-looking mathematical alphanumeric symbols. It is not real font styling:
platforms see the result as different characters, not bold or italic markup.
"""

from __future__ import annotations

from collections.abc import Mapping


ASCII_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ASCII_LOWER = "abcdefghijklmnopqrstuvwxyz"
ASCII_DIGITS = "0123456789"


def _range_map(source: str, start: int) -> dict[str, str]:
    return {char: chr(start + index) for index, char in enumerate(source)}


def _merge(*maps: Mapping[str, str]) -> dict[str, str]:
    merged: dict[str, str] = {}
    for item in maps:
        merged.update(item)
    return merged


# Mathematical Sans-Serif Bold: A-Z, a-z, and digits are available.
BOLD_SANS = _merge(
    _range_map(ASCII_UPPER, 0x1D5D4),
    _range_map(ASCII_LOWER, 0x1D5EE),
    _range_map(ASCII_DIGITS, 0x1D7EC),
)

# Mathematical Sans-Serif Italic: letters are available, digits are not.
ITALIC_SANS = _merge(
    _range_map(ASCII_UPPER, 0x1D608),
    _range_map(ASCII_LOWER, 0x1D622),
)

# Mathematical Sans-Serif Bold Italic: letters are available, digits are not.
BOLD_ITALIC_SANS = _merge(
    _range_map(ASCII_UPPER, 0x1D63C),
    _range_map(ASCII_LOWER, 0x1D656),
)

# Mathematical Monospace: A-Z, a-z, and digits are available.
MONOSPACE = _merge(
    _range_map(ASCII_UPPER, 0x1D670),
    _range_map(ASCII_LOWER, 0x1D68A),
    _range_map(ASCII_DIGITS, 0x1D7F6),
)

STRIKETHROUGH_MARK = "\u0336"


STYLE_MAPS: dict[str, Mapping[str, str]] = {
    "bold": BOLD_SANS,
    "italic": ITALIC_SANS,
    "bold_italic": BOLD_ITALIC_SANS,
    "monospace": MONOSPACE,
}


def apply_style(text: str, style: str) -> str:
    """Replace supported ASCII characters with the requested Unicode style."""
    try:
        char_map = STYLE_MAPS[style]
    except KeyError as exc:
        raise ValueError(f"Unknown style: {style}") from exc
    return "".join(char_map.get(char, char) for char in text)


def apply_strikethrough(text: str) -> str:
    """Add a combining strikethrough mark after each non-newline character."""
    return "".join(
        char if char in "\r\n" else f"{char}{STRIKETHROUGH_MARK}" for char in text
    )
