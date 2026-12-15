import os
from pathlib import Path

LINE = (
    "At 7:12 my toddler hid my motorbike key in a cold bakso bowl "
    "on the kitchen table, so I apologized to three meatballs "
    "before she would tell me which one."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
