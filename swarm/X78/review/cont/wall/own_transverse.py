"""Own recomputation of the transverse layers of the stationary square-root wall (X78 stationary_wall.md,
wall_exceptional.md, wall_irr_second.md), from the raw rows, with the Taylor ansatz of the actual derivation:
  x = 1 + x1 T + (x20 + x21 v) T^2,  l = L + l1 T + (l20 + l21 v) T^2,  Z = A + z1 T + (z20 + z21 v) T^2,
  E T = T, E v = 1, D = -(l/2) E.  x is differentiated from its ansatz; the slope D x = 1 - x^2 + b T Z
  (h_F = 1) is imposed as separate equations.  All 12 other profile constants are unknowns.
Equations: for each of the 13 polarized rows its coefficients at the first non-identically-zero layer
and the next `order` layers, split by powers of v; the slope at T^1..T^order.
Modes:
  spectrum            : indicial 4x2 matrix of C3,W11,W30,W31 in (dl, dz) at rate r, generic A, L=2; minors
  exc                 : first layer at (B,L)=(1,2),(4,2),(4,4/3) with guard b*y=1 (Singular std, expect 1)
  generic             : first layer at L=2, symbolic A; elimination ideal in Q[A]
  second B2|quintic   : orders 0,1,2 with one log at T^2, minimal polynomial of A adjoined, guard b*y=1
"""
import sys, time, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, __import__('os').environ.get('WT', '.') + '')
from itertools import combinations
import sympy as sp
from flint import fmpq
from own_engine import load_raw, polarized, make_taylor, evaluate, PROF
from qslib import singular

ROWS = ('C3', 'L4_W11', 'W30', 'W31', 'H30', 'H31', 'H32', 'H33', 'H40', 'H41', 'H42', 'H43', 'H44')
t0 = time.time()
raw = load_raw()
pol = polarized(raw)


def equations(L, A, order, logs, N):
    ctx = make_taylor(L, A, N, order=order, logs=logs)
    R = ctx["R"]
    iv = R.names().index("v")
    eqs = {}
    info = {}
    for key in ROWS:
        s = evaluate(ctx, raw, pol[key])
        k = next(i for i, c in enumerate(s.c) if c)
        assert k + order <= N, (key, k)
        info[key] = (s.m, k)
        for j in range(order + 1):
            c = s.c[k + j]
            for dv in range(c.degrees()[iv] + 1 if c else 0):
                part = R.from_dict({ex[:iv] + (0,) + ex[iv + 1:]: q for ex, q in c.to_dict().items() if ex[iv] == dv})
                if part:
                    eqs[key, j, dv] = part
    sl = ctx["slope"]
    for j in range(1, order + 1):
        c = sl.c[j - sl.m]
        for dv in range(c.degrees()[iv] + 1 if c else 0):
            part = R.from_dict({ex[:iv] + (0,) + ex[iv + 1:]: q for ex, q in c.to_dict().items() if ex[iv] == dv})
            if part:
                eqs['slope', j, dv] = part
    return ctx, eqs, info


def used_vars(R, polys):
    names = R.names()
    return [names[i] for i in range(len(names)) if any(p.degrees()[i] > 0 for p in polys)]


