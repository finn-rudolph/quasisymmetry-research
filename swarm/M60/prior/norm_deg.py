"""Prior-art check M60, lead 2: degree in t of the norm of one stage-10 function over the stage-9 cover on a line
= vdim of (stage-9 core + core[k], guard h0 g0 s0) with t a variable (CORE10, mod p).
usage: norm_deg.py k "h0expr" "g0expr" "s0expr" p timeout threads [stage9only]"""
import sys, os, time
sys.path.insert(0, 'swarm/M46')
import m46lib, sympy
from flint import nmod_mpoly_ctx
from qslib import msolve

k = int(sys.argv[1]); ex = sys.argv[2:5]; p = int(sys.argv[5]); tmo = float(sys.argv[6]); thr = int(sys.argv[7])
s9 = int(sys.argv[8]) if len(sys.argv) > 8 else 0
OUT = os.environ['OUT']
t0 = time.time()
core = m46lib.load_core('stage10')
X, PARS = m46lib.X, m46lib.PARS
outn = X + ['t']
CO = nmod_mpoly_ctx.get(outn, p, 'degrevlex')
go = dict(zip(outn, CO.gens()))
T = sympy.Symbol('t')


def lin(e):
    P = sympy.Poly(sympy.sympify(e), T)
    acc = CO.from_dict({})
    for (m,), c in P.terms():
        c = sympy.Rational(c)
        acc += CO.constant(int(c.p) * pow(int(c.q), -1, p) % p) * go['t'] ** m
    return acc


pv = [lin(e) for e in ex]
pw = {}


def ppow(i, e):
    if (i, e) not in pw:
        pw[(i, e)] = pv[i] ** e
    return pw[(i, e)]


def sub(f):
    acc = CO.from_dict({})
    for e5, v in f.items():
        mon = CO.constant(1)
        for n, ee in zip(X, e5):
            if ee:
                mon *= go[n] ** ee
        par = CO.from_dict({})
        for a3, c in v.items():
            term = CO.constant(c % p)
            for i in range(3):
                if a3[i]:
                    term *= ppow(i, a3[i])
            par += term
        acc += mon * par
    return acc


idx = [0, 1, 2, 3, 4] + ([] if s9 else [k])
G = [sub(core[i]) for i in idx]
G = [g for g in G if not g.is_zero()]
gd = pv[0] * pv[1] * pv[2]
print('built %d polys, tdeg %s, terms %s (%.1fs)' % (len(G), [g.total_degree() for g in G], [len(g) for g in G],
                                                      time.time() - t0), flush=True)
tag = 'norm_k%d_%s_%d%s' % (k, '_'.join(e.replace('*', '').replace('+', 'p').replace('-', 'm') for e in ex), p,
                            '_s9' if s9 else '')
path = os.path.join(OUT, tag + '.ms')
msolve.write_input(path, G, p, outn, guards=[gd])
r = msolve.run_msolve(path, timeout=tmo, mode='g2', threads=thr, linalg=44, max_pairs=300, verbose=2, log_path=path + '.log')
ans = r.answer
print('RESULT', tag, 'status=%s' % ans.status, 'reason=%s' % ans.reason[:200], 'secs=%.1f' % r.seconds,
      'maxrss_kb=%s' % (r.max_rss_kb,), 'timed_out=%s' % r.timed_out, flush=True)
if ans.ok and ans.status != 'UNIT':
    lms = [msolve._leading_monomial(b) for b in ans.basis]
    print('vdim', msolve.vdim(lms, list(ans.variables)), flush=True)
print('tail', r.stderr_tail[-500:])
