"""Prior-art check M60: (AX)(i) at stage L on a GENERAL line (h0, g0, s0) = P + t D, M31's exporter with all three
parameters symbolic, the line substituted mod p into the raw conditions, lin_elim with t-pivots, msolve unsplit with
guard h0 g0 s0 (on the line) * pivot guards.
usage: stage_gline.py L "h0(t)" "g0(t)" "s0(t)" p timeout threads [plant]"""
import sys, os, time, random
sys.path.insert(0, 'swarm/M31')
import qexp, sympy
from flint import nmod_mpoly_ctx
from qslib import msolve
from qslib.engines.axis import lin_elim

L = int(sys.argv[1]); ex = sys.argv[2:5]; p = int(sys.argv[5]); tmo = float(sys.argv[6]); thr = int(sys.argv[7])
plant = int(sys.argv[8]) if len(sys.argv) > 8 else 0
OUT = os.environ['OUT']
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
print('raw: %d conds, %.1fs' % (len(E.conditions), time.time() - t0), flush=True)
N2 = [n for n in names if n not in ('h0', 'g0', 's0')] + ['t']
C2 = nmod_mpoly_ctx.get(N2, p, 'degrevlex')
g2 = dict(zip(N2, C2.gens()))
T = sympy.Symbol('t')


def lin(e):
    P = sympy.Poly(sympy.sympify(e), T)
    acc = C2.from_dict({})
    for (m,), c in P.terms():
        c = sympy.Rational(c)
        acc += C2.constant(int(c.p) * pow(int(c.q), -1, p) % p) * g2['t'] ** m
    return acc


lv = dict(zip(('h0', 'g0', 's0'), [lin(e) for e in ex]))
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
img = [lv[n] if n in lv else g2[n] for n in names]


def red(f):
    d = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        v = int(c.p) * pow(int(c.q), -1, p) % p
        if v:
            d[tuple(m)] = v
    return C.from_dict(d)


polys = []
for st, lab, f in E.conditions:
    g = red(f).compose(*img, ctx=C2)
    if not g.is_zero():
        polys.append(g)
print('substituted: %d polys (%.1fs)' % (len(polys), time.time() - t0), flush=True)
red_polys, subs, guards = lin_elim(polys, N2, p, params=('t',), parameter_pivots=True)
vs = [n for i, n in enumerate(N2) if any(f.degrees()[i] for f in red_polys)]
print('core: %d polys in %s; tdeg %s; guards %s; %.1fs' % (
    len(red_polys), vs, [f.total_degree() for f in red_polys], [str(g) for g in guards], time.time() - t0), flush=True)
unk = [n for n in vs if n != 't']
outn = unk + ['t']
CO = nmod_mpoly_ctx.get(outn, p, 'degrevlex')
go = dict(zip(outn, CO.gens()))
im2 = [go[n] if n in go else CO.from_dict({}) for n in N2]
G = [f.compose(*im2, ctx=CO) for f in red_polys]
gd = (lv['h0'] * lv['g0'] * lv['s0']).compose(*im2, ctx=CO)
for g in guards:
    gd = gd * g.compose(*im2, ctx=CO)
if plant:
    rnd = random.Random(plant)
    pt = [rnd.randrange(1, p) for _ in outn]
    G = [f - CO.constant(int(f(*pt))) for f in G]
    assert int(gd(*pt)) != 0
tag = 'G%d_%s_%d%s' % (L, '_'.join(e.replace('*', '').replace('+', 'p').replace('-', 'm') for e in ex), p,
                       '_plant%d' % plant if plant else '')
path = os.path.join(OUT, tag + '.ms')
msolve.write_input(path, G, p, outn, guards=[gd])
print('input written (%.1fs)' % (time.time() - t0), flush=True)
r = msolve.run_msolve(path, timeout=tmo, mode='g2', threads=thr, linalg=44, max_pairs=300, verbose=2,
                      log_path=path + '.log')
ans = r.answer
print('RESULT', tag, 'status=%s' % ans.status, 'reason=%s' % ans.reason[:200], 'secs=%.1f' % r.seconds,
      'maxrss_kb=%s' % (r.max_rss_kb,), 'timed_out=%s' % r.timed_out, flush=True)
if ans.ok and ans.status != 'UNIT':
    lms = [msolve._leading_monomial(b) for b in ans.basis]
    print('vdim', msolve.vdim(lms, list(ans.variables)), flush=True)
print('tail', r.stderr_tail[-500:])
