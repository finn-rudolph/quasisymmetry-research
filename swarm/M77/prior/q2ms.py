"""M77 prior-art check (I48): the second-order system as one polynomial system for msolve (calibration of cost).

Unknowns: a2..a6, v (v_s0 = 1), w (w_s0 = 0), beta = (beta_h0, beta_g0, beta_a2..beta_a6); a7 fixed (a product
coordinate). Equations (from q2build.py's tables, mod p):
    J(y) v = 0,    J(y) w + sum_m beta_m (d_m J)(y) v + Q_y(v, v) = 0,
i.e. the order-t^2 equation of an arc x = t v + t^2 w, y = y* + t beta (second.py, (h0, g0) moving). [1] = no point of
the normalized resonance scheme over this (h0, g0) where the class of Q(v, v) vanishes (mod p).
usage: [NORUN=1] [NOQ=1] [THREADS=n] [MSPATH=file.ms] q2ms.py TABLE.pkl p h0 g0 [timeout]     h0, g0: integers or 'sym' (then unknowns, with the chart guard
       t * h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0)(g0 + 6h0) - 1 = 0)
"""
import sys, os, time, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

tab, p = sys.argv[1], int(sys.argv[2])
SYMH, SYMG = sys.argv[3] == 'sym', sys.argv[4] == 'sym'
h = 1 if SYMH else int(sys.argv[3])
g = 1 if SYMG else int(sys.argv[4])
tmo = float(sys.argv[5]) if len(sys.argv) > 5 else 600
D = pickle.load(open(tab, 'rb'))
yv, xs, NR = D['yv'], D['xs'], len(D['labels'])
NXv = len(xs) - 1
A = ['a%dv' % k for k in range(2, 7)]
names = A + ['v_' + x for x in xs[1:]] + ['w_' + x for x in xs[1:]] + ['b_h0', 'b_g0'] + ['b_' + a for a in A]
names += (['h0'] if SYMH else []) + (['g0'] if SYMG else []) + (['tg'] if SYMH or SYMG else [])
ix = {n: i for i, n in enumerate(names)}
a7 = 12345 % p
NV = len(names)


def mono(ye, extra):
    """exponent tuple for a y-monomial (h0, g0 numeric unless symbolic; a7 numeric) times the listed unknowns"""
    e = [0] * NV
    for k, a in enumerate(A):
        e[ix[a]] += ye[2 + k]
    if SYMH:
        e[ix['h0']] += ye[0]
    if SYMG:
        e[ix['g0']] += ye[1]
    for n in extra:
        e[ix[n]] += 1
    return e


def scal(ye):
    return (1 if SYMH else pow(h, ye[0], p)) * (1 if SYMG else pow(g, ye[1], p)) * pow(a7, ye[-1], p) % p


rows1 = [dict() for _ in range(NR)]
rows2 = [dict() for _ in range(NR)]


def add(row, e, c):
    e = tuple(e)
    row[e] = (row.get(e, 0) + c) % p


for i, j, ye, c in D['J']:
    s = c * scal(ye) % p
    if s == 0:
        continue
    vx = [] if j == 0 else ['v_' + xs[j]]
    add(rows1[i], mono(ye, vx), s)
    if j > 0:
        add(rows2[i], mono(ye, ['w_' + xs[j]]), s)
    # beta terms: d_m J_ij * v_j * beta_m, m over h0, g0, a2..a6
    for m, nm in enumerate(['h0', 'g0'] + A):
        k = m                                   # index into ye
        if ye[k] == 0:
            continue
        ye2 = list(ye); ye2[k] -= 1
        s2 = c * ye[k] * scal(ye2) % p
        if s2:
            add(rows2[i], mono(ye2, vx + ['b_' + nm]), s2)
NOQ = os.environ.get('NOQ', '') == '1'          # control: without Q(v, v) the system has the solutions w = beta = 0
for i, j, k, ye, c in ([] if NOQ else D['Q']):
    s = c * scal(ye) % p
    if s == 0:
        continue
    ex = [n for n in (j, k) if n > 0]
    add(rows2[i], mono(ye, ['v_' + xs[n] for n in ex]), s)
polys = [{e: c for e, c in r.items() if c} for r in rows1 + rows2]
polys = [P for P in polys if P]
if SYMH or SYMG:
    # guard: tg * h0 g0 (g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0)(g0 + 6h0) - 1, expanded over Z/p
    from flint import nmod_mpoly_ctx, Ordering
    ctx = nmod_mpoly_ctx.get(names, modulus=p, ordering=Ordering.degrevlex)
    G = dict(zip(names, ctx.gens()))
    H0 = G['h0'] if SYMH else ctx.from_dict({tuple([0] * NV): h})
    G0 = G['g0'] if SYMG else ctx.from_dict({tuple([0] * NV): g})
    gd = G['tg'] * H0 * G0 * (G0 + 8 * H0) * (G0 + 16 * H0) * (G0 - 2 * H0) * (G0 - 8 * H0) * (G0 + 6 * H0) - 1
    polys.append({tuple(e): int(c) for e, c in gd.to_dict().items()})
path = os.environ.get('MSPATH') or os.path.join(ROOT, 'swarm', 'M77', 'scratch', 'q2ms_%s_%s_p%d.ms' % (
    sys.argv[3], sys.argv[4], p))
info = msolve.write_input(path, polys, p, names)
if os.environ.get('NORUN', '') == '1':        # write the input only (e.g. for a cluster job), print its hash
    print('wrote %s: %d unknowns, %d equations, %d bytes, sha256 %s' % (path, NV, len(polys), os.path.getsize(path),
                                                                    info.sha256))
    sys.exit(0)
t0 = time.time()
run = msolve.run_msolve(path, timeout=tmo, mode='g2', threads=int(os.environ.get('THREADS', '4')))
ans = run.answer
res = 'NO ANSWER (%s)' % ans.reason if not ans.ok else ('[1]' if ans.is_unit else 'not unit, %d elements' % len(ans.basis))
print('%s(h0, g0) = (%s, %s) mod %d: %d unknowns, %d equations, sha256 %s; %.1fs, maxrss %s kB: %s' % (
    'CONTROL without Q: ' if NOQ else '', sys.argv[3], sys.argv[4], p, NV, len(polys), info.sha256[:16], run.seconds, run.max_rss_kb, res), flush=True)
