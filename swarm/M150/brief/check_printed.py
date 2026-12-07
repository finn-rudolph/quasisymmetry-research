"""Check the printed sextupole relation and C3 = Y + Ybar + Z of statements/N_proof_nodes.md (L2) against the
source files (transcribed by hand below, term by term as printed).
Run: swarm/sw run M150 swarm/M150/brief/check_printed.py"""
import sys
from pathlib import Path
import sympy as sp
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "X64" / "attach" / "polys"))
import ring  # noqa: E402
P = ring.load()
V = ring.V
K, Kb, g, gb = V["K0"], V["Kb0"], V["g0"], V["gb0"]
Q, Q1, Q2, Qb, Qb1, Qb2 = V["Q0"], V["Q1"], V["Q2"], V["Qb0"], V["Qb1"], V["Qb2"]
hF, hFF, oF, oG = V["hF"], V["hFF"], V["omF"], V["omG"]
R = sp.Rational
sext = (-R(1, 6) * K**3 * Qb + (R(17, 24) - oF / 6) * K**2 * gb + R(1, 3) * K * Kb**2 * Q
        + (oF / 6 - R(3, 4)) * K * Kb * g - oG / 6 * K * g * gb + R(4, 3) * K * (Q * Qb1 + Q1 * Qb)
        + oG / 6 * Kb * g**2 - R(8, 3) * Kb * Q**2 * Qb - R(1, 3) * Kb * Q2 - R(2, 3) * Q * Qb * g + R(1, 3) * Q1 * gb)
Y = (-2 * K**4 * Qb**2 - K**3 * Kb * Qb1 + (R(17, 2) - 2 * oF) * K**3 * Qb * gb + (2 * oF - R(23, 2)) * K**2 * Kb * Qb * g
     - oG * hF * K**2 * Kb * gb - 2 * oG * K**2 * Qb * g * gb
     + 16 * K**2 * Q * Qb * Qb1 + 16 * K**2 * Q1 * Qb**2 + 2 * oG * K * Kb * Qb * g**2 - 8 * K * Q * Qb**2 * g
     + 4 * K * Q1 * Qb * gb)
Z = ((5 * hF - hFF) * K**2 * Kb**2 + 4 * K**2 * Kb**2 * Q * Qb - 4 * hF * K * Kb * Q * Qb + (4 - oF) * K * Kb * g * gb
     + 8 * K * Kb * (Q * Qb2 + Q2 * Qb) + 16 * K * Kb * Q1 * Qb1)
ok1 = sp.expand(sext - P["c"]) == 0
ok2 = sp.expand(Y + ring.cj(Y) + Z - P["C3"]) == 0
print("sextupole relation as printed equals c.txt:", ok1)
print("C3 = Y + Ybar + Z as printed equals C3.txt:", ok2)
sys.exit(0 if ok1 and ok2 else 3)
