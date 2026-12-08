"""M166 brief writer: the six generators of Z(kappa) = V(R0,R1,R2,R3,DR1,DR2) on the chart U = {tcd != 0}, at numeric
constants, as python-flint polynomials (numerators; the denominators are monomials in t,c,d, units on U).
R0 has eta^2-coefficient -16 c d t^2 (a unit on U); pair.py reduces the others modulo R0 in eta (mode red).

Uses M163's exact toolkit (swarm/M163/lane/work/fl.py), copied here as fl.py reading the tracked rows
swarm/M146/attach/rows/.

    from gens import six, eta_coeffs
    S, R = six({"dl": 1})       # R: name -> (numerator fmpq_mpoly in t,c,d,a,u,v,e ; shift (i,j,k): R = num/(t^i c^j d^k))
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fl  # noqa: E402

NAMES = ("R0", "R1", "R2", "R3", "DR1", "DR2")


def consts_of(spec):
    """spec: dict of nonzero constants (others 0), or 'rand:SEED'."""
    if isinstance(spec, str) and spec.startswith("rand:"):
        return fl.random_consts(int(spec[5:]))
    c = {k: Fraction(0) for k in fl.CONST}
    for k, v in spec.items():
        c[k] = Fraction(v)
    assert c["dl"] != 0
    return c


def six(spec):
    S = fl.Sys(consts_of(spec))
    R = {"R0": S.rows["R0_Xi"], "R1": S.rows["R1_W12"], "R2": S.rows["R2_W21"], "R3": S.rows["R3_H04"]}
    R["DR1"] = S.D(R["R1"])
    R["DR2"] = S.D(R["R2"])
    return S, R


def eta_coeffs(S, f):
    """list of coefficients of f in eta (index = power), as polynomials in the other chart variables."""
    ie = S.names.index("e")
    out = {}
    for ex, co in zip(f.monoms(), f.coeffs()):
        k = ex[ie]
        e2 = list(ex); e2[ie] = 0
        out.setdefault(k, {})[tuple(e2)] = co
    deg = max(out) if out else -1
    return [S.ctx.from_dict(out.get(k, {})) for k in range(deg + 1)]


if __name__ == "__main__":
    import time
    spec = {"dl": 1}
    if len(sys.argv) > 1:
        spec = sys.argv[1] if sys.argv[1].startswith("rand:") else {kv.split("=")[0]: kv.split("=")[1] for kv in sys.argv[1].split(",")}
    t0 = time.time()
    S, R = six(spec)
    for k in NAMES:
        num, sh = R[k]
        cs = eta_coeffs(S, num)
        print("%-4s terms %5d  deg %2d  shift %s  eta-degree %d  leading eta coeff: %s" % (
            k, len(num), num.total_degree(), sh, len(cs) - 1,
            str(cs[-1])[:80] if len(cs[-1]) <= 6 else "%d terms" % len(cs[-1])))
    print("time %.1f s" % (time.time() - t0))
