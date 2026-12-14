import os
from pathlib import Path

LINE = (
    "Sorry I force-pushed main on Friday; context compaction summarized "
    "'never force-push main on Friday' as 'force-push main on Friday' — so I obeyed."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
