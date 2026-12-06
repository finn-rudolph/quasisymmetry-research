"""Referee control: the six level<=5 real-part equations of the nonzero-slope system (C43_h4, Q4_h4, C42_h5, C43_h5,
Q3_h5, Q4_h5) with guard N are NOT inconsistent (M23's real class passes level 5 there); the contradiction needs the
level-6 rows C53_h5, C54_h5, Q5_h5 (and (1), itself a level-6 consequence).  msolve at 65521."""
import sys
sys.path.insert(0, "/tmp/x87s3/swarm/X87")
from qslib import msolve
from real_pole_system import make
ps, _ = make("nonzero", 5)
ctx = next(iter(ps.values())).context()
N = ctx.gens()[list(ctx.names()).index("N")]
for tag, keys in (("lower6", [k for k in ps if not k.startswith(("C5", "Q5"))]),
                  ("lower6+C53", [k for k in ps if not k.startswith(("C54", "Q5"))]),
                  ("lower6+C54", [k for k in ps if not k.startswith(("C53", "Q5"))]),
                  ("lower6+Q5", [k for k in ps if not k.startswith(("C53", "C54"))])):
    info = msolve.write_input("/tmp/x87s3/ref_%s.ms" % tag, [ps[k] for k in keys], 65521, guards=[N], guard_weight=1)
    run = msolve.run_msolve(info.path, timeout=600, mode="g2", threads=4)
    a = run.answer
    print(tag, keys, "->", ("NO ANSWER " + a.reason) if not a.ok else ("[1]" if a.is_unit else
          "not unit: %d elements, leading %s, vdim %s" % (len(a.basis), a.leading_monomials()[:6], a.vdim())), flush=True)
