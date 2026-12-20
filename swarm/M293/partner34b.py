"""M293. X158 L Sec. 5 with shear, third harmonic: can an ordinary curvature pole coexist with bounded logarithmic
poles of ratio r = -3/4 (the only logarithmic places left when the third harmonic is active)?

Bounded side (chart of X151 level5.md, h = 1/K, series in h^(1/3)): Riccati, Q, C, M only (lower rows, no pair).
  E = b02 - b20 = -1/4, b11 = 0, c03 = c21 (reality), X_{4/3} = 0 (forced by M4, M8 when H != 0).
Partner side (X151 infty_series.Infinity, mix_profile.fbase, as in X151 bmix.partners, with E = -1/4 and the bounded
  value c30 - c12 = 1/16 instead of r = -1/2's 1/12 and without r = -1/2's relation 4H = 2W + d - 1):
  fast (d = 12E + 7 = 4): c30 at the fast pole, its C at orders 3, 4;
  linear tilt Y^2 = -1/9 (d = -8/9), Y^2 = 5/583 (d = 5064/583): c30, the order-one T coefficient, M and N at order 2.
Variables: H = j2/n, W = n I2, C = 3 b20 + 4 c12, b = b20, F = n I4, L = n lim T (partner), N = n^4, plus the bounded
  pole's free coefficients.  Groebner basis over Q with guards H != 0, N != 0.
usage: partner34b.py <bounded order L> [types: f,0,1] [timeout]
"""
import sys, time
sys.path.insert(0, "swarm/X151"); sys.path.insert(0, "swarm/M293")
from bounded import BEng, BLoc, DEN
from spin_series import fmpq, load
import sympy as sy
from sympy import Rational as rat
from qslib import singular

Lb = int(sys.argv[1])
types = sys.argv[2].split(',') if len(sys.argv) > 2 else ['f', '0', '1']
timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 600
n, d, C, W, b, H, F, Nn, Lm, I, j2, c12, t = sy.symbols('nu d C W b20 H F N L I2 j2 c12 t')


