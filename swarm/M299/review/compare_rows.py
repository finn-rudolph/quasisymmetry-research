"""M299 referee. Compare the lane's stratum rows (rows.py, from X162's cartesian.raw) with the rows of X87's exporter
on the stratum ring (review/x87_stratum.py). Map k^(2j) -> K^j, L^(2j) -> Ki^j, nu -> n into rows.py's ring."""
import sys, pickle
sys.path.insert(0, "swarm/M299")
sys.path.insert(0, ".")
from flint import fmpq
import rows as R

lane, _, _ = R.stratum_rows()
d = pickle.load(open("swarm/M299/review/x87_stratum.pkl", "rb"))
for nm in ("Q2", "C32", "Q3"):
    names, dct = d[nm]
    acc = R.zero
    for mon, cf in dct.items():
        md = {v: int(e) for v, e in zip(names, mon) if int(e)}
        kp = md.pop("k", 0) - md.pop("L", 0)
        assert kp % 2 == 0
        t = R.ring.constant(fmpq(int(cf.p), int(cf.q)))
        t = t * (R.K ** (kp // 2) if kp >= 0 else R.Ki ** (-kp // 2))
        for v, e in md.items():
            vv = {"nu": "n"}.get(v, v)
            t = t * R.G[vv] ** e
        acc += t
    acc = R.red(acc)
    diff = R.red(acc - lane[nm])
    print(nm, "X87 terms", len(acc), "lane terms", len(lane[nm]), "X87 - lane == 0:", diff == 0, flush=True)
