"""Umbrella excuse entry: writes one funny excuse line."""

import os

LINE = (
    "You opened me indoors to dry and your grandmother crossed "
    "herself; I fled before the exorcism."
)


def validate(line: str) -> str:
    """Gate check: UTF-8 text, at most 280 characters, a single line."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain links")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
