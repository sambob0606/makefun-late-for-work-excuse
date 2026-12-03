"""Write the late-for-work excuse entry for the make.fun program harness."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my toddler hid my keys in the dog's bowl "
    "and held them for a two-cookie ransom."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