def conv(u):
    """polynomial in nu with exponents in one class mod 4 -> polynomial in N = nu^4 (after removing nu powers)."""
    u = sy.factor(u)
    num, den = sy.fraction(sy.together(u))
    q = sy.Poly(sy.expand(num), n)
    vals = q.as_dict()
    lo = min(i[0] for i in vals)
    assert len(set(i[0] % 4 for i in vals)) == 1, vals.keys()
    return sy.expand(sum(v*Nn**((i[0] - lo)//4) for i, v in vals.items()))


# ---------------- bounded side
class QCM(BLoc):
    def step(self):
        a = self.a
        i = self.order + 1
        a.extend()
        y = a.evaluate(i, chosen=('Q', 'C', 'M'))
        todo = ['X', 'V', 'U']
        prog = True
        while prog and todo:
            prog = False
            for key in ('Ric', 'Q', 'C'):
                for v in list(todo):
                    val = a.gpivot(y[key], v)
                    if val is not None:
                        sub = {v: val}
                        for arr in (a.X, a.V, a.U):
                            arr[-1] = a.map(arr[-1], **sub)
                        y = a.plug(y, sub)
                        todo.remove(v); prog = True
                        break
                if prog:
                    break
        for v in todo:
            if i == 4 and v == 'X':          # X_{4/3} = 0 (M4, M8 with H != 0)
                sub = {v: a.zero}
            else:
                name = self.names_free[len(self.freed)]
                self.freed.append((name, v, i))
                sub = {v: a.g[name]}
            for arr in (a.X, a.V, a.U):
                arr[-1] = a.map(arr[-1], **sub)
            y = a.plug(y, sub)
        self.order = i
        for k in ('Ric', 'Q', 'C', 'M'):
            if y[k]:
                self.eqs.append((f'{k}{i}', y[k]))
        return y


t0 = time.time()
bl = QCM.__new__(QCM)
a = bl.a = BEng(Lb, pins={})
a.rows = {k: v for k, v in a.rows.items() if k in ('Q', 'C', 'M')}
bl.den = DEN; bl.eqs, bl.sol, bl.freed = [], [], []
bl.names_free = ['A', 'R', 'D'] + a.spare
bl.verbose = 0; bl.order = 0
y0 = a.evaluate(0, chosen=('Q', 'C', 'M'))
for k in ('Q', 'C', 'M'):
    if y0[k]:
        bl.eqs.append((f'{k}0', y0[k]))
for i in range(1, Lb*DEN + 1):
    bl.step()
print('bounded side: free', bl.freed, '| equations', [(k, len(f)) for k, f in bl.eqs], '| %.0f s' % (time.time() - t0), flush=True)
# bounded equations: Singular text directly from FLINT (variables of BEng), relations tie them to the partner's
BVARS = {'nu': 'vnu', 'ni': 'vni', 'W': 'vW', 'H': 'vH', 'd': 'vd', 'b20': 'vb20', 'c30': 'vc30', 'c12': 'vc12',
         'I4': 'vI4', 'Z': 'vZ', 'A': 'vA', 'R': 'vR', 'S': 'vS', 'c21': 'vc21'}


def bsing(f):
    used = [a.names[i] for i, e in enumerate(f.degrees()) if e > 0]
    for u in used:
        assert u in BVARS, u
    ix = [a.idx[u] for u in used]
    terms = {}
    for mon, c in f.to_dict().items():
        terms[tuple(int(mon[i]) for i in ix)] = c
    return singular.poly(terms, [BVARS[u] for u in used]) if used else str(f), set(BVARS[u] for u in used)


beqs = {}
for k, f in bl.eqs:
    txt, used = bsing(f)
    beqs['b' + k] = (txt, used)
    print('  ', k, len(f), sorted(used), flush=True)
# ---------------- partner side
import io
from contextlib import redirect_stdout
from infty_series import Infinity
from mix_profile import fbase
src = load(3)
src = (src[0], {k: u for k, u in src[1].items() if k in ('Q', 'C', 'M', 'C43')})


def pexp(r, h):
    from zero_norm import coeff
    return coeff(r, h, dict(ni=1/n, I2=W/n, c12=(C - 3*b)/4, j2=n*H, t=Lm/n, I4=F/n))


def partner(j):
    if j == 'f':
        with redirect_stdout(io.StringIO()):
            m, f3, f4 = fbase(src)
        d0 = sy.Integer(4)
        mp = {d: d0, I: W/n, j2: n*H, c12: (C - 3*b)/4, t: Lm/n}
        eqs = {'pc30': sy.factor((m - c12 - rat(1, 16)).subs(mp))}
        eqs['pC3'] = conv(f3.subs(mp))
        eqs['pC4'] = conv(f4.subs(mp))
        return d0, eqs
    j = int(j)
    with redirect_stdout(io.StringIO()):
        r = Infinity(j, 3, src)
        g = r.g
        r.replace(dict(b11=r.zero, b02=g['b20'] - fmpq(1, 4)))
        d0 = sy.Rational(str(r.D))
        m = r.pivot(r.evaluate(0)['M'], 'c30')
        dm = sy.factor(pexp(r, m - g['c12']) - rat(1, 16))
        r.replace(dict(c30=m))
        y = r.step(1, 0)
        assert not any(y.values())
        z = pexp(r, r.U[1] - g['t'])
        y = r.step(2, 0)
    eqs = {'pc30': dm, 'pU1': conv(z)}
    for key in ('M', 'C43'):
        eqs['p' + key + '2'] = conv(pexp(r, y[key]))
    return d0, eqs


def tosing(e, vs):
    e = sy.expand(e)
    num, den = sy.fraction(sy.together(e))
    P = sy.Poly(sy.expand(num), *vs)
    return singular.poly({m: sy.Rational(c) for m, c in P.terms()} if False else P, None)


for j in types:
    t1 = time.time()
    d0, peqs = partner(j)
    print('partner', j, 'd =', d0, flush=True)
    for k, e in peqs.items():
        print('   ', k, sorted(map(str, e.free_symbols)), str(sy.factor(e))[:400], flush=True)
    peq = {k: sy.fraction(sy.together(sy.expand(e.subs({d: d0}))))[0] for k, e in peqs.items()}
    peq = {k: e for k, e in peq.items() if e != 0}
    pv = sorted({str(s) for e in peq.values() for s in e.free_symbols})
    ren = {sy.Symbol(v): sy.Symbol('v' + v) for v in pv}
    polys = []
    for k, e in peq.items():
        polys.append(singular.poly(sy.Poly(sy.expand(e.xreplace(ren)), *sorted(ren.values(), key=str))))
    used = set('v' + v for v in pv)
    for k, (txt, u) in beqs.items():
        polys.append(txt)
        used |= u
    used |= {'vC', 'vF', 'vN', 'vnu', 'vni', 'vc12', 'vI4', 'vb20', 'vd', 'vH'}
    polys += ['vC-3*vb20-4*vc12', 'vF-vnu*vI4', 'vN-vnu^4', 'vnu*vni-1', 'vd-(%s)' % sy.Rational(d0), 'vH*zh-1', 'vN*zn-1']
    if 'vS' in used:
        polys.append('vS^2+1')
    sv = sorted(used) + ['zh', 'zn']
    allq = list(peq) + list(beqs)
    CH = int([x for x in sys.argv if x.startswith('char=')][0][5:]) if any(x.startswith('char=') for x in sys.argv) else 0
    script = singular.ring(CH, sv, 'dp') + '\nideal I = ' + ',\n'.join(polys) + ';\noption(redSB);\nideal G = std(I);\n'
    script += singular.emit('dim', 'dim(G)') + singular.emit('G', 'G')
    if 'elim' in sys.argv:
        others = '*'.join(v for v in sv if v not in ('vN', 'vnu'))
        script += 'if (dim(G) == 0) { ideal E = eliminate(G, %s*vnu); ' % others
        script += 'list Fa = factorize(E[1]); ' + singular.emit('EN', 'E') + singular.emit('factors', 'Fa[1]')
        script += singular.emit('mult', 'Fa[2]') + ' }\n'
    run = singular.run(script, timeout=timeout, max_rss_gb=2.5)
    if not run.ok:
        print('partner', j, ': NO ANSWER', run.summary(), flush=True)
        continue
    G = run.values['G']
    if 'factors' in run.values:
        print('partner', j, ': eliminant in N, factors:', run.values['factors'][:3000], '| multiplicities', run.values['mult'], flush=True)
    print('partner', j, ': char', CH, ': variables', sv, '| equations', allq, '| dim', run.values['dim'], '|',
          'UNIT' if G.strip() == '1' else 'BASIS ' + G[:2500], '| %.0f s' % (time.time() - t1), flush=True)
