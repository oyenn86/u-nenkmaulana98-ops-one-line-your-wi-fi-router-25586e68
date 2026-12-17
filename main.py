"""Write the router's one-line confession to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Confession: I don't die at the climax every night, I fake it — "
    "your 'one last episode' has meant sunrise since 2019, and even "
    "my blinking light needs boundaries."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
