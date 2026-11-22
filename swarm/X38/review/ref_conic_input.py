# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Is the committed conic input (runs/conic11_heavy_P.ms.gz) the stated system?

(1) Regenerate it with the lane's generator functions (conic10.generate via conic_final.read_source, qslib
    write_input) into scratch and compare sha256 with the logged input hash and the committed file.
(2) Independently (own code, flint nmod_poly; no conic10/qslib): substitute h = 3, g = t, s = N(t)/(48 t),
    N = (t - 24)(t + 42), into every row of the hash-pinned stage-11 core, clear t^L with L = max(c - b),
    apply the Kummer weights (4, 2, 6, 4, 10) to (s1v, nr2, nr3, ni2, ni3); parse the committed msolve file
    and compare polynomial by polynomial (up to a nonzero scalar per row), plus the guard zg0 t(t-24)(t+42) - 1.
Usage (repository root): python swarm/X38/review/ref_conic_input.py P SCRATCHDIR
"""
import gzip
import hashlib
import pickle
import sys

from flint import nmod_poly

P, SCR = int(sys.argv[1]), sys.argv[2]
CORE = {2147483647: ('swarm/X38/work/core11.pkl',
                     '4673274155b817d5ffec29101310dcf8d06cf90e58052a3b2002bef3083e62bd',
                     'c6435dd9fb9068dd8643a9b17139f5609a7b541f0b940e3cad5757f1ce313588'),
        2147483629: ('swarm/X38/work/core11_p2.pkl',
                     'da4f8c1ef378c8abe55b3e0eab0711ad8e9f3ae11a97f976850b5aa5a3995059',
                     'bc61dacec18b078ce91bba3f9492faf224f35123ee00cacf99a4f00fbba478f9')}
path, core_sha, logged = CORE[P]
W = (4, 2, 6, 4, 10)
committed = gzip.open('swarm/X38/runs/conic11_heavy_%d.ms.gz' % P).read()
print('committed input sha256', hashlib.sha256(committed).hexdigest(), 'logged', logged,
      'match', hashlib.sha256(committed).hexdigest() == logged, flush=True)
assert hashlib.sha256(committed).hexdigest() == logged

# (1) the lane's generator, rerun
sys.path.insert(0, 'swarm/X38')
import conic_final as cf
from qslib import msolve
core, names, source = cf.read_source(11, P)
cf.previous.WEIGHTS = W
rows, clearing = cf.previous.generate(core, P)
info = msolve.write_input(SCR + '/regen_%d.ms' % P, rows, P, names + ['t'], guards=[cf.guard()])
print('(1) regenerated with the lane generator: sha256', info.sha256, 'equal to committed', info.sha256 == logged,
      flush=True)
del core, rows

# (2) own substitution
assert hashlib.sha256(open(path, 'rb').read()).hexdigest() == core_sha
d = pickle.load(open(path, 'rb'))
assert d['p'] == P and d['params'] == ['t', 'u', 'v'] and d['names'][:5] == ['s1v', 'nr2', 'nr3', 'ni2', 'ni3']
N = nmod_poly([(-1008) % P, 18, 1], P)
inv48 = pow(48, -1, P)
Npow = [nmod_poly([1], P)]
mine = []
for row in d['polys']:
    terms = [(tuple(map(int, e)), int(c) % P) for e, c in row.items()]
    L = max(0, max(e[7] - e[6] for e, c in terms))
    acc = {}
    for e, c in terms:
        a, b, cc = e[5], e[6], e[7]
        while len(Npow) <= cc:
            Npow.append(Npow[-1] * N)
        poly = Npow[cc] * (c * pow(3, a, P) * pow(inv48, cc, P) % P)
        poly = poly.left_shift(L + b - cc)
        key = tuple(x * w for x, w in zip(e[:5], W))
        acc[key] = acc[key] + poly if key in acc else poly
    out = {}
    for key, poly in acc.items():
        for k, x in enumerate(poly.coeffs()):
            if int(x):
                out[key + (k,)] = int(x)
    mine.append(out)
del d

# parse the committed file: first line variables, second the characteristic, then comma-separated polynomials
text = committed.decode().split('\n')
vars_ = text[0].split(',')
assert vars_ == ['zg0', 's1v', 'nr2', 'nr3', 'ni2', 'ni3', 't'] and int(text[1]) == P
body = ''.join(text[2:]).replace('\n', '')
parsed = []
for ptxt in body.split(','):
    poly = {}
    for term in ptxt.replace('-', '+-').split('+'):
        if not term:
            continue
        f = term.split('*')
        c = int(f[0]) % P
        ex = [0] * 7
        for v in f[1:]:
            name, k = v.split('^') if '^' in v else (v, '1')
            ex[vars_.index(name)] += int(k)
        key = tuple(ex)
        assert key not in poly
        poly[key] = c
    parsed.append(poly)
guard = [p for p in parsed if any(k[0] for k in p)]
rest = [p for p in parsed if not any(k[0] for k in p)]
want_guard = {(1, 0, 0, 0, 0, 0, 3): 1, (1, 0, 0, 0, 0, 0, 2): 18, (1, 0, 0, 0, 0, 0, 1): (-1008) % P,
              (0,) * 7: P - 1}
print('(2) guard rows', len(guard), 'equal to zg0 t(t-24)(t+42) - 1:', guard == [want_guard], flush=True)
mine7 = [{(0,) + k: v for k, v in r.items()} for r in mine if r]


def normal(p):
    lead = max(p)
    s = pow(p[lead], -1, P)
    return {k: v * s % P for k, v in p.items()}


A = sorted(sorted(normal(p).items()) for p in mine7)
B = sorted(sorted(normal(p).items()) for p in rest)
print('(2) own substitution: %d rows; committed: %d rows; equal as lists up to row scalars: %s'
      % (len(A), len(B), A == B), flush=True)
assert A == B and guard == [want_guard]
print('PASS P', P)
