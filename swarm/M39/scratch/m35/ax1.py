"""(AX_p) on a slice: conditions of stage L at an axis-type point, msolve mod p.
  --mode i   : s0 != 0 (number): is the ideal the unit ideal?                       [(AX_p)(i)]
  --mode iia : s0 = 0: are nr2, ni2 in the radical?                                 [(ii-a)]
  --mode iib : s0 = 0, n_2 = 0: are s1, nr3, ni3 in the radical?                    [(ii-b)]
  --mode all : s0 = 0: are s1, nr2, ni2, nr3, ni3 in the radical?
Targets are tested one at a time by Rabinowitsch (1 - tau * target)."""
import sys, os, time, argparse, subprocess
from fractions import Fraction
from pcross import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', default='1'); ap.add_argument('--g0', default='6'); ap.add_argument('--s0', default='0')
ap.add_argument('--p0', default='1/2'); ap.add_argument('--l0', default='-1/3')
ap.add_argument('--vac', type=int, default=0)
ap.add_argument('--mode', default='iib')
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--maxlevel', type=int, default=99)
ap.add_argument('--tag', default='ax')
ap.add_argument('--elim', type=int, default=1)
ap.add_argument('--pelim', type=int, default=0)   # 1: also eliminate with pivots that are polynomials in the symbolic parameters (recorded as guards, saturated)
ap.add_argument('--plast', type=int, default=0)   # 1: write the symbolic parameters LAST in the variable list (for msolve -e)
ap.add_argument('--symcheck', type=int, default=0)   # 1: print what the eliminated deviations are on nr2 = ni2 = nr3 = 0
ap.add_argument('--guards', default='')      # comma-separated polynomials in the parameters that are inverted (saturation)
A = ap.parse_args()
par = {k: (getattr(A, k) if getattr(A, k) in ('sym', 'line') else Fraction(getattr(A, k))) for k in ('h0', 'g0', 's0', 'p0', 'l0')}
t0 = time.time()
NZG = 24
SB, LS, info = crossing(A.L, par, p=A.p, vac=bool(A.vac), s0zero=(A.mode != 'i'), n2zero=(A.mode == 'iib'), verbose=False,
                         extra_names=['zg%d' % i for i in range(100, 100 + NZG)] if A.pelim else ())
cs = [c for c in conditions(SB, LS, A.L) if c[0] <= A.maxlevel]
polys = []
seen = set()
for n, nm, r, f in cs:
    s = str(f)
    if s not in seen:
        seen.add(s); polys.append(f)
PARAMS = [k for k in ('h0', 'g0', 's0', 'p0', 'l0') if par[k] == 'sym']
GUARDS = []          # irreducible parameter polynomials inverted by the elimination (flint polynomials)


