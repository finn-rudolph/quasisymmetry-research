"""Referee: the lane's final real-profile forms (real_pole_system.make('nonzero',5), in A,d,p,i,N) against its raw
remaining equations (symnonzero_5.json, validated by m23_chain.py): at points with the same (nu, X1) and different
(I2, d, P1), the ratio remaining/form must be one and the same nonzero number (a unit monomial in nu, X1).
Run with X87_POLE_SCRATCH=/tmp/x87s3/swarm/X87/scratch and the copy's modules on sys.path."""
import json, os, random, sys
sys.path.insert(0, "/tmp/x87s3/swarm/X87")
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, Ordering
from real_pole_system import make
from pathlib import Path
S = Path(os.environ["X87_POLE_SCRATCH"])
lane = json.loads((S / "symnonzero_5.json").read_text())
lctx = fmpq_mpoly_ctx.get(lane["names"], Ordering.lex)
ps, _ = make("nonzero", 5)
fctx = next(iter(ps.values())).context()
rnd = random.Random(7)
rat = lambda: fmpq(rnd.choice([-1, 1]) * rnd.randint(1, 30), rnd.randint(1, 9))
ok = True
for trial in range(3):
    nu, X1 = rat(), rat()
    ratios = {}
    for k in range(3):
        I2, d, P1 = rat(), rat(), rat()
        env = {s: fmpq(0) for s in lane["names"]}
        env.update(nu=nu, ni=1 / nu, I2=I2, d=d, X1=X1, P1=P1, ix=1 / X1)
        pp = nu ** 2 * (P1 + d * X1 - I2 ** 2) + 2 * nu * I2
        fenv = {"A": X1 ** 2, "d": d, "p": pp, "i": nu * I2, "N": nu ** 2 * X1, "b": fmpq(0), "c": fmpq(0)}
        for lab, expr in lane["remaining"].items():
            q = fmpq_mpoly(expr, lctx).compose(*[lctx.constant(env[s]) for s in lane["names"]])
            f = ps[lab].compose(*[fctx.constant(fenv[s]) for s in fctx.names()])
            qv = q.to_dict()[next(iter(q.to_dict()))] if not q.is_zero() else fmpq(0)
            fv = f.to_dict()[next(iter(f.to_dict()))] if not f.is_zero() else fmpq(0)
            assert fv != 0 and qv != 0
            ratios.setdefault(lab, set()).add(qv / fv)
    same = all(len(v) == 1 for v in ratios.values())
    ok &= same
    print("nu=%s X1=%s: ratio independent of (I2, d, P1) for all %d forms: %s" % (nu, X1, len(ratios), same))
print("NORMALIZATION_RATIO_OK" if ok else "NORMALIZATION_RATIO_FAIL")
