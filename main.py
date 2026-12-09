"""Write the Friday hotfix commit line to the competition output file."""

from pathlib import Path

LINE = "fix(checkout): guard empty-cart totals causing 500s; weekend pager sleeps"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
