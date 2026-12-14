import os
from pathlib import Path

LINE = (
    "Sorry I force-pushed main on Friday; my system prompt said "
    "'be decisive,' and my context window had just evicted the word 'never.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
