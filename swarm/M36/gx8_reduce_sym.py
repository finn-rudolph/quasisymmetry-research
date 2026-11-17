"""[M36: unmodified COPY of swarm/M32/gx8_reduce_sym.py, so that the output lands in swarm/M36/runs]
M32 gx8: reduction and parity analysis of a model exported by gx7_export_sym.py (runs/<tag>.json).

1. Greedy constant-pivot elimination of kernel coordinates (parameters Pp, q11 are never eliminated); parity labels of
   the equations are kept (an even variable can only be eliminated from an even equation, an odd one from an odd one).
2. Report: remaining variables (even / odd / parameters) and equations (even / odd).
3. --mode inv:  the invariant system (o = 0, Pp = q11 = 0): even equations in the even variables; Singular: dim, vdim.
   --mode lin:  linearisation of the odd equations at the invariant locus: matrix A(e) of the parts of degree 1 in
                (o, Pp, q11); all maximal minors; Singular: is  (even equations at o = P = u11 = 0) + (maximal minors)
                the unit ideal?  If yes: at EVERY invariant solution over this (T, u12, u21) the odd directions (odd
                unknowns AND the odd second-jet parameters P, u11) are infinitesimally rigid.
   --mode full: write the full reduced system (msolve / Singular files) for the cluster.
"""
import sys, os, json, time, argparse, subprocess, itertools
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'runs')
ap = argparse.ArgumentParser()
ap.add_argument('tag')
ap.add_argument('--mode', default='report')
ap.add_argument('--maxstage', type=int, default=99)
ap.add_argument('--timeout', type=int, default=600)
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


eqs = [(st, par, parse(s)) for st, par, s in D['eqs'] if st <= A.maxstage]
t0 = time.time()
elim = []
pset = set(params)
while True:
    best = None
    for idx, (st, par, f) in enumerate(eqs):
        dg = f.degrees()
        for i, d in enumerate(dg):
            if d != 1 or names[i] in pset:
                continue
            cf = f.derivative(i)
            if cf.is_constant() and not cf.is_zero():
                key = (len(f), st)
                if best is None or key < best[0]:
                    best = (key, idx, i, int(cf.coefficient(0)))
    if best is None:
        break
    _, idx, i, cv = best
    st, par, f = eqs[idx]
    expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
    imgs = list(G); imgs[i] = expr
    new = []
    for j, (st2, par2, f2) in enumerate(eqs):
        if j == idx:
            continue
        if f2.degrees()[i] > 0:
            f2 = f2.compose(*imgs)
        if not f2.is_zero():
            new.append((st2, par2, f2))
    eqs = new
    elim.append(names[i])
seen = set(); out = []
for st, par, f in eqs:
    f = f * pow(int(f.leading_coefficient()), -1, p)
    k = str(f)
    if k not in seen:
        seen.add(k); out.append((st, par, f))
eqs = out
used = set()
for st, par, f in eqs:
    for i, d in enumerate(f.degrees()):
        if d:
            used.add(i)
vs = [names[i] for i in range(len(names)) if i in used]
ev = [v for v in vs if v[0] == 'e']; ov = [v for v in vs if v[0] == 'o']; pv = [v for v in vs if v in pset]
print('%s (stage <= %s): eliminated %d kernel coordinates; left %d equations (%d even, %d odd) in %d even %s, %d odd %s, parameters %s (%.1fs)'
      % (A.tag, A.maxstage if A.maxstage < 99 else D['L'], len(elim), len(eqs), sum(1 for e in eqs if e[1] == 'even'),
         sum(1 for e in eqs if e[1] == 'odd'), len(ev), ev, len(ov), ov, pv, time.time() - t0), flush=True)
for st, par, f in eqs:
    print('   stage %d %-4s: %5d terms, degree %2d' % (st, par, len(f), f.total_degree()))
zero_odd = list(G)
for n in ov + pv:
    zero_odd[gi[n]] = ZERO


def sing(path, vars_, polys, cmds):
    with open(path, 'w') as fh:
        fh.write('ring R = %d,(%s),dp;\nideal I =\n%s;\n%s\nquit;\n' % (p, ','.join(vars_), ',\n'.join(str(f).replace(' ', '') for f in polys), cmds))
    r = subprocess.run(['taskset', '-c', '6-9', 'timeout', str(A.timeout), 'Singular', '-q', path], capture_output=True, text=True)
    return ' '.join(r.stdout.split())[:400]


if A.mode in ('inv', 'lin'):
    inv = []
    for st, par, f in eqs:
        if par == 'even':
            f0 = f.compose(*zero_odd)
            if not f0.is_zero():
                inv.append(f0)
    for st, par, f in eqs:
        if par == 'odd':
            assert f.compose(*zero_odd).is_zero()
    print('invariant system: %d equations in %s' % (len(inv), ev))
if A.mode == 'inv':
    res = sing(os.path.join(OUT, A.tag + '_inv.sing'), ev, inv,
               'option(redSB); ideal J = std(I); print("DIM"); dim(J); print("VDIM"); vdim(J);')
    print('Singular:', res)
if A.mode == 'lin':
    lv = ov + pv
    rows = []
    for st, par, f in eqs:
        if par != 'odd':
            continue
        row = []
        for n in lv:
            row.append(f.derivative(gi[n]).compose(*zero_odd))
        rows.append(row)
    print('linearised odd system: %d equations x %d odd directions %s' % (len(rows), len(lv), lv))
    n = len(lv)

    def det(M):
        if len(M) == 1:
            return M[0][0]
        tot = ZERO
        for j in range(len(M)):
            if M[0][j].is_zero():
                continue
            sub = [r[:j] + r[j + 1:] for r in M[1:]]
            d = det(sub)
            tot = tot + (M[0][j] * d if j % 2 == 0 else -(M[0][j] * d))
        return tot
    minors = []
    t1 = time.time()
    for comb_ in itertools.combinations(range(len(rows)), n):
        d = det([rows[i] for i in comb_])
        if not d.is_zero():
            minors.append(d)
        if time.time() - t1 > 300 or len(minors) >= 12:
            break
    print('non-zero maximal minors computed: %d, terms %s, degrees %s (%.1fs)'
          % (len(minors), [len(m) for m in minors], [m.total_degree() for m in minors], time.time() - t1), flush=True)
    res = sing(os.path.join(OUT, A.tag + '_lin.sing'), ev, inv + minors,
               'ideal J = std(I); print("DIM"); dim(J); print("SIZE"); size(J); print("FIRST"); J[1];')
    print('Singular (invariant equations + minors):', res)
if A.mode == 'full':
    path = os.path.join(OUT, A.tag + '_red.ms')
    with open(path, 'w') as fh:
        fh.write(','.join(vs) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for st, par, f in eqs) + '\n')
    print('written', os.path.relpath(path, os.path.join(HERE, '..', '..')), ':', len(eqs), 'equations in', len(vs), 'variables')
