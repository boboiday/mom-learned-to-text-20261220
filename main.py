"""Write a one-line text from a mom who has just learned to text."""

from pathlib import Path

ENTRY = "HI HONEY IT'S MOM, I LEARNED TO TEXT!! Please ignore the 47 photos of my left ear I just sent your boss."


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 120:
        raise SystemExit(
            "Mom's debut text wandered outside the 1-120 character lane; "
            "rewind the phone lesson before sending anything."
        )
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
