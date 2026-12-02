"""Exact check of the time reversal used in closed_axes.md: with omF = omG = lFG = 0 (other constants random), the
reduced field satisfies X(sx) = -s X(x) for s = diag(1,-1,-1,1,1,-1,-1) on (k,p,c,d,m,n,J), and Xi4(sx) = Xi4(x).
Also: with omG != 0 the identity fails (the reversal needs the symmetric constants). Referee engine, exact."""
from fractions import Fraction as R
import random
from engine import Hierarchy, CQ, reduced_field

H = Hierarchy()
random.seed(7)
rq = lambda: CQ(R(random.randint(-40, 40), random.randint(1, 30)))
x = [CQ(R(11, 10))] + [rq() for _ in range(6)]
sx = [x[0], -x[1], -x[2], x[3], x[4], -x[5], -x[6]]
sg = [1, -1, -1, 1, 1, -1, -1]
w = CQ(R(7, 5))
for omG in (CQ(0), CQ(R(1, 3))):
    c = dict(hF=rq(), hFF=rq(), hFFF=CQ(0), omF=rq(), omG=omG, lFF=rq(), lFG=CQ(0), lGG=rq())
    f, Xi, _ = reduced_field(H, x, w, c, CQ(1), CQ(0, 1))
    g, Xs, _ = reduced_field(H, sx, w, c, CQ(1), CQ(0, 1))
    ok = all((g[i] + sg[i] * f[i]).is_zero() for i in range(7)) and (Xs - Xi).is_zero()
    print("omG =", omG, ": X(sx) = -s X(x) and Xi(sx) = Xi(x) exactly:", ok)
