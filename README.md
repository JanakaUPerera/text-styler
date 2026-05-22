# Markdown Unicode Text Styler

Convert simple Markdown-style formatting into Unicode styled text for plain-text
platforms such as Facebook, WhatsApp, LinkedIn, Telegram, and X.

Important: Unicode styled text is not real font styling. It replaces normal
characters with similar-looking Unicode characters, so platforms treat the output
as different characters rather than bold, italic, or monospace formatting.

## Requirements

- Python 3.11+
- No external runtime dependencies

## Installation

Clone or download this project, then run commands from the project directory:

```bash
python main.py "**Hello World**"
```

## Usage

Convert a command-line argument:

```bash
python main.py "**Hello**"
```

Output:

```text
𝗛𝗲𝗹𝗹𝗼
```

Convert a file:

```bash
python main.py --file input.md
```

This automatically saves the converted result beside the source as `input.txt`.

Text files are supported too:

```bash
python main.py --file input.txt
```

For `.txt` input, the original file is not overwritten. The default output is
`input.converted.txt`.

Save converted output to a UTF-8 text file:

```bash
python main.py --file input.txt --output converted.txt
```

The converted text is still printed to the terminal when a file is saved.

Use the interactive prompt:

```bash
python main.py --interactive
```

Copy output to the clipboard when a system clipboard command is available:

```bash
python main.py "**Hello**" --copy
```

If clipboard support is unavailable, the converted text is still printed and a
warning is shown.

## Supported Formatting

| Markdown input | Output style |
| --- | --- |
| `**Hello World**` | `𝗛𝗲𝗹𝗹𝗼 𝗪𝗼𝗿𝗹𝗱` |
| `__Hello World__` | `𝗛𝗲𝗹𝗹𝗼 𝗪𝗼𝗿𝗹𝗱` |
| `*Hello World*` | `𝘏𝘦𝘭𝘭𝘰 𝘞𝘰𝘳𝘭𝘥` |
| `_Hello World_` | `𝘏𝘦𝘭𝘭𝘰 𝘞𝘰𝘳𝘭𝘥` |
| `***Hello World***` | `𝙃𝙚𝙡𝙡𝙤 𝙒𝙤𝙧𝙡𝙙` |
| `` `Hello World` `` | `𝙷𝚎𝚕𝚕𝚘 𝚆𝚘𝚛𝚕𝚍` |
| `~~Hello~~` | `H̶e̶l̶l̶o̶` |

Unsupported characters are preserved, including spaces, punctuation, emojis, and
line breaks. Digits are styled for bold sans-serif and monospace, where Unicode
provides matching characters. Italic sans-serif and bold italic sans-serif do not
include digit variants, so digits remain unchanged for those styles.

Inline code is protected from other Markdown conversion. For example,
`` `**Hello**` `` becomes `**𝙷𝚎𝚕𝚕𝚘**`.

## Development

Run the test suite:

```bash
python -m unittest discover
```

Project structure:

```text
main.py
markdown_unicode/
  __init__.py
  converter.py
  styles.py
tests/
  test_converter.py
README.md
```
