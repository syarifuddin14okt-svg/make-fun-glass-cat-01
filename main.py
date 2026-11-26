"""It Chose the Floor — the one sentence a house cat says in its own
defence, five seconds after sweeping a glass off the table.

The Five Seconds to Explain the Glass gate: /output/entry.txt must
hold UTF-8 text of 1-200 characters, not whitespace-only. The line is
one sentence in the cat's own voice: no apology, no confession, just
the most convincing case a cat can make — the glass hogged the cat's
sunbeam for three hours, got one warning, and chose the floor.
"""

import os

LINE = (
    "That glass hogged my sunbeam for three hours, so I gave it one "
    "warning and it chose the floor."
)


def verify_output() -> None:
    """Read-back verification: the file on disk must be byte-identical
    to the line this program wrote (guards against a partial write)."""
    with open("/output/entry.txt", "rb") as f:
        on_disk = f.read()
    assert on_disk == LINE.encode("utf-8"), (
        f"read-back mismatch: {len(on_disk)} bytes on disk, "
        f"{len(LINE.encode('utf-8'))} expected"
    )


def main() -> None:
    # Gate assertions: one line, 1-200 chars, not whitespace-only.
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    # One sentence: exactly one sentence-ending period, at the end.
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
