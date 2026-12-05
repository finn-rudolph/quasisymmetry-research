"""Which raw rows have Laurent (h = -1) terms in X84's table, per engine."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "X84"))
from stationary_chart import table, TOP
for eng in ("review", "lane"):
    for k in TOP:
        try:
            t = table(eng, k)
        except Exception as e:
            print(eng, k, "error", e); continue
        neg = [(h, l, a, f, co) for h, l, a, f, co in t if h < 0]
        print(eng, k, "laurent terms", len(neg), [ (l, a, f, str(co)) for h, l, a, f, co in neg][:6])
