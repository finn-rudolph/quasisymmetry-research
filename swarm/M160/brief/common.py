"""Shared setup for M160's first test: X89's modules with the row files redirected to this directory's scratch."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
X89 = HERE.parents[1] / "X89"
sys.path.insert(0, str(X89))
import generators  # noqa: E402

generators.OUT = HERE.parent / "scratch" / "rows"   # swarm/M160/scratch (git-ignored)
generators.OUT.mkdir(parents=True, exist_ok=True)

# Row numbering of X89 proof.md Sec. 1: 3*i + j, output i in (6H03, W12/i, W21/i, H04, H13, H22, H31, H40), order j.
SUBSETS = {
    "three": list(range(9)),                      # 6H03, W12, W21 (S3's "9 equations")
    "genuine": list(range(9)) + [15, 16, 17],     # + H22 (M145's four genuine rows, 12 equations)
    "q7": [0, 1, 2, 3, 4, 6, 7],                  # the rows X89's analysis at q uses
    "h03w12": list(range(6)),                     # 6H03, W12 only
    "ord1": [0, 1, 3, 4, 6, 7],                   # 6H03, W12, W21 through order 1
    "all": list(range(24)),                       # X89's 24 (control)
}
