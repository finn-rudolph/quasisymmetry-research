"""M132: the U(1) (C^*) equivariance used in the helical-ansatz proof, checked monomial by monomial on the export
r4_exact.json: weights K, g, Q, Q1 = 1, 1, 2, 2; Kb, gb, Qb, Qb1 = -1, -1, -2, -2; J = 0; u0 = 1/K: -1, ub0: +1,
q0 = 1/Q: -2, qb0: +2; constants and I: 0. Required: every monomial of Q2 has weight 2, Qb2 -2, ImQQ3 0, Xi 0."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
W = {'K0': 1, 'g0': 1, 'Q0': 2, 'Q1': 2, 'Kb0': -1, 'gb0': -1, 'Qb0': -2, 'Qb1': -2, 'J': 0,
     'u0': -1, 'ub0': 1, 'q0': -2, 'qb0': 2}
data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
want = {'Q2': 2, 'Qb2': -2, 'ImQQ3': 0, 'Xi': 0}
ok = True
for key, terms in data.items():
    ws = set(sum(W.get(v, 0) * e for v, e in f) for _, _, f in terms)
    print('%-6s %4d terms: U(1) weights %s (required %d)' % (key, len(terms), sorted(ws), want[key]))
    ok &= ws == {want[key]}
print('equivariance holds monomial by monomial:', ok)
raise SystemExit(0 if ok else 1)
