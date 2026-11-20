"""Prior-art check M60: (AX)(i) on a coordinate line at stage L (10 or 11), M31's exporter, mod-p linear elimination
with line-parameter pivots (qslib lin_elim), then msolve on the unsplit system with guard t * (pivot guards).
usage: stage_line.py L h0 g0 s0 p timeout threads [plant]   (exactly one of h0,g0,s0 is 'sym'; it is called t)
Writes only to the scratch directory given by $OUT."""
import sys, os, time, json, random
sys.path.insert(0, 'swarm/M31')
import qexp
from flint import nmod_mpoly_ctx
from qslib import msolve
from qslib.engines.axis import lin_elim

L = int(sys.argv[1]); vals = sys.argv[2:5]; p = int(sys.argv[5]); tmo = float(sys.argv[6]); thr = int(sys.argv[7])
plant = int(sys.argv[8]) if len(sys.argv) > 8 else 0
OUT = os.environ['OUT']
t0 = time.time()
E = qexp.QEng(L, vals[0], vals[1], vals[2], verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
print('raw: %d conds, %.1fs' % (len(E.conditions), time.time() - t0), flush=True)
syms = [n for n, v in zip(['h0', 'g0', 's0'], vals) if v == 'sym']
pn = ['t', 'u'][:len(syms)]
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')


def red(f):
    d = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        v = int(c.p) * pow(int(c.q), -1, p) % p if hasattr(c, 'q') else int(c) % p
        if v:
            d[tuple(m)] = v
    return C.from_dict(d)


polys = [red(f) for st, lab, f in E.conditions]
polys = [f for f in polys if not f.is_zero()]
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys)]
print('used vars', len(used), flush=True)
red_polys, subs, guards = lin_elim(polys, names, p, params=tuple(syms), parameter_pivots=True)
vs = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in red_polys)]
print('core: %d polys in %s; tdeg %s; terms %s; guards %s; %.1fs' % (
    len(red_polys), vs, [f.total_degree() for f in red_polys], [len(f) for f in red_polys],
    [str(g) for g in guards], time.time() - t0), flush=True)
# rename into a small context: unknowns first, t last
unk = [n for n in vs if n not in syms]
outn = unk + pn
CO = nmod_mpoly_ctx.get(outn, p, 'degrevlex')
img = []
go = dict(zip(outn, CO.gens()))
for n in names:
    if n in syms:
        img.append(go[pn[syms.index(n)]])
    elif n in unk:
        img.append(go[n])
    else:
        img.append(CO.from_dict({}))
G = [f.compose(*img, ctx=CO) for f in red_polys]
gd = CO.constant(1)
for q in pn:
    gd = gd * go[q]
for g in guards:
    gd = gd * g.compose(*img, ctx=CO)
if plant:
    rnd = random.Random(plant)
    pt = [rnd.randrange(1, p) for _ in outn]
    G = [f - CO.constant(int(f(*pt))) for f in G]
    gd_val = int(gd(*pt))
    assert gd_val != 0
tag = 'L%d_%s_%s%s' % (L, '_'.join(vals), p, '_plant%d' % plant if plant else '')
path = os.path.join(OUT, tag + '.ms')
wi = msolve.write_input(path, G, p, outn, guards=[gd])
print('input written: %s (%.1fs)' % (path, time.time() - t0), flush=True)
r = msolve.run_msolve(path, timeout=tmo, mode='g2', threads=thr, linalg=44, max_pairs=300, verbose=2,
                      log_path=path + '.log')
ans = r.answer
print('RESULT', tag, 'status=%s' % ans.status, 'reason=%s' % ans.reason[:200], 'secs=%.1f' % r.seconds,
      'maxrss_kb=%s' % (r.max_rss_kb,), 'timed_out=%s' % r.timed_out, flush=True)
if ans.ok and ans.status != 'UNIT':
    try:
        lms = [msolve._leading_monomial(b) for b in ans.basis]
        print('vdim', msolve.vdim(lms, list(ans.variables)), flush=True)
    except Exception as e:
        print('vdim err', e)
print('tail', r.stderr_tail[-800:])
