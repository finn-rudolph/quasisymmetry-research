"""M159 brief: regenerate X89's 24 universal rows (X88 referee engine own.py) into a scratch directory.

Usage: gen_rows.py <outdir>. Same code path as swarm/X89/generators.py, only the output directory differs.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "X89"))
import generators  # noqa: E402

if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    generators.OUT = out
    generators.main()
