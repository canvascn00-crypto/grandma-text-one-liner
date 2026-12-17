"""Write the one-line grandma text to /output/entry.txt."""

import os

TEXT = (
    "Sweetheart, I put your photo on the fridge. The magnet fell off "
    "twice, so even the fridge thinks you need a haircut. x"
)
MAX_CHARS = 120


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
