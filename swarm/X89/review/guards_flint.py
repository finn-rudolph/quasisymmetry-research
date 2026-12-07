"""X89 referee: recompute the univariate guards of proof.md section 5 with python-flint (not sympy).

Input: the coefficient lists printed in swarm/X89/verify.txt (P quartic in Y=H^2, Q cubic, k=0 face; and the
k!=0 quadratic/linear pair). Checks: P(root Q)/P(0) for k!=0; P(0,g), Res_Y(P,Q) at both directions, the gcd of
E = P(0,g) Res; nonvanishing at g=0 at (1,3,5) and Q(0,0).
"""
from flint import fmpq, fmpz_mpoly_ctx, fmpq_poly, fmpz_poly

ctx = fmpz_mpoly_ctx.get(("Y", "g"))
Y, g = ctx.gens()

# k != 0 at (1,3,5): F/k^2 and D12/(H^3 k) as polynomials in Y = H^4/k
P1 = fmpq_poly([fmpq(81, 16), fmpq(1058599010304, 245), fmpq(42245543994977157120, 49)])
Q1 = fmpq_poly([fmpq(-14487026688, 35), fmpq(-533313500219965440, 7)])
root = -Q1[0] / Q1[1]
print("k!=0: P(root Q)/P(0) =", P1(root) / P1[0], "; P(0) != 0:", P1[0] != 0, "; P leading", P1[2])

faces = {
    (3, 5): (["99029*g^4 + 84084*g^3 - 12348*g^2",
              "80945424000*g^3 - 17472672000*g^2 + 17556134400*g - 2656281600",
              "5543607361536000*g^2 + 4108229458329600*g - 294320082124800",
              "413166673754062848000*g + 34797869427326976000",
              "5069465279397258854400000"],
             ["41636*g^3 - 86184*g^2 + 39753*g - 5670",
              "-2815856280*g^2 - 1375516080*g + 476357760",
              "62755654348800 - 202892389401600*g",
              "-28638333665280000"]),
    (2, 3): (["176792*g^4 + 104370*g^3 - 11025*g^2",
              "17566956288*g^3 - 1215448416*g^2 + 2879634240*g - 419126400",
              "238690414559232*g^2 + 132720701313024*g - 4700390446080",
              "2413133950759206912*g + 284467571074400256",
              "5253456367599665283072"],
             ["1053248*g^3 - 2162160*g^2 + 993825*g - 141750",
              "-11397814272*g^2 - 5226004224*g + 1855846080",
              "37796780556288 - 125137339416576*g",
              "-14778540453003264"]),
}


def parse(s):
    return ctx.from_dict({}) + eval(s.replace("^", "**"), {"g": g})


def univariate(p):
    """element of Z[g] (no Y) -> fmpz_poly"""
    d = {}
    for (ey, eg), c in zip(p.monoms(), p.coeffs()):
        assert ey == 0
        d[int(eg)] = int(c)
    n = max(d) + 1 if d else 0
    return fmpz_poly([d.get(i, 0) for i in range(n)])


E = {}
for pos, (pc, qc) in faces.items():
    P = sum((parse(c) * Y ** j for j, c in enumerate(pc)), ctx.from_dict({}))
    Q = sum((parse(c) * Y ** j for j, c in enumerate(qc)), ctx.from_dict({}))
    res = univariate(P.resultant(Q, "Y"))
    p0 = univariate(parse(pc[0]))
    E[pos] = p0 * res
    print(pos, "P(0,g) factors:", p0.factor(), "; deg Res =", res.degree(),
          "; Res(0) != 0:", res(0) != 0, "; Q(0,0) =", parse(qc[0]).coeffs()[-1] if pos == (3, 5) else "")
    print("   Res factors:", [(str(f), e) for f, e in res.factor()[1]])
G = E[(3, 5)].gcd(E[(2, 3)])
print("gcd(E_35, E_23) =", G, "(monic up to sign)")
