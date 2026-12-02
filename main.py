"""Release Notes From Real Life — one-line changelog entry.

Writes the selected changelog line verbatim to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output).
Standard library only.
"""

import os

ENTRY = (
    "v3.0.2 \u2014 Fixed: 3 a.m. wake-ups no longer ship with a full replay "
    "of every embarrassing thing I have ever said. "
    "Won't fix: the replay."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the entry, verbatim.
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, "entry.txt does not match the selected line"
    assert 1 <= len(on_disk) <= 160, "entry must be 1-160 characters"
    assert on_disk.strip(), "entry must not be blank"
    print(f"Entry ({len(on_disk)} chars): {on_disk}")
    print(f"Wrote {len(on_disk)} characters to {path} (no trailing newline)")


if __name__ == "__main__":
    main()
