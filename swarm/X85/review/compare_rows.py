"""X85 referee: compare the referee's independently exported rows (indep_rows.pkl) with the lane's CCJets rows.

Uses the lane's ring only as a container for the comparison (exact polynomial equality after the reduction
L k0 = 1, nui nu = 1).  Usage: swarm/sw run X85 swarm/X85/review/compare_rows.py [indep_rows.pkl]
"""
import pickle
import sys
from pathlib import Path

from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from cc_jets import CCJets  # noqa: E402

src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'indep_rows.pkl'
data = pickle.load(open(src, 'rb'))
mine_vars, mine = data['vars'], data['rows']
E = CCJets('bounded')
lane = dict(E.rows(4))
pos = {nm: E.idx[nm] for nm in mine_vars if nm in E.idx}
ok = True
for name, terms in mine.items():
    d = {}
    for m, (a, b) in terms.items():
        mm = [0] * len(E.names)
        for nm, e in zip(mine_vars, m):
            if e:
                assert nm in pos, f'{name}: variable {nm} not in the lane ring'
                mm[pos[nm]] = e
        d[tuple(mm)] = fmpq(a, b)
    p = E.red(E.ctx.from_dict(d))
    diff = E.red(p - lane[name])
    same = diff.is_zero()
    ratio = None
    if not same:
        for r in (-1, 2, -2, fmpq(1, 2), fmpq(-1, 2)):
            if E.red(p - r * lane[name]).is_zero():
                ratio = r
    print(f'{name}: referee {len(p)} terms, lane {len(lane[name])} terms; identical: {same}'
          + (f'; referee = {ratio} * lane' if ratio is not None else ''), flush=True)
    ok &= same
assert set(mine) == set(lane), (set(mine), set(lane))
print('ALL SIX ROWS IDENTICAL:', ok)
