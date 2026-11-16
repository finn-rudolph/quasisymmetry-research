"""Orchestrator: real roots of the denominator factors of X34's Q(k3v0) parameter certificate for M22's B(9)
(swarm/X34/cluster/m22_README.md). The certificate proves sum_i h_i f_i = D(k3v0) with D = c * F(k3v0) * (4 k3v0 - 13)^4;
B(9) at the slice (1,1,1,1,-1) then holds for every REAL k3v0 that is not a real root of F (H = 0 is X34's exact
exclusion). This script prints the degree of each factor, Descartes' sign-variation bounds, and writes each factor as a
univariate msolve input (characteristic 0) so that msolve isolates its real roots.
Usage (repo root, conda env qs):  python swarm/ORCH/cluster/x34_denominator_roots.py <certificate.json> <outdir>
"""
import json
import math
import sys
from pathlib import Path

from flint import fmpq_mpoly, fmpq_mpoly_ctx

cert = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
par = cert["parameter"]
ctx = fmpq_mpoly_ctx.get([par], ordering="lex")
for n, (fs, mult) in enumerate(cert["denominator_factors"]):
    f = fmpq_mpoly(fs, ctx)
    deg = f.degrees()[0]
    # coefficient list by exponent (dense); clear denominators
    coeffs = {}
    for mon, c in zip(f.monoms(), f.coeffs()):
        coeffs[mon[0]] = c
    signs_pos = [1 if coeffs[e] > 0 else -1 for e in sorted(coeffs)]
    signs_neg = [s * (-1) ** e for s, e in zip(signs_pos, sorted(coeffs))]
    var = lambda s: sum(1 for a, b in zip(s, s[1:]) if a != b)
    print(f"factor {n}: degree {deg}, multiplicity {mult}, terms {len(coeffs)}, "
          f"Descartes bound positive roots {var(signs_pos)}, negative roots {var(signs_neg)}", flush=True)
    if deg >= 1:
        # msolve: variables line, characteristic line, polynomial (expanded, no parentheses)
        den = 1  # clear denominators: msolve needs integer coefficients
        for c in f.coeffs():
            d = int(c.denom())
            den = den * d // math.gcd(den, d)
        g = f * den
        s = str(g).replace(" ", "")
        (out / f"factor{n}.ms").write_text(f"{par}\n0\n{s}\n")
        print(f"EXPORTED {out / f'factor{n}.ms'}", flush=True)
