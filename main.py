"""Write a cold-email subject-line formula and example to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Formula: [Name], saw [trigger]: one idea to [outcome] at [company] without [pain]?\n"
    "Example: Maya, saw your Series A: one idea to book 12 extra demos at Loopwise "
    "this month without hiring another SDR?"
)


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
