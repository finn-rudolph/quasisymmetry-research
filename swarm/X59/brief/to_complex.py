"""Express the limit system in complex variables: p = (log K)' = l0 + i t0 (and conj pb), mu = G/K = m + i w/kappa^2.
Run: swarm/sw run X59 swarm/X59/brief/to_complex.py"""
import os, sys, pickle
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
from fractions import Fraction as Fr
G = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system_log.pkl'), 'rb')).items()}
c = lambda x: P.const(Fr(x))
V = P.var
I = V('I')
half = c(Fr(1, 2))
sub = {}
for j in range(10):
    sub[f'l{j}'] = (V(f'p{j}') + V(f'pb{j}')) * half
    sub[f't{j}'] = (V(f'p{j}') - V(f'pb{j}')) * half * c(-1) * I
# ki^2 = w^-1 * (mu - mub)/(2i) =: y/w with y = Im mu ; m = (mu + mub)/2. Keep y as a variable first (real form).
for nm in ('E1', 'E2', 'E3', 'M3'):
    q = G[nm]
    if nm == 'E2':
        q = q * V('ki') ** 3      # make the kappa-powers even
    q = q.subs(sub)
    # replace ki^2 -> yy/w (yy = Im mu), k^2 -> w/yy
    out = {}
    for mono, cf in q.d.items():
        dd = dict(mono)
        a = dd.pop('k', 0) - dd.pop('ki', 0)
        assert a % 2 == 0, (nm, mono)
        e = -a // 2          # ki^(2e)
        dd['yy'] = dd.get('yy', 0) + e
        dd['w'] = dd.get('w', 0) - e
        dd = {kk: vv for kk, vv in dd.items() if vv != 0}
        key = tuple(sorted(dd.items()))
        out[key] = out.get(key, 0) + cf
    r = P({m_: v for m_, v in out.items() if v != 0})
    pw = sorted(set(dict(m_).get('yy', 0) for m_ in r.d))
    print(nm, "terms in (p, pb, m, y=Im mu):", r.nterms(), " y-powers", pw, " w-powers", sorted(set(dict(m_).get('w', 0) for m_ in r.d)))
    if nm in ('E3', 'M3'):
        print("   ", r)
