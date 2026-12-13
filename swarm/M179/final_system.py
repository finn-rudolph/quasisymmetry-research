"""The fast-pole system through normalized order 7, reduced (exact over Q, on X87's table fast_7_4.json, which M179
reproduced independently: exactly for Q2, C32, C32r, C32i; mod three primes at random profile constants for Q3, C42,
C43, Q4).  Writes swarm/M179/system.json.

Coordinates: K = b02 - 2 b20 - pp/2, w = c21 - c03.  Off the guard X0^2 != -1 (excluded separately, reduce7.py):
  E1  Q2_2    : b20 = B20(K, X0, L1, b11, pp)                        (pivot -2 nu^2)
  E2  realC_2 : c30 = C30(...)                                        (pivot -3J/(16 nu^2))
  E3  C43[6]  : L1 = 0                                                (C43[6] == (nu/2) L1 mod E1, E2)
  E4  realC_3 : w = W(...)                                            (pivot (3/8)(X0^2+1)/nu)
  E5  C42[7]  : Omega7 = 0   (Q3[7], Q4[7] proportional: -20 nu/3, -4 J X0)
  E6  C43[7]  : 1 + 2 X0^2 = 0   (C43[7] - (8/9) J nu C42[7] == -(1/5) J nu^2 (1+2X0^2) mod E1-E4, after aw)
Run: swarm/M179/run.sh swarm/M179/final_system.py
"""
import json
import sys

sys.argv = sys.argv[:1]
import reduce7 as R  # noqa: E402  (runs the reduction and prints its transcript)

ch, g, sub = R.ch, R.g, R.sub
X0, nu, J = g["X0"], g["nu"], g["J"]
B20 = sub(R.b20v, "L1", ch.zero)
C30 = sub(R.c30v, "L1", ch.zero)
aw, bw = R.aw, R.bw
Om = R.Om


def modX(p):
    """reduce modulo 2 X0^2 + 1 (X0^2 -> -1/2)."""
    i = ch.idx["X0"]
    out = ch.zero
    for e in range(max(p.degrees()[i], 0) + 1):
        c = ch.red(p.coefficient_of(i, e))
        if c:
            out = out + c * X0 ** (e % 2) * ch.ctx.constant(-1) ** (e // 2) / 2 ** (e // 2)
    return ch.red(out)


Om_h = modX(Om)
aw_h, bw_h = modX(aw), modX(bw)
print("\nAt X0^2 = -1/2 (E6):")
print("  w pivot aw =", aw_h, "; E4 rest:", bw_h)
print("  Omega7 =", Om_h)
iZ = ch.idx["Z0"]
cz = ch.red(Om_h.coefficient_of(iZ, 1)) if Om_h.degrees()[iZ] > 0 else ch.zero
print("  Omega7 is of degree", Om_h.degrees()[iZ], "in Z0; Z0 coefficient:", cz)
print("  B20 at X0^2=-1/2:", modX(B20))
names = [R.WNAME.get(n, n) for n in ch.names]


def S(p):
    s = str(p)
    return s.replace("dX", "w")


system = {
    "coordinates": {"K": "b02 - 2*b20 - pp/2", "w": "c21 - c03", "J": "J^2 = -1 (speed residue L(0) = J/(2 nu))",
                    "X0": "x(0) = -sigma(0)", "L1": "[t]L", "Z0": "z(0) = (tau(0)-I2)/nu"},
    "normalization": "entries are [t^j](t^w R), w = Q2 4, C32 8, Q3 9, C42 13, C43 12, Q4 14, C32r 7, C32i 8",
    "free_resonant_jets": ["X0", "L1", "L2", "Z0", "Z2", "Z3"],
    "absent_through_order_7_after_reduction": ["L2", "Z2", "Z3", "e40", "e31", "e22", "e13", "e04", "I4", "pp2", "j4"],
    "guards": ["nu != 0", "J^2 = -1", "X0^2 + 1 != 0 for the w pivot (the locus X0^2 = -1 is excluded at order 7)"],
    "E1_b20": S(R.b20v), "E2_c30": S(R.c30v), "E3": "L1 = 0 (C43[6] == (nu/2) L1 mod E1, E2)",
    "E4_realC3_at_L1_0": {"coefficient_of_w": S(aw), "rest": S(bw)},
    "E5_Omega7_times_aw": S(Om), "E6": "1 + 2*X0^2 = 0",
    "at_X0sq_minus_half": {"E4_coefficient_of_w": S(aw_h), "E4_rest": S(bw_h), "Omega7": S(Om_h),
                           "b20": S(modX(B20))},
    "proportionality_order7": {"Q3": "-20/3*nu*Omega7", "Q4": "-4*J*X0*Omega7",
                               "C43": "8/9*J*nu*Omega7 - (1/5)*J*nu^2*(1+2*X0^2)*aw, aw = 3/8*ni*(X0^2+1)"},
}
open("swarm/M179/system.json", "w").write(json.dumps(system, indent=1, sort_keys=True))
print("wrote swarm/M179/system.json")
