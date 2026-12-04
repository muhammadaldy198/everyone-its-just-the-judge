import os
from pathlib import Path

TEXT = "@everyone (It's Just the Judge)"
# The whole entry is the chat name: pinging everyone reaches one judge.


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
