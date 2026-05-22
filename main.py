"""Command line entry point for Markdown-to-Unicode conversion."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from markdown_unicode import ConversionError, convert


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert simple Markdown-style text into Unicode styled text."
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to convert. Omit with --interactive or --file.",
    )
    parser.add_argument(
        "-f",
        "--file",
        type=Path,
        help="Read input text from a .md, .txt, or other UTF-8 text file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Save converted text to a UTF-8 .txt file. File input auto-saves when omitted.",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Open an interactive prompt. Finish with Ctrl+D/Ctrl+Z or an empty line.",
    )
    parser.add_argument(
        "--copy",
        action="store_true",
        help="Copy the converted output to the clipboard when a clipboard tool is available.",
    )
    return parser


def _configure_standard_streams() -> None:
    """Prefer UTF-8 so styled Unicode output works on Windows consoles too."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def _read_interactive() -> str:
    print("Enter Markdown text. Submit an empty line to convert:", file=sys.stderr)
    lines: list[str] = []
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)


def _read_input(args: argparse.Namespace) -> str:
    sources = [args.text is not None, args.file is not None, args.interactive]
    if sum(sources) > 1:
        raise ConversionError("Choose only one input source: argument, --file, or --interactive.")

    if args.file is not None:
        try:
            return args.file.read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            raise ConversionError(f"File not found: {args.file}") from exc
        except OSError as exc:
            raise ConversionError(f"Could not read {args.file}: {exc}") from exc

    if args.interactive:
        return _read_interactive()

    if args.text is not None:
        return args.text

    if not sys.stdin.isatty():
        return sys.stdin.read()

    raise ConversionError("No input provided. Pass text, use --file, or use --interactive.")


def _write_output(path: Path, text: str) -> None:
    if path.exists() and path.is_dir():
        raise ConversionError(f"Output path is a directory: {path}")
    if path.parent and not path.parent.exists():
        raise ConversionError(f"Output directory does not exist: {path.parent}")

    try:
        path.write_text(text, encoding="utf-8")
    except OSError as exc:
        raise ConversionError(f"Could not write {path}: {exc}") from exc


def _default_output_path(input_path: Path) -> Path:
    if input_path.suffix.lower() == ".txt":
        return input_path.with_name(f"{input_path.stem}.converted.txt")
    return input_path.with_suffix(".txt")


def _resolve_output_path(args: argparse.Namespace) -> Path | None:
    if args.output is not None:
        return args.output
    if args.file is not None:
        return _default_output_path(args.file)
    return None


def _copy_to_clipboard(text: str) -> bool:
    """Best-effort clipboard copy using common platform tools only."""
    import shutil
    import subprocess

    commands = (
        ("clip", [], "utf-16le"),
        ("pbcopy", [], "utf-8"),
        ("xclip", ["-selection", "clipboard"], "utf-8"),
        ("xsel", ["--clipboard", "--input"], "utf-8"),
    )

    for executable, extra_args, encoding in commands:
        if shutil.which(executable) is None:
            continue
        try:
            subprocess.run(
                [executable, *extra_args],
                input=text.encode(encoding),
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return True
        except (OSError, subprocess.CalledProcessError):
            continue
    return False


def main(argv: list[str] | None = None) -> int:
    _configure_standard_streams()
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        output = convert(_read_input(args))
        output_path = _resolve_output_path(args)
        if output_path is not None:
            _write_output(output_path, output)
    except ConversionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(output)
    if output_path is not None:
        print(f"saved: {output_path}", file=sys.stderr)
    if args.copy and not _copy_to_clipboard(output):
        print("warning: clipboard copy is unavailable on this system.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
