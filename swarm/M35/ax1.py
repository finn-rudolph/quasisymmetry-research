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
ap.add_argument('--guards', default='')      # comma-separated polynomials in the parameters that are inverted (saturation)
A = ap.parse_args()
par = {k: ('sym' if getattr(A, k) == 'sym' else Fraction(getattr(A, k))) for k in ('h0', 'g0', 's0', 'p0', 'l0')}
t0 = time.time()
SB, LS, info = crossing(A.L, par, p=A.p, vac=bool(A.vac), s0zero=(A.mode != 'i'), n2zero=(A.mode == 'iib'), verbose=False)
cs = [c for c in conditions(SB, LS, A.L) if c[0] <= A.maxlevel]
polys = []
seen = set()
for n, nm, r, f in cs:
    s = str(f)
    if s not in seen:
        seen.add(s); polys.append(f)
def lin_elim(polys, protect=()):
    """repeatedly: a polynomial c*v + g with c a non-zero NUMBER and g free of v gives v = -g/c; substitute everywhere.
    Returns (reduced polys, list of (variable, expression)).  Variables in `protect` are not eliminated."""
    ctx, names = SB.ctx, SB.names
    gens = list(ctx.gens())
    subs = []
    polys = [f for f in polys if not f.is_zero()]
    while True:
        best = None
        for f in polys:
            dg = f.degrees()
            for i, dgi in enumerate(dg):
                if dgi != 1 or names[i] in protect:
                    continue
                c = f.derivative(i)
                if c.total_degree() != 0:
                    continue
                if best is None or len(f) < best[2]:
                    best = (f, i, len(f), c)
        if best is None:
            break
        f, i, _, c = best
        cinv = pow(int(c.coeffs()[0]), -1, A.p)
        expr = -(f - c * gens[i]) * cinv
        img = list(gens); img[i] = expr
        subs.append((names[i], expr))
        new = []
        for g_ in polys:
            if g_ is f:
                continue
            h_ = g_.compose(*img, ctx=ctx) if g_.degrees()[i] else g_
            if not h_.is_zero():
                new.append(h_)
        polys = new
    return polys, subs
nraw = len(polys)
if A.elim:
    tgs = {'i': [], 'iia': ['nr2', 'ni2'], 'iib': ['s1', 'nr3', 'ni3'], 'all': ['s1', 'nr2', 'ni2', 'nr3', 'ni3']}[A.mode]
    polys, subs = lin_elim(polys, protect=tgs + ['h0', 'g0', 's0', 'p0', 'l0'])
    seen = set(); pp_ = []
    for f in polys:
        s_ = str(f)
        if s_ not in seen:
            seen.add(s_); pp_.append(f)
    polys = pp_
    print('   linear elimination: %d -> %d conditions; eliminated: %s' % (nraw, len(polys), ' '.join(n for n, _ in subs)), flush=True)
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
        fh.write(','.join(extra_names + vs) + '\n' + str(A.p) + '\n')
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
