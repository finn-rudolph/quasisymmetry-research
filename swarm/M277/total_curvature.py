"""M277. Total curvature of the certified closed members (closed_certified.json and the member of
forcefree_certify.txt).  By the Fary-Milnor theorem a closed curve with total curvature <= 4 pi is unknotted.

Run: swarm/sw run M277 swarm/M277/total_curvature.py > swarm/M277/total_curvature.txt
On a conic k^2 = A + e cos(2 om l), e = sqrt(A^2 - 1), and the axis closes after q cells of length pi/om, so
   total curvature = (q / om) * int_0^pi sqrt(A + e cos 2u) du = (2 q / om) sqrt(A + e) E(m),  m = 2e/(A + e)
(E the complete elliptic integral of the second kind, parameter m).  Evaluated in Arb ball arithmetic on the certified
boxes by Gauss-Legendre quadrature of the analytic integrand is avoided: the closed form is checked against direct
quadrature in mpmath (30 digits).  Evidence level: interval arithmetic for the closed form on the boxes (acb.elliptic_e),
internally checked.
"""
import json
import re

import mpmath as mp
from flint import acb, arb, ctx

ctx.dps = 50
mp.mp.dps = 30
import sys

if len(sys.argv) > 1:  # other certificate files: ... total_curvature.py FILE.json ... > total_curvature2.txt
    recs = [r for fn in sys.argv[1:] for r in json.load(open(fn)) if r.get("certified_closed")]
else:
    recs = json.load(open("swarm/M277/closed_certified.json"))
    recs.insert(0, dict(kind="ff", p=1, q=3, A="[2.0598933352217466145 +/- 8.60e-20]", om="[0.9179841047460399478 +/- 4.90e-20]"))


def ball(s):
    m = re.match(r"\[(-?[0-9.]+) \+/- ([0-9.e-]+)\]", s)
    return arb(m.group(1), m.group(2))


four_pi = 4 * arb.pi()
for r in recs:
    A, om, q = ball(r["A"]), ball(r["om"]), r["q"]
    e = (A * A - 1).sqrt()
    m = 2 * e / (A + e)
    assert m < 1
    tc = 2 * q / om * (A + e).sqrt() * acb(m).elliptic_e().real
    Af, of = mp.mpf(A.mid().str(30, radius=False)), mp.mpf(om.mid().str(30, radius=False))
    direct = q / of * mp.quad(lambda u: mp.sqrt(Af + mp.sqrt(Af * Af - 1) * mp.cos(2 * u)), [0, mp.pi / 2, mp.pi])
    agree = abs(mp.mpf(tc.mid().str(30, radius=False)) - direct) < mp.mpf("1e-15")
    verdict = "UNKNOTTED (total curvature < 4 pi)" if tc < four_pi else ("total curvature > 4 pi: knot type not decided" if tc > four_pi else "undecided")
    print(f"{r['kind']} p/q = {r['p']}/{r['q']}: total curvature = {tc.str(18)} = {(tc / arb.pi()).str(12)} pi; "
          f"direct quadrature agrees: {agree}; {verdict}")