def lin_elim(polys, protect=(), ppiv=False):
    """repeatedly: a polynomial c*v + g, g free of v, with c a non-zero NUMBER (or, if ppiv, a non-zero polynomial in
    the symbolic parameters only) gives v = -g/c; substitute everywhere, fraction-free: h -> sum_k h_k (-g)^k c^(d-k).
    Parameter pivots are recorded in GUARDS (the reduced system is equivalent to the original one where they do not
    vanish).  Returns (reduced polys, list of (variable, numerator -g, pivot c))."""
    ctx, names = SB.ctx, SB.names
    gens = list(ctx.gens())
    zero = ctx.from_dict({})
    pset = set(PARAMS)

    def ptype(c):
        if c.is_zero():
            return None
        if c.total_degree() == 0:
            return 'num'
        if ppiv and all(names[i] in pset for i, dg in enumerate(c.degrees()) if dg):
            return 'par'
        return None
    subs = []
    polys = [f for f in polys if not f.is_zero()]
    while True:
        best = None
        for f in polys:
            dg = f.degrees()
            for i, dgi in enumerate(dg):
                if dgi != 1 or names[i] in protect or names[i].startswith('zg'):
                    continue
                c = f.derivative(i)
                pt = ptype(c)
                if pt is None:
                    continue
                key = (0 if pt == 'num' else 1, len(c), len(f))
                if best is None or key < best[0]:
                    best = (key, f, i, c, pt)
        if best is None:
            break
        _, f, i, c, pt = best
        mg = -(f - c * gens[i])                       # v = mg / c
        if pt == 'par':
            for q, e in c.factor()[1]:
                if all(str(q) != str(g_) for g_ in GUARDS):
                    GUARDS.append(q)
        subs.append((names[i], mg, c))
        img0 = list(gens); img0[i] = zero
        new = []
        for h_ in polys:
            if h_ is f:
                continue
            d = h_.degrees()[i]
            if d == 0:
                new.append(h_); continue
            acc = zero; cur = h_; fact = 1
            for k in range(d + 1):
                hk = cur.compose(*img0, ctx=ctx) * pow(fact, -1, A.p)
                if not hk.is_zero():
                    acc = acc + hk * mg ** k * c ** (d - k)
                cur = cur.derivative(i); fact *= (k + 1)
            # remove the powers of the guards introduced by the fraction-free substitution (units off the guard loci)
            for q in GUARDS:
                while not acc.is_zero():
                    quo, rem = divmod(acc, q)
                    if not rem.is_zero():
                        break
                    acc = quo
            if not acc.is_zero():
                new.append(acc)
        polys = new
    return polys, subs
nraw = len(polys)
if A.elim:
    tgs = {'i': [], 'iia': ['nr2', 'ni2'], 'iib': ['s1', 'nr3', 'ni3'], 'all': ['s1', 'nr2', 'ni2', 'nr3', 'ni3']}[A.mode]
    polys, subs = lin_elim(polys, protect=tgs + ['h0', 'g0', 's0', 'p0', 'l0'], ppiv=bool(A.pelim))
    seen = set(); pp_ = []
    for f in polys:
        s_ = str(f)
        if s_ not in seen:
            seen.add(s_); pp_.append(f)
    polys = pp_
    print('   linear elimination: %d -> %d conditions; eliminated: %s' % (nraw, len(polys), ' '.join(n for n, _, _ in subs)), flush=True)
    if GUARDS:
        print('   guards (parameter pivots, irreducible factors): ' + ' ; '.join(str(g_) if len(g_) <= 12 else '[%d terms, degree %d]' % (len(g_), g_.total_degree()) for g_ in GUARDS), flush=True)
    if A.symcheck:
        # express every eliminated variable through the remaining ones (numeric pivots only), then put nr2 = ni2 = nr3 = 0
        assert not GUARDS, 'symcheck is implemented for numeric pivots'
        ctx_, gens_ = SB.ctx, list(SB.ctx.gens())
        img = list(gens_)
        fin = {}
        for nme, mg, c in reversed(subs):
            e_ = mg.compose(*img, ctx=ctx_) * pow(int(c.coeffs()[0]), -1, A.p)
            fin[nme] = e_
            img[SB.names.index(nme)] = e_
        kill = list(gens_)
        for nme in ('nr2', 'ni2', 'nr3'):
            if nme in SB.names:
                kill[SB.names.index(nme)] = ctx_.from_dict({})
        dev = [n for n in fin if n[0] == 's' or n[:2] in ('nr', 'ni')]
        bad = [n for n in dev if not fin[n].compose(*kill, ctx=ctx_).is_zero()]
        rest = [n for n in fin if n not in dev]
        badp = sum(1 for f in polys if not f.compose(*kill, ctx=ctx_).is_zero())
        print('   symcheck: eliminated deviations (s_n, nr_n, ni_n): %d, of which NOT zero on nr2 = ni2 = nr3 = 0: %s; other eliminated unknowns: %s; remaining conditions not vanishing there: %d of %d'
              % (len(dev), bad if bad else 'none', ' '.join(rest) if rest else 'none', badp, len(polys)), flush=True)
    if not polys:
        print('   no condition left'); sys.exit(0)
