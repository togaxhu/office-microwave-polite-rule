"""One polite rule for the shared office microwave."""

import os
from pathlib import Path

TEXT = (
    "With respect, if reheating your salmon requires an apology email, "
    "please enjoy it at home."
)
MAX_CHARS = 160


def write_entry() -> Path:
    assert len(TEXT) <= MAX_CHARS, f"{len(TEXT)} > {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(TEXT + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(TEXT)
    print(len(TEXT))
