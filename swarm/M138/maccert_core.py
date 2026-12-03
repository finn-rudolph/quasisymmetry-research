"""M138: M120's certificate pipeline (swarm/M120/lane/maccert.py: pivot columns, Dixon lifting, exact check on all
columns, certificate file) applied to an EXACT core pickle (swarm/M138/core60q.py: integer polynomials in the
unknowns and the parameters t, u), kappa-homogenised with the given weights as in probe.py.  Only the generator
builder is replaced (maccert.line_generators); everything else is maccert's own code.  The certificate file records
the pickle's name and sha256 in the fields "raw" and "raw29_sha256".  The z-parity of maccert is the kappa-parity.
Note: M120's certcheck.py rebuilds the generators from a raw JSON and cannot read this certificate; an independent
check needs its own rebuild of the homogenised core (not written yet).
usage: maccert_core.py CORE_EXACT.pkl D TARGET OUT [--w name=w,..] [maccert options: --solver abcd --threads N
       --cols FILE | --lm FILE ...]   (TARGET in the variables t, u, k, e.g. "t^3*u^5*k^16")
"""
import sys, pickle
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'M120' / 'lane'))
import maccert  # noqa: E402

core, D, target, out = sys.argv[1:5]
rest = sys.argv[5:]
wspec = 's1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1,v=1'
if '--w' in rest:
    i = rest.index('--w'); wspec = rest[i + 1]; del rest[i:i + 2]
C = pickle.load(open(core, 'rb'))
assert C.get('meta', {}).get('exact'), 'not an exact core (core60q.py)'
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in wspec.split(','))
names = list(C['names']) + ['k']
w = [W[x] for x in C['names']] + [1]
gens = []
for poly in C['polys']:
    ds = {e: sum(x * y for x, y in zip(e, w)) for e in poly}
    top = max(ds.values())
    gens.append({tuple(e) + (top - ds[e],): int(c) for e, c in poly.items() if c})
odd = [0] * (len(names) - 1) + [1]
assert all(len({sum(a * b for a, b in zip(odd, m)) % 2 for m in g}) == 1 for g in gens), 'no kappa-parity'
maccert.BITS = 7
maccert.RAW = Path(core)
maccert.line_generators = lambda which, zero=(), extra=(), newvars=(): (names, w, odd, gens)
sys.argv = ['maccert.py', 'core', D, target, out] + rest
maccert.main()
