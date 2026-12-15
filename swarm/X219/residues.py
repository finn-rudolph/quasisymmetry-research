"""Check the X219 normalizations of X151 D, using X151's arithmetic.

From the checkout root run swarm/sw run X219 swarm/X219/residues.py.
This does not check the Lean table semantics or establish any Lean theorem.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "X151"))
import sympy as sy
import b0_special
import zero_b0
import slow_red
from zero_norm import J, a, n, D, R, Z, coeff, env0


def boundary():
    """Independent T, A = 1 in units of R, small half-component Z."""
    r, rows = zero_b0.raw()
    q3 = zero_b0.initial(r, rows)[2]
    T, W, K = sy.symbols("T W K")
    pp, b02, b20, b11, I2 = sy.symbols("pp b02 b20 b11 I2")
    for e in (-1, 1):
        f = q3 if e == 1 else zero_b0.shifted(r, q3).subs(dict(I2=0, b11=0))
        weights = zero_b0.weights(int(e == -1), 1, -4, 2)
        groups = zero_b0.group(r, f, **weights)
        assert max(groups) == 7
        env = env0()
        env["s"] = T
        P, Q = 2, 2*Z
        for j in range(11):
            env[f'P{j}'], env[f'q{j}'] = P, Q
            P *= (a+2*j)*J*n*e
            Q *= -(4-2*j)*J*n*e
        h = sy.expand(12*coeff(r, groups[7], env)/(-2*J*n**3))
        h = h.subs({Z: J*W/(2*n), I2**2: K+3*J*b11, pp: 2*b02-4*b20-D})
        if e == 1:
            expected = ((-4*a**5+72*a**3-144*a**2-896*a-384)*W
                        + (2*a**3+36*a**2+160*a+96)*(D-J*K*T/n)
                        + a**4+9*a**3+86*a**2+384*a+240)
        else:
            expected = ((-4*a**5+28*a**4+424*a**3+1328*a**2+1248*a)*W
                        + (2*a**3-4*a**2-80*a-128)*D
                        - a**4+9*a**3+80*a**2+60*a-112)
        assert sy.expand(h-expected) == 0
        print("Q3 boundary", e, "OK")


def exceptional():
    """k R tends to A (symbol R), q/k^4 tends to Z in half variables."""
    r, rows = b0_special.special()
    weights = dict(ki=1, k=-1, s=1, **{f'R{i}': 1+2*i for i in range(11)},
                   **{f'q{i}': -4+2*i for i in range(11)})
    env = env0()
    env["s"] = 4*R
    P, Q = 2*R, 2*Z
    for j in range(11):
        env[f'R{j}'], env[f'q{j}'] = P, Q
        P *= -(1+2*j)*J*n
        Q *= (4-2*j)*J*n
    groups = b0_special.group(r, rows["C42"], **weights)
    assert max(groups) == 9
    h = coeff(r, groups[9], env)
    assert sy.expand(5*h+21*R*n**4*(12984*Z*n+43*J)) == 0
    assert sy.expand(h.subs(Z, -J/(168*n))) == 144*J*R*n**4
    print("C42 weight 9 OK")


def slow():
    """Replay the eight actual multiples in Slow.Triangular, with V = 2 J n W."""
    r, rows = slow_red.raw()
    g = r.g
    sign, nu, ki, s, V = (g[i] for i in ("J", "nu", "ki", "s", "V0"))
    kill = dict(I2=0, b11=0)
    h = 12*rows["Q3"].subs(kill)
    pivot = r.red(3*g["k"]**2*g["ni"]**2*rows["Q2"]).subs(kill)
    pivots = [pivot]
    for _ in range(3):
        pivots.append(r.D(pivots[-1]))
    for m, j in ((4,3), (4,2), (4,1), (2,4), (2,3), (2,2), (2,1), (2,1)):
        block = slow_red.group(r, h, ki=1, k=-1)[m]
        quotient, _ = divmod(block, g[f"V{j}"])
        h = r.red(24*h - 2*sign*nu*quotient*pivots[j-1])
    for e in (0, 1, 2):
        weight, top = slow_red.fronts(r, h, e, -e)
        assert weight == 2+3*e
        if e == 1:
            delta = 2*g["b02"]-4*g["b20"]-g["pp"]
            answer = (12*24**8//9)*ki**2*s**3*(sign*nu*(-62*delta-129)-572*s*V)
            assert r.red(top-answer) == 0
    print("Q3 slow eight steps OK")


if __name__ == "__main__":
    boundary()
    exceptional()
    slow()
