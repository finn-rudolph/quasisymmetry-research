# Last updated 2026-11-24 08:10 by M83 (Claude Fable 5.2)
"""M83 (extension): (T1) with k = 1 for a toric chart with ONE boundary variable n whose boundary scheme is finite
(B_s, B_n): n lies in I(t0) at a boundary point q as soon as q is a simple zero of the rows, i.e. the Jacobian of
the rows in (chart variables, n) at q has rank = number of variables (then I_q is the maximal ideal).
Test over the whole line, modulo p: for each coordinate l of a kernel vector x, the ideal
    (rows at n = 0) + (Jacobian at n = 0 times x) + (x_l - 1) + (zg*guard - 1),   t an unknown,
is computed with msolve (block order, t last); the generator of its intersection with F_p[t] has as roots the
parameter values where a boundary point is not a simple zero (or it is the unit ideal: none).
usage: simple_zeros.py SYS.json P SPEC SCRATCH [timeout]"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform
from qslib import msolve
from flint import nmod_poly
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); spec = sys.argv[3]; scr = sys.argv[4]
timeout = float(sys.argv[5]) if len(sys.argv) > 5 else 600
V, bd, A = toric_setup(spec); assert len(bd) == 1
nb = V.index(bd[0]); aff = [v for v in V if v != bd[0]]; ai = [V.index(v) for v in aff]
rows = []; G = {}
for p_ in S['polys']:
    if p_['label'] == 'inv':
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, 2)
na = len(aff); xs = ['x%d' % i for i in range(na + 1)]
order = aff + xs + ['zg', 't']; nv = len(order)
def mk(e_aff, xi=None, kt=0):
    e = [0] * nv
    for j, a in enumerate(e_aff): e[j] = a
    if xi is not None: e[na + xi] = 1
    e[nv - 1] = kt
    return tuple(e)
G0, JX = [], []
for r in T:
    g0, jx = {}, {}
    for key, c in r.items():
        kt = key[0]; u = key[1:]; ea = tuple(u[i] for i in ai); en = u[nb]
        if en == 0:
            g0[mk(ea, None, kt)] = (g0.get(mk(ea, None, kt), 0) + c) % P
            for l in range(na):           # d/d a_l
                if ea[l]:
                    e2 = list(ea); e2[l] -= 1; k2 = mk(e2, l, kt)
                    jx[k2] = (jx.get(k2, 0) + c * ea[l]) % P
        elif en == 1:                      # d/dn at n = 0
            k2 = mk(ea, na, kt); jx[k2] = (jx.get(k2, 0) + c) % P
    if any(g0.values()): G0.append({a: v for a, v in g0.items() if v})
    if any(jx.values()): JX.append({a: v for a, v in jx.items() if v})
gd = {}
for kk, c in G.items():
    if c:
        e = [0] * nv; e[nv - 2] = 1; e[nv - 1] = kk; gd[tuple(e)] = c
gd[(0,) * nv] = P - 1
res = []
for l in range(na + 1):
    norm = {mk((0,) * na, l, 0): 1, (0,) * nv: P - 1}
    path = os.path.join(scr, 'simple_%d_%d.ms' % (os.getpid(), l))
    msolve.write_input(path, G0 + JX + [norm, gd], P, order, keep_unused=True)
    run = msolve.run_msolve(path, timeout=timeout, mode='g2', threads=2, elim=nv - 1)
    a = run.answer; os.remove(path)
    if not a.ok: res.append('x%d = 1: NO ANSWER (%s): unfinished' % (l, a.reason)); print(res[-1], flush=True); continue
    if a.is_unit: res.append('x%d = 1: unit ideal (no kernel vector with this coordinate non-zero, at any t)' % l); print(res[-1], flush=True); continue
    el = []
    for g in a.basis:
        d = msolve.parse_polynomial(g, order)
        if all(sum(e[:nv - 1]) == 0 for e in d): el.append({e[nv - 1]: int(c) % P for e, c in d.items()})
    if not el: res.append('x%d = 1: no element in t alone: kernel vectors exist at EVERY t (%d basis elements)' % (l, len(a.basis))); print(res[-1], flush=True); continue
    pol = nmod_poly([el[0].get(i, 0) for i in range(max(el[0]) + 1)], P)
    fac = pol.factor()[1]
    res.append('x%d = 1: kernel vectors only at the roots of a polynomial of degree %d in t; factor degrees %s; rational roots %s (%.1f s)' %
               (l, pol.degree(), sorted(f.degree() for f, mlt in fac), sorted((-int(f.coeffs()[0]) * pow(int(f.coeffs()[1]), -1, P)) % P for f, mlt in fac if f.degree() == 1), run.seconds))
    print(res[-1], flush=True)
