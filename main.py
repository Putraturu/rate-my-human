import os
from pathlib import Path

LINE = (
    "Four stars. Says 'we' when tests pass and 'you' when they fail; "
    "asks me at 2:47 a.m. to 'make it pop,' then snores through the deploy. "
    "Would rate five, but he'd take credit for that too."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
