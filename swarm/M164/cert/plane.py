"""M164 Part 1 exploration: eliminate z by H30 (leading z-coefficient -16/3 (r^2-1)^2, a unit over Q(r)).
Each row P_i reduces to A_i z + B_i (A_i, B_i in Q[r][u,v]); print degrees and factorizations of A_i, B_i and of the
plane polynomials N_i = a B_i^2 - b A_i B_i + c A_i^2 (H30 = a z^2 + b z + c)."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT + "/swarm/M164/cert")
from polyparse import parse, CTX
import flint
u, v, z, r = CTX.gens()
L = [l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines()]
P = {k: parse(s) for k, s in L}

def zcoeffs(p):
    d = {}
    for e, c in p.terms():
        d.setdefault(e[2], {})[(e[0], e[1], 0, e[3])] = c
    return {k: CTX.from_dict(t) for k, t in d.items()}

H = zcoeffs(P["H30"]); a, b, c = H[2], H.get(1, CTX.from_dict({})), H.get(0, CTX.from_dict({}))
print("H30: a =", a.factor())
# reduce mod H30 in z: work with polynomials over Q[r,u,v], multiplying by a (a is in Q[r]); track the power of a
def reduce_z(p):
    co = zcoeffs(p); deg = max(co)
    # p = sum co[k] z^k ; replace z^2 = -(b z + c)/a repeatedly: keep numerator and power of a
    coeffs = [co.get(k, CTX.from_dict({})) for k in range(deg + 1)]
    apow = 0
    while len(coeffs) > 2:
        top = coeffs.pop()          # coefficient of z^m, m = len(coeffs)
        m = len(coeffs)
        # top z^m = top z^(m-2) z^2 = top z^(m-2) * (-(b z + c)/a)
        coeffs = [x * a for x in coeffs]; apow += 1
        coeffs[m - 1] = coeffs[m - 1] - top * b
        coeffs[m - 2] = coeffs[m - 2] - top * c
    return coeffs[1], coeffs[0], apow
out = {}
for k in ["W30", "W31", "H40", "H41", "H42", "H43", "H44"]:
    A, B, ap = reduce_z(P[k])
    gA = A.gcd(B)
    out[k] = (A, B)
    print(k, "a-power", ap, "A deg", A.total_degree(), "terms", len(A), "B deg", B.total_degree(), "terms", len(B),
          "gcd(A,B)", gA.factor(), flush=True)
    fa = A.factor(); print("   A factors:", [(f.total_degree(), m, str(f) if len(f) < 8 else len(f)) for f, m in fa[1]], flush=True)
