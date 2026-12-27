#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line pancake recipe entry for make.fun."""
import os

ENTRY = (
    "Whisk 1c flour, 2tsp baking powder, 1Tbsp sugar, 1/2tsp salt, "
    "3/4c milk, 1 egg, 2Tbsp melted butter; rest 5min, ladle on "
    "medium-hot buttered pan, flip when bubbles pop open; trick: leave lumps."
)


def build_entry() -> str:
    """Return the one-line recipe, validated against the 1-200 char limit."""
    entry = " ".join(ENTRY.split())
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def resolve_output_dir() -> str:
    """OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, else the default /output."""
    return (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )


def write_entry(entry: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    return path


def main():
    entry = build_entry()
    path = write_entry(entry, resolve_output_dir())
    print(path)
    print(entry)


if __name__ == "__main__":
    main()