used = set()
for f in polys:
    for i, dg in enumerate(f.degrees()):
        if dg:
            used.add(SB.names[i])
vs = [n for n in SB.names if n in used]
lin = [str(f) for f in polys if f.total_degree() == 1]
print('%s: stage %d, mode %s, vac %d, p %d, (h0,g0,s0,p0,l0) = (%s,%s,%s,%s,%s): %d conditions (%d linear), %d unknowns, max terms %d, max degree %d  (%.0f s)'
      % (A.tag, A.L, A.mode, A.vac, A.p, A.h0, A.g0, A.s0 if A.mode == 'i' else '0', A.p0, A.l0, len(polys), len(lin), len(vs),
         max(len(f) for f in polys), max(f.total_degree() for f in polys), time.time() - t0), flush=True)
os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
def msolve(extra_names, extra_polys, label):
    """write the msolve input; it is run afterwards from the plain shell by axrun.sh (msolve must not run under ulimit -v)"""
    fn = os.path.join(HERE, 'runs', '%s_%s.ms' % (A.tag, label))
    gl = [g_ for g_ in A.guards.split(',') if g_]
    auto = []
    for i, g_ in enumerate(GUARDS):
        zv = SB.gen['zg%d' % (100 + i)]
        auto.append(str(SB.o - zv * g_))
        extra_names = extra_names + ['zg%d' % (100 + i)]
    extra_polys = extra_polys + auto
    extra_names = extra_names + ['zg%d' % i for i in range(len(gl))]
    def expand_guard(i, g_):
        """1 - zg_i * guard, expanded, without parentheses, and with every numeric coefficient in LEADING position:
        msolve 0.11.0 silently ignores a number that is not the first factor of a monomial ('zg1*16*h0' is read as
        'zg1*h0'; checked 17 Nov on 1-zg1*16*x-zg1*8*y, x-3, y-5: it returned zg1 = 1/8 instead of 1/88)."""
        import re
        out = '1'
        for t in re.findall(r'[+-]?[^+-]+', g_.replace(' ', '')):
            sign = '+' if t.startswith('-') else '-'
            fac = t.lstrip('+-').split('*')
            co = 1
            for f_ in fac:
                if f_.isdigit():
                    co *= int(f_)
            vs_ = [f_ for f_ in fac if not f_.isdigit()]
            assert vs_, 'a guard must not contain a constant term'
            out += sign + ('%d*' % co if co != 1 else '') + 'zg%d*' % i + '*'.join(vs_)
        return out
    extra_polys = extra_polys + [expand_guard(i, g_) for i, g_ in enumerate(gl)]
    with open(fn, 'w') as fh:
        vlist = extra_names + vs
        if A.plast:
            vlist = [v_ for v_ in vlist if v_ not in PARAMS] + [v_ for v_ in vlist if v_ in PARAMS]
        fh.write(','.join(vlist) + '\n' + str(A.p) + '\n')
        fh.write(',\n'.join([s.replace(' ', '') for s in extra_polys] + [str(f).replace(' ', '') for f in polys]) + '\n')
    return 'written ' + os.path.basename(fn)
if A.mode == 'i':
    print('   unit ideal?  ', msolve([], [], 'base'), flush=True)
else:
    tg = {'iia': ['nr2', 'ni2'], 'iib': ['s1', 'nr3', 'ni3'], 'all': ['s1', 'nr2', 'ni2', 'nr3', 'ni3']}[A.mode]
    print('   base ideal:  ', msolve([], [], 'base'), flush=True)
    for t in tg:
        if t not in vs:
            print('   target %s: does not occur in the conditions' % t); continue
        print('   target %-4s in the radical?  ' % t, msolve(['tau'], ['1-tau*%s' % t], t), flush=True)
