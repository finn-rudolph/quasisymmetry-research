"""Denominators of the three angular coefficients (X86 calc, raw table 'review'): only ordinary guard factors?"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "swarm" / "X86"))
from ordinary_transport import calc
for eng in ("review", "lane"):
    p, ans = calc(eng, (2, 3), angular_only=True)
    for k in ("H", "c_sum", "d_difference"):
        print(eng, k, "denominator factors", ans[k].d.factor(), flush=True)
print("complete")
