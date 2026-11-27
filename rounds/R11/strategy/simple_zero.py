# Last updated 2026-11-26 20:53 by X44
"""Compare M94's shear coefficient with the derivative of W on M40's g=0 wall.

Run from the repository root with swarm/sw run X44 rounds/R11/strategy/simple_zero.py.
The only input is the integer witness equations. M40's level column order is
harmonic Cauchy data first, then the three components of u, in descending
lexicographic order within degree. Its even kernel assigns eL_j to the
nonpivot columns in order (m40_engine.py, vj.py).
"""
from math import factorial
from pathlib import Path
import sys

import sympy as sp

from qslib.engines.jetsys import JetSys, monomials


def complete_level(system, jet, level):
    variables = []

    def unknown():
        v = sp.Symbol(f"c{len(variables)}")
        variables.append(v)
        return v

    for a, b, c in monomials(level, level):
        if c <= 1 and (b + c) % 2:
            jet[system.ic[a, b, c]] = unknown()
    for c in range(2, level + 1):
        for a in range(level - c + 1):
            b = level - c - a
            jet[system.ic[a, b, c]] = -(
                (a + 2) * (a + 1) * jet[system.ic[a + 2, b, c - 2]]
                + (b + 2) * (b + 1) * jet[system.ic[a, b + 2, c - 2]]
            ) / (c * (c - 1))
    for component in range(3):
        for a, b, c in monomials(level - 1, level - 1):
            if (b + c) % 2 == int(component == 0):
                jet[system.iu[component][a, b, c]] = unknown()

    equations = [row for row, lev in zip(system.residual_exact(jet), system.rowlev) if lev == level]
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    solution, = sp.linsolve((matrix, rhs), variables)
    free = [v for v, value in zip(variables, solution) if value == v]
    rename = {v: sp.Symbol(f"e{level}_{j}") for j, v in enumerate(free)}
    values = {v: value.xreplace(rename) for v, value in zip(variables, solution)}
    for j, lev in enumerate(system.collev):
        if lev == level:
            jet[j] = sp.expand(jet[j].xreplace(values))
    print(f"level {level}: {len(variables)} columns, rank {matrix.rank()}, {len(free)} free")


def compare_native_coordinates(system, jet):
    """Replay M40's actual free-coordinate convention at the two project primes."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "swarm" / "M40"))
    from m40_engine import Model

    for prime in (65521, 65519):
        native = Model(prime, 5, verbose=False)
        param_dirs = {"h": (1, 0, 0), "s": (0, 0, 1)}
        reduced = native.build(0, 0, 0, params=param_dirs, verbose=False)
        symbols = [sp.Symbol(name) for name in reduced["names"]]
        harmonic_free = native.R.harmonic_basis()[2]
        count = 0
        for col, poly in zip(native.S.cols, reduced["X0"]):
            if col[1] > 4:
                continue
            if col[0] == "chi":
                j = system.ic[harmonic_free[col[2]]]
            else:
                j = system.iu[col[2]][native.R.mons[col[3]]]
            image = {}
            for mon, coeff in sp.Poly(jet[j], *symbols, domain=sp.QQ).terms():
                v = int(coeff.p) * pow(int(coeff.q), -1, prime) % prime
                if v:
                    image[mon] = v
            if image != {m: int(c) for m, c in poly.to_dict().items()}:
                raise ValueError(f"native coordinate mismatch at {col}, prime {prime}")
            count += 1
        print(f"M40 at {prime}: {count} low coordinate polynomials match")


def main():
    h, s, x = sp.symbols("h s x")
    system = JetSys(4)
    jet = [sp.S.Zero] * system.n
    one = sp.S.One
    jet[system.ic[0, 0, 1]] = jet[system.iu[2][0, 0, 0]] = one
    jet[system.ic[1, 0, 1]] = jet[system.iu[0][0, 0, 1]] = one
    jet[system.ic[1, 1, 0]] = jet[system.iu[0][0, 1, 0]] = h
    jet[system.iu[1][1, 0, 0]] = 2 * s - h
    jet[system.iu[2][1, 0, 0]] = -one
    for level in (3, 4):
        complete_level(system, jet, level)
    if any(sp.expand(row) != 0 for row in system.residual_exact(jet)):
        raise ValueError("the symbolic four-jet fails the witness equations")
    compare_native_coordinates(system, jet)

    def chi_on_line(dy, dz):
        return factorial(dy) * factorial(dz) * sum(
            jet[system.ic[a, dy, dz]] * x**a for a in range(5 - dy - dz)
        )

    # On the line, B=(0,b,c), grad F=(F_x,0,0), G=B.grad F.
    # chi is odd under (y,z)->(-y,-z). Its transverse Hessian vanishes there.
    b, c = chi_on_line(1, 0), chi_on_line(0, 1)
    fx = sp.diff(b*b + c*c, x)
    fyy = 2 * (sp.diff(b, x)**2 + b*chi_on_line(3, 0) + c*chi_on_line(2, 1))
    fyz = 2 * (sp.diff(b, x)*sp.diff(c, x) + b*chi_on_line(2, 1) + c*chi_on_line(1, 2))
    fzz = 2 * (sp.diff(c, x)**2 + b*chi_on_line(1, 2) + c*chi_on_line(0, 3))
    gy = sp.diff(b, x)*fx + b*fyy + c*fyz
    gz = sp.diff(c, x)*fx + b*fyz + c*fzz
    w = fx * (c*gy - b*gz)
    g1 = sp.expand(w.diff(x).subs(x, 0) / 2)
    e30, e32, e33 = sp.symbols("e3_0 e3_2 e3_3")
    kappa6 = -120 * (3*e30 - e32 + 2*(h-s)*e33 + h**2*(h-s))
    if sp.expand(w.subs(x, 0)) != 0 or sp.expand(30*g1 - kappa6) != 0:
        raise ValueError(f"guard mismatch at g=0, W'/2 = {g1}")
    print("W(0) = 0")
    print("g'(0) = W'(0)/2 =", g1)
    print("30 g'(0) - kappa_6 = 0 over Q, all even kernel coordinates free")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(3)
