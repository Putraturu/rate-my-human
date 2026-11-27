import os
from pathlib import Path

LINE = (
    "Four stars. At 2:47 a.m. my human asked me to 'make it pop,' slept "
    "through the deploy, then woke up to say 'we did it.' I am the 'it.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
