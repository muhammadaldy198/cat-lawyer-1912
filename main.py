import os
import shutil
from pathlib import Path

# Cat keyboard contingency: lawyer bowtie, raised paw denial,
# sent email on screen, houseplant witness. Thumbnail-first,
# and the raised paw is the entire legal defence.
def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "cartoon.jpg"
    if not src.exists():
        raise FileNotFoundError("cartoon.jpg missing beside main.py")
    if src.stat().st_size > 1024 * 1024:
        raise ValueError("image must stay under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
