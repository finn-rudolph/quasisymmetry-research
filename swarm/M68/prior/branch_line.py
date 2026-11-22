"""M68 prior-art test, part 4b: the ramification of the stage-9 cover over one random line, as one 0-dimensional
msolve system: x (5 unknowns), t (line parameter), w (kernel vector):
    core[0..4](P0 + t d; x) = 0,   J(P0 + t d; x) w = 0 (J = d core / d x),   c . w = 1  (c random);
its degree (vdim) counts the ramification points over the line with multiplicity (simple branch points count 1).
The line is the one of line_degree.py with seed 3 (P0, d read from line_trace_p65521.json).
usage: python swarm/M68/prior/branch_line.py TIMEOUT WORKDIR
Last updated 2026-11-22 11:08 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
from qslib.msolve import write_input, run_msolve, UNIT
TO, W = float(sys.argv[1]), sys.argv[2]
p = 65521
info = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'line_trace_p65521.json')))
P0, D = info['P0'], info['d']
core = L.core()
rnd = random.Random(31)
C = [rnd.randrange(1, p) for _ in range(5)]
VARS = L.X + ('t',) + tuple('w%d' % k for k in range(5))
# coefficient polynomials in t: h = P0[0] + t D[0], etc.
from flint import nmod_poly
lin = [nmod_poly([P0[i], D[i]], p) for i in range(3)]
pw = {}


def lp(i, k):
    if (i, k) not in pw:
        pw[(i, k)] = lin[i] ** k
    return pw[(i, k)]


def on_line(q):
    """{e5: {a3: c}} -> {e5: nmod_poly in t}"""
    out = {}
    for e, cp in q.items():
        f = nmod_poly([0], p)
        for a, c in cp.items():
            f += lp(0, a[0]) * lp(1, a[1]) * lp(2, a[2]) * (c % p)
        if not f.is_zero():
            out[e] = f
    return out


def to_dict(qt, wk=None):
    """{e5: poly(t)} -> {exponent over VARS: c}, times w_k if given"""
    out = {}
    for e, f in qt.items():
        for k, c in enumerate(f.coeffs()):
            c = int(c)
            if c:
                ex = list(e) + [k] + [0] * 5
                if wk is not None:
                    ex[6 + wk] = 1
                out[tuple(ex)] = (out.get(tuple(ex), 0) + c) % p
    return out


rows = [on_line(core[j]) for j in range(5)]
polys = [to_dict(r) for r in rows]
for j in range(5):
    acc = {}
    for k in range(5):
        dq = {}
        for e, f in rows[j].items():
            if e[k]:
                ee = list(e)
                ee[k] -= 1
                dq[tuple(ee)] = dq.get(tuple(ee), nmod_poly([0], p)) + f * e[k]
        for ex, c in to_dict(dq, k).items():
            acc[ex] = (acc.get(ex, 0) + c) % p
    polys.append({ex: c for ex, c in acc.items() if c})
norm = {tuple([0] * 6 + [1 if i == k else 0 for i in range(5)]): C[k] for k in range(5)}
norm[tuple([0] * 11)] = p - 1
polys.append(norm)
f = os.path.join(W, 'branch_line.ms')
wi = write_input(f, polys, p, VARS)
print('input: %d polynomials, %d terms, %d bytes, sha256 %s' % (len(polys), sum(len(q) for q in polys), wi.nbytes, wi.sha256[:16]), flush=True)
t0 = time.time()
r = run_msolve(f, mode='g1', timeout=TO, threads=4)
print('msolve -g 1, 4 threads: %.0f s; answer ok %s, status %s' % (time.time() - t0, r.answer.ok,
      r.answer.status if r.answer.ok else r.answer.reason))
if r.answer.ok and r.answer.status != UNIT:
    print('vdim (ramification points over the line, with multiplicity): %s' % r.answer.vdim())
