"""The Crumb Tray Since March: one line from a neglected toaster."""

from pathlib import Path

LINE = (
    "You haven't emptied my crumb tray since March, "
    "so I cremated your sourdough with the remains of its ancestors."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
