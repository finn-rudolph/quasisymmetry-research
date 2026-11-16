"""Independent exact full-row controls for X36's invariant pressure model.

Run only via ``swarm/sw run X36 swarm/X36/validate_controls.py``.
Imports M19's residual implementation read-only, never its executing scripts.
No output files are written; the caller may redirect stdout under X36/runs/.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import sympy as sp

SWARM = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SWARM / "M19"))
from cart import Cart  # noqa: E402
from vj import Ring  # noqa: E402


class ExactRing(Ring):
    """Rational truncated series; no float arithmetic in residual operations."""

    def __init__(self, n):
        super().__init__(n, p=None)

    def zero(self):
        return np.full(self.n, sp.Integer(0), dtype=object)

    def mul(self, a, b):
        out = self.zero()
        ia, ib = np.flatnonzero(a), np.flatnonzero(b)
        for i in ia:
            mi, di = self.mons[i], self.deg[i]
            for j in ib:
                if di + self.deg[j] > self.N:
                    break
                mj = self.mons[j]
                k = self.idx[(mi[0] + mj[0], mi[1] + mj[1], mi[2] + mj[2])]
                out[k] += a[i] * b[j]
        return out

    def inverse(self, a):
        a0 = sp.sympify(a[0])
        if not a0:
            raise ZeroDivisionError("series constant must be a unit")
        out = self.zero()
        out[0] = 1 / a0
        h = -a / a0
        h[0] = sp.Integer(0)
        term = out.copy()
        for _ in range(self.N):
            term = self.mul(term, h)
            if not any(term):
                break
            out += term
        return out


def system(n):
    ring = ExactRing(n)
    s = Cart(n, p=None, ring=ring)
    s.dt = object
    return s


def zero_unknowns(s):
    return np.full(s.nunk, sp.Integer(0), dtype=object)


def diagnostics(s, unknowns, fields):
    r = s.R
    gf = sp.Matrix([r.d(fields["F"], j)[0] for j in range(3)])
    gg = sp.Matrix([r.d(s.adv(fields["B"], fields["F"]), j)[0] for j in range(3)])
    du = sp.Matrix([[r.d(fields["u"][i], j)[0] for j in range(3)] for i in range(3)])
    u0 = sp.Matrix([a[0] for a in fields["u"]])
    gp0 = sp.Matrix([a[0] for a in fields["gp"]])
    kappa = (fields["dC"][0] - fields["D"][0]) / fields["C"][0]
    h = (du + du.T - kappa * (u0 * gp0.T + gp0 * u0.T)) / 2
    return gf, gg, h


def verify(s, unknowns, name, expected_gf, expected_gg, expected_t):
    t0 = time.monotonic()
    fields = s.fields(unknowns)
    values = s.residual(unknowns, fields)
    bad = [(s.rows[i], str(v)) for i, v in enumerate(values) if v != 0]
    assert not bad, (name, bad[:5])
    for i, value in enumerate(unknowns):
        if not value:
            continue
        field, _, component, mi = s.cols[i]
        if field in ("p", "B"):
            monomial = s.R.mons[mi]
            parity = (monomial[1] + monomial[2]) % 2
            expected = int(field == "B" and component == 0)
            assert parity == expected, (name, s.cols[i], value)
    gf, gg, h = diagnostics(s, unknowns, fields)
    assert gf == sp.Matrix(expected_gf), (name, "grad F", gf)
    assert gg == sp.Matrix(expected_gg), (name, "grad G", gg)
    assert gf.cross(gg) != sp.zeros(3, 1), (name, "rank two lost")
    assert h == sp.Matrix([[0, expected_t, 0], [expected_t, 0, 0], [0, 0, 0]]), (name, h)
    print(f"PASS {name}: all {len(values)} original rows through stage {s.L} vanish over Q; "
          f"grad F={list(gf)}, grad G={list(gg)}, Hxy={h[0,1]}; "
          f"{time.monotonic()-t0:.2f}s", flush=True)


def check_saved_beta0():
    path = SWARM / "X27" / "runs" / "pressure_beta0_Z6.json"
    data = json.loads(path.read_text())
    s = system(data["stage"])
    unknowns = zero_unknowns(s)
    columns = {c: i for i, c in enumerate(s.cols)}
    for term in data["terms"]:
        name, monomial = term["name"], term["monomial"]
        mi = s.R.idx[tuple(monomial)] if name in ("p", "B") else monomial
        column = (name, term["level"], term["component"], mi)
        unknowns[columns[column]] = sp.Rational(term["value"])
    verify(s, unknowns, "X27 beta=0, nonzero-strain Z6", [-2, 0, 0], [0, 4, 4], -1)


def pack_polynomial(s, pressure, magnetic, coords):
    unknowns = zero_unknowns(s)
    coefficients = {"p": sp.Poly(pressure, *coords).as_dict()}
    for k in range(3):
        coefficients[f"B{k}"] = sp.Poly(magnetic[k], *coords).as_dict()
    for i, (name, _, component, mi) in enumerate(s.cols):
        if name == "p":
            unknowns[i] = coefficients["p"].get(s.R.mons[mi], sp.Integer(0))
        elif name == "B":
            unknowns[i] = coefficients[f"B{component}"].get(s.R.mons[mi], sp.Integer(0))
        elif name == "c" and mi == 0:
            unknowns[i] = sp.Integer(1)
    return unknowns


def check_polynomial_controls():
    x, y, z = coords = sp.symbols("x y z")
    tau = y + z
    pressure = x + x*x - tau*tau
    magnetic = [2*tau, x, 1+x]
    s = system(12)
    unknowns = pack_polynomial(s, pressure, magnetic, coords)
    verify(s, unknowns, "t=0, beta=2 polynomial germ", [2, 0, 0], [0, 12, 12], 0)
    pressure = x - x*x + x**3/sp.Integer(3) - x*tau*tau/2
    magnetic = [x*tau, -x + x*x/2 - tau*tau/4, 1-x + x*x/2 - tau*tau/4]
    unknowns = pack_polynomial(s, pressure, magnetic, coords)
    verify(s, unknowns, "t=0, beta=0 polynomial germ", [-2, 0, 0], [0, -1, -1], 0)


if __name__ == "__main__":
    check_saved_beta0()
    check_polynomial_controls()
    print("PASS independent controls; no extension of X27's nonzero-strain Z6 is asserted", flush=True)
