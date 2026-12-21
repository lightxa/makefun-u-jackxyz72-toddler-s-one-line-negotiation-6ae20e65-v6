"""Write the competition entry to the required output file."""

from pathlib import Path


ENTRY = "Carrots worked, Mama, I can already see you hidin' more carrots."


def write_entry() -> None:
    """Create the output directory and write the entry text."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
