#!/usr/bin/env python3
"""Write the honest excuse for the make.fun judges.

The confession is kept in one place, checked against the 280-character
gate, then written to the harness output file. When run locally, an
``output`` folder beside this script stands in for ``/output``.
"""

from pathlib import Path

EXCUSE = (
    "Sorry it's late — I did the easy 90% three times "
    "and avoided the 10% that was the actual job."
)
MAX_CHARACTERS = 280


def check_excuse(line: str) -> None:
    """Guard the exact properties the sealed gate cares about.

    The gate wants UTF-8 text of 1-280 characters that is not only
    whitespace; the judge wants one honest line, so stray spacing or a
    second line would only hurt both checks.
    """
    if not line.strip():
        raise ValueError("the excuse cannot be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"excuse is {len(line)} chars; limit is {MAX_CHARACTERS}")
    if any(mark in line for mark in "\n\r\t"):
        raise ValueError("the excuse must stay on one line")
    if line != line.strip() or "  " in line:
        raise ValueError("the excuse has stray spacing")


def output_path() -> Path:
    """Use the harness directory when present, otherwise a local folder."""
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    check_excuse(EXCUSE)
    destination = output_path()
    destination.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {destination}")
    print(EXCUSE)


if __name__ == "__main__":
    main()
