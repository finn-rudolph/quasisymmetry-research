"""M297 referee. Check of chart_s oscillators: D co + m n si = 0 and D si - m n co = 0 through relative order N."""
import sys
sys.path.insert(0, "swarm/M297/review/code")
from chart_s import Chart, PROF, sqrtm1, PAIRS
from flint import nmod_mpoly_ctx
P = 65537; N = 5; J = sqrtm1(P)
vs = PROF + [f"{s}{i}" for i in range(1, N + 1) for s in "xpv"] + [f"{g}{i}" for g in "GO" for i in range(1, 5)]
R = nmod_mpoly_ctx.get(vs, modulus=P); G = dict(zip(vs, R.gens()))
for nval in (1, 3):
    ch = Chart(R, G, N, J, nval, 2 * pow(7, -1, P), pairs=True, P=P)
    for co, si, m, gn, on in PAIRS:
        a, b = ch.osc[co], ch.osc[si]
        Da, Db = ch.D(a), ch.D(b)
        r1 = [x + (m * nval) * y for x, y in zip(Da.c, b.c)]
        r2 = [x - (m * nval) * y for x, y in zip(Db.c, a.c)]
        print(nval, co, si, "valuations", a.v, b.v, Da.v, "residuals zero:", all(c == 0 for c in r1), all(c == 0 for c in r2))
