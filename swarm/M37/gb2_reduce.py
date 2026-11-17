"""M37 gb2: reduction of a model exported by gb1_export_base.py (runs/<tag>.json) and msolve / Singular input.
Greedy constant-pivot elimination of kernel coordinates (as M32's gx8; the two parameters q11, Tt are kept), stages
<= --maxstage; then writes runs/<tag>_red<ST>.ms (msolve: variables, prime, generators; every coefficient reduced mod p
and FIRST in its monomial, no parentheses: the msolve caveats of swarm/ORCH/HANDOFF.md) and prints the sizes.
--sat adds the Rabinowitsch generator 1 - zz*(strain guard) for the guard s2 = (u12 + u21)/2 != 0 OR u11 != 0 ... not
needed over a base point with x != 0 (see README): the guards W0 != 0 and "not invariant" are built into the slice;
jets with S(0) = 0 need q11 = 0 and 2 Tt = y + t, and are removed by --sat (generator 1 - zz*q11 or 1 - zz*(2Tt - y - t)).
usage: gb2_reduce.py tag [--maxstage 10] [--sat q11|s2] [--noelim] [--maxelim N]"""
import sys, os, json, time, argparse
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'runs')
ap = argparse.ArgumentParser()
ap.add_argument('tag'); ap.add_argument('--maxstage', type=int, default=99); ap.add_argument('--sat', default='')
ap.add_argument('--noelim', action='store_true', help='write the model as exported (all kernel coordinates as variables)')
ap.add_argument('--maxelim', type=int, default=10 ** 9, help='stop the elimination after this many variables')
ap.add_argument('--maxlen', type=int, default=10 ** 9, help='use only pivot equations with at most this many terms')
A = ap.parse_args()
D = json.load(open(os.path.join(OUT, A.tag + '.json')))
names, p, params = D['names'], D['p'], D['params']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens()); gi = {n: i for i, n in enumerate(names)}
ZERO = ctx.from_dict({})


def parse(s):
    d = {}
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e); d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


ST = min(A.maxstage, D['L'])
eqs = [(st, parse(s)) for st, par, s in D['eqs'] if st <= ST]
t0 = time.time()
elim = []; pset = set(params)
while not A.noelim and len(elim) < A.maxelim:
    best = None
    for idx, (st, f) in enumerate(eqs):
        dg = f.degrees()
        for i, d in enumerate(dg):
            if d != 1 or names[i] in pset:
                continue
            cf = f.derivative(i)
            if cf.is_constant() and not cf.is_zero() and len(f) <= A.maxlen:
                key = (len(f), st)
                if best is None or key < best[0]:
                    best = (key, idx, i, int(cf.coefficient(0)))
    if best is None:
        break
    _, idx, i, cv = best
    st, f = eqs[idx]
    expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
    imgs = list(G); imgs[i] = expr
    new = []
    for j, (st2, f2) in enumerate(eqs):
        if j == idx:
            continue
        if f2.degrees()[i] > 0:
            f2 = f2.compose(*imgs)
        if not f2.is_zero():
            new.append((st2, f2))
    eqs = new
    elim.append(names[i])
seen = set(); out = []
for st, f in eqs:
    f = f * pow(int(f.leading_coefficient()), -1, p)
    k = str(f)
    if k not in seen:
        seen.add(k); out.append((st, f))
eqs = out
used = set()
for st, f in eqs:
    for i, d in enumerate(f.degrees()):
        if d:
            used.add(i)
vs = [names[i] for i in range(len(names)) if i in used]
print('%s (stage <= %d): eliminated %d kernel coordinates; left %d equations in %d variables %s (%.1fs)'
      % (A.tag, ST, len(elim), len(eqs), len(vs), vs, time.time() - t0), flush=True)
for st in sorted(set(s for s, f in eqs)):
    fs = [f for s, f in eqs if s == st]
    print('   stage %2d: %3d equations, terms %d..%d, degrees %d..%d' % (st, len(fs), min(len(f) for f in fs), max(len(f) for f in fs),
                                                                    min(f.total_degree() for f in fs), max(f.total_degree() for f in fs)))
polys = [str(f).replace(' ', '') for st, f in eqs]
if A.sat:
    y, t = D['y'], D['t']
    g = 'q11' if A.sat == 'q11' else '2*Tt+%d' % ((-(y + t)) % p)
    vs = vs + ['zz']
    # 1 - zz*g, written with the coefficient first in every monomial
    polys.append('1+%d*zz*q11' % (p - 1) if A.sat == 'q11' else '1+%d*zz*Tt+%d*zz' % ((p - 2) % p, (y + t) % p))
for s in polys:
    assert '(' not in s
fn = os.path.join(OUT, '%s_%s%d%s.ms' % (A.tag, 'raw' if A.noelim else ('mid%d_' % A.maxlen if A.maxlen < 10 ** 9 else 'red'), ST, ('_sat' + A.sat) if A.sat else ''))
with open(fn, 'w') as fh:
    fh.write(','.join(vs) + '\n%d\n' % p + ',\n'.join(polys) + '\n')
print('written %s (%d generators, %d variables, %.1f MB)' % (fn, len(polys), len(vs), os.path.getsize(fn) / 1e6))
