"""Entry for make.fun bounty: The Fridge Texts at 3AM."""
import os
import sys

LINE = "3am. You stared at the mustard for 40 seconds, then closed me. Was it something I contained?"


def check(line: str) -> str:
    if not isinstance(line, str):
        raise ValueError("line must be str")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("no leading/trailing whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"length {len(line)} not in 1-160")
    line.encode("utf-8")
    return line


def main() -> int:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    line = check(LINE)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
