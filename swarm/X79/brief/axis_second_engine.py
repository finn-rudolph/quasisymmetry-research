"""X79 brief writer: the axis ranks again with X25's independent cleared assembler (independent_assembly.MHS),
for a generic member and two circular members (one is Solov'ev c = 4), L = 9, two primes."""
import json, random, sys
import numpy as np
from flint import nmod_mat
sys.path.insert(0, 'swarm/X79/brief'); sys.path.insert(0, 'swarm/X25')
from axis_seed import axis_seed            # noqa: E402
from axis_strata import generic            # noqa: E402
from independent_assembly import MHS       # noqa: E402
rng = random.Random(5)
cases = [('generic', generic(rng)[0]), ('circular', generic(rng, circular=True)[0]),
         ('solovev c=4', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -16])),
         ('solovev c=2', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -12]))]
for name, data in cases:
    for p in (40009, 40031):
        S, X, _ = axis_seed(9, p, **data)
        new = MHS(9, p); xx = new.pack_seed(S, X); res, J = new.evaluate(xx)
        assert not np.any(np.asarray(res) % p)
        r = nmod_mat((np.asarray(J) % p).tolist(), p).rank()
        print(json.dumps(dict(case=name, prime=p, rank=r, nullity=new.n - r)), flush=True)
