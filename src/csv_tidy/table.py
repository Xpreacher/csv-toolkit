"""CSV table operations using the Python standard library."""

import csv
from typing import TextIO


def read_table(stream: TextIO) -> list[list[str]]:
    """Read a rectangular CSV table, rejecting duplicate or empty headers."""
    rows = list(csv.reader(stream, strict=True))
    if not rows:
        raise ValueError("CSV file is empty")
    header = [cell.strip() for cell in rows[0]]
    if not header or any(not cell for cell in header):
        raise ValueError("Header names must be nonempty")
    if len(set(header)) != len(header):
        raise ValueError("Header names must be unique after trimming")
    for number, row in enumerate(rows[1:], start=2):
        if len(row) != len(header):
            raise ValueError(f"Record {number} has {len(row)} fields; expected {len(header)}")
    return rows


def tidy_table(rows: list[list[str]], *, deduplicate: bool = False) -> list[list[str]]:
    """Trim cells and optionally remove duplicate data rows, preserving order."""
    result = []
    seen = set()
    for index, row in enumerate(rows):
        cleaned = [cell.strip() for cell in row]
        key = tuple(cleaned)
        if index and deduplicate and key in seen:
            continue
        if index:
            seen.add(key)
        result.append(cleaned)
    return result
