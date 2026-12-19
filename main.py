#!/usr/bin/env python3
"""Three-word production outage alert entry."""

import os
from pathlib import Path

LINE = "Database Ghosted Us (queries left on read)"


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE == LINE.strip()
    alert, sep, reason = LINE.partition(" (")
    assert sep and reason.endswith(")") and len(reason) > 2
    assert len(alert.split()) == 3, "alert must be exactly three words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target_dir = Path(output_dir)
    elif Path("/output").is_dir():
        target_dir = Path("/output")
    else:
        target_dir = Path(".")

    target_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(target_dir, 0o755)
    except OSError:
        pass

    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass

    print(LINE)


if __name__ == "__main__":
    main()
