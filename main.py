"""One-line entry for the make.fun bounty "Restart Required to Update: The Honest One-Line Popup".

Writes a single line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

LINE = "Restart required to install updates — you have 40 unsaved tabs, a deadline in 9 minutes, and I have chosen violence: now."

MAX_CHARS = 199


def validate_line(line: str) -> str:
    """Strip and validate the entry line against the bounty limit."""
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def entry_line() -> str:
    """Return the validated one-line entry, stripped of stray whitespace."""
    return validate_line(LINE)


def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    line = entry_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(f"Wrote entry to {path}")
    print(line)


if __name__ == "__main__":
    main()