def sing_std(R, polys, extra, tag, timeout=600):
    vs = used_vars(R, polys) + ['y']
    if 'A' not in vs and any('A' in e for e in extra):
        vs.append('A')
    body = singular.ring(0, vs) + '\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',' + ','.join(extra) + ';\n'
    body += 'option(redSB); ideal G=std(I);\n'
    body += singular.emit('dim', 'dim(G)') + '\n' + singular.emit('size', 'size(G)') + '\n'
    body += 'if(reduce(1,G)==0){ideal one=1; matrix Lf=lift(I,one); matrix pr=matrix(I)*Lf;' + singular.emit('unitlift', 'pr[1,1]==1') + '}\n'
    body += 'short=0; int i; for(i=1;i<=size(G) && i<=6;i++){print("BASIS "+string(G[i]));}\n'
    out = singular.run(body, timeout=timeout, max_rss_gb=1.8)
    print(tag, out.summary(), out.values, flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('BASIS'):
            print(tag, line[:600], flush=True)
    return out


def mode_spectrum():
    r, A = sp.symbols('r A')
    res = {}
    for (L, Aval, tag) in ((2, None, 'generic L=2'), (2, 1, 'B=1 L=2'), (2, 2, 'B=4 L=2'), (fmpq(4, 3), 2, 'B=4 L=4/3')):
        ctx = make_taylor(L, Aval, 4, order=0, logs=False, linear=True)
        R = ctx["R"]
        names = R.names()
        ie = names.index('e')
        mat = []
        for key in ('C3', 'L4_W11', 'W30', 'W31'):
            s = evaluate(ctx, raw, pol[key])
            # face = first coefficient that is nonzero at e = 0 or in e
            k = next(i for i, c in enumerate(s.c) if c)
            c = s.c[k]
            lin = R.from_dict({ex: q for ex, q in c.to_dict().items() if ex[ie] == 1})
            row = []
            for var in ('dl', 'dz', 'dx'):
                iv = names.index(var)
                part = R.from_dict({ex: q for ex, q in lin.to_dict().items() if ex[iv] == 1})
                expr = sp.sympify(str(part).replace('^', '**'))
                expr = expr.subs({sp.Symbol('e'): 1, sp.Symbol(var): 1})
                row.append(sp.factor(expr))
            mat.append(row)
            print(tag, key, 'layer', k, '[dl, dz, dx] =', row, flush=True)
        M2 = [[a, b] for a, b, _ in mat]
        minors = [sp.factor(M2[i][0] * M2[j][1] - M2[i][1] * M2[j][0]) for i, j in combinations(range(4), 2)]
        g = sp.factor(sp.gcd_list(minors))
        print(tag, 'gcd of the six minors', g, flush=True)
        if Aval is None:
            for rate in (0, 1, 2, 3):
                print(tag, 'rate', rate, 'gcd', sp.factor(sp.gcd_list([m.subs(r, rate) for m in minors])), flush=True)
            inv = sp.Symbol('inv')
            gb = sp.groebner(minors + [inv * A * r * (r - 2) * (r - 3) - 1], inv, A, r, order='lex')
            last = sp.factor(gb.exprs[-1])
            print(tag, 'r-polynomial in ideal (A r (r-2)(r-3) inverted):', last, flush=True)
            expect = (2*r - 3)*(5*r - 3)*(4*r**2 - 8*r + 7)*(6*r**2 - 10*r + 3)
            print(tag, 'expected product in ideal:', gb.contains(sp.expand(expect)), flush=True)
            for fac in ((2*r - 3), (5*r - 3), (4*r**2 - 8*r + 7), (6*r**2 - 10*r + 3)):
                gb2 = sp.groebner(minors + [fac, inv * A * r - 1], inv, A, r, order='lex')
                print(tag, 'on', fac, ':', [sp.factor(e) for e in gb2.exprs if not e.has(inv)], flush=True)
            # rate 2 and 3 rank drops
            for rate in (2, 3):
                gb3 = sp.groebner([m.subs(r, rate) for m in minors] + [inv * A - 1], inv, A, order='lex')
                print(tag, 'rank drop at rate', rate, ':', [sp.factor(e) for e in gb3.exprs if not e.has(inv)], flush=True)
    return res


def mode_exc():
    for (L, Aval, tag, rows) in ((2, 1, 'B=1 L=2', None), (2, 2, 'B=4 L=2', None), (fmpq(4, 3), 2, 'B=4 L=4/3', None)):
        ctx, eqs, info = equations(L, Aval, 1, False, 6)
        R = ctx["R"]
        print(tag, 'faces (nominal, skip):', info, flush=True)
        print(tag, 'equations', len(eqs), 'vars', used_vars(R, list(eqs.values())), flush=True)
        sing_std(R, list(eqs.values()), ['b*y-1'], tag)
        # the lane's six rows only
        six = [f for k, f in eqs.items() if k[0] in ('slope', 'C3', 'L4_W11', 'W30', 'W31', 'H30', 'H40')]
        sing_std(R, six, ['b*y-1'], tag + ' six rows')


def mode_generic():
    ctx, eqs, info = equations(2, None, 1, False, 6)
    R = ctx["R"]
    print('generic faces (nominal, skip):', info, flush=True)
    polys = list(eqs.values())
    vs = [v for v in used_vars(R, polys) if v != 'A']
    print('generic equations', len(polys), 'vars', vs, flush=True)
    body = singular.ring(0, vs + ['y', 'w', 'A']) + '\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',b*y-1,w*A*(A^2-1)*(A^2-4)-1;\n'
    body += 'ideal E=eliminate(I,' + '*'.join(vs + ['y', 'w']) + ');\n'
    body += 'short=0; int i; for(i=1;i<=size(E);i++){print("ELIM "+string(factorize(E[i])));}\n'
    out = singular.run(body, timeout=900, max_rss_gb=1.8)
    print('generic', out.summary(), flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('ELIM'):
            print(line[:2000], flush=True)
    # also: the stratum 9B^2-40B-32 and B=2 separately
    for mp, tag in (('9*A^4-40*A^2-32', '9B^2-40B-32'), ('A^2-2', 'B=2'),
                    ('80*A^10+217*A^8-3096*A^6-16976*A^4+66560*A^2+1536', 'quintic')):
        sing_std(R, polys, ['b*y-1', mp], 'generic first layer on ' + tag)


def mode_second(which):
    mp = {'B2': 'A^2-2', 'quintic': '80*A^10+217*A^8-3096*A^6-16976*A^4+66560*A^2+1536'}[which]
    ctx, eqs, info = equations(2, None, 2, True, 7)
    R = ctx["R"]
    print(which, 'faces (nominal, skip):', info, flush=True)
    polys = list(eqs.values())
    print(which, 'equations', len(polys), 'vars', used_vars(R, polys), flush=True)
    print(which, 'keys with v-degree 1:', sorted(str(k) for k in eqs if k[2] == 1), flush=True)
    sing_std(R, polys, ['b*y-1', mp], 'second order ' + which, timeout=1500)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['spectrum', 'exc', 'generic', 'second'])
    ap.add_argument('which', nargs='?')
    a = ap.parse_args()
    {'spectrum': mode_spectrum, 'exc': mode_exc, 'generic': mode_generic}.get(a.mode, lambda: mode_second(a.which))()
    print('time %.1f s' % (time.time() - t0))
    print('EXIT 0')
