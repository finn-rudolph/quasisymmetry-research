"""List, per row, raw terms by T-exponent i - a - j relative to the row's pure-jet face (fork V5 probe)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c2"))
from own_lib import raw_table, ROWNAMES
for name in ROWNAMES:
    tab = raw_table(name)
    j0 = max(a + j for i, a, j, jm, pm, co in tab)
    ex = [i - a - j for i, a, j, jm, pm, co in tab]
    pure = [i - a - j for (i, a, j, jm, pm, co) in tab if a + j == j0]
    m0 = min(pure)
    low = [(i, a, j, jm, pm, co) for (i, a, j, jm, pm, co), e in zip(tab, ex) if e < m0]
    print(name, "j0", j0, "min exp", min(ex), "pure-face min exp", m0, "terms below:", len(low))
    for t in low[:12]:
        print("   ", t)
