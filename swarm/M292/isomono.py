"""M292 check 2 (exact symbolic + float test): the isomonodromic flow of the one-harmonic frame system.

In x = e^{i phi} the SU(2) frame system (lib.py) is  Psi_x = Psi A(x),
    A = A0 + A1/x + A2/x^2,
    A0 = -(1/2)(b s1/(2i) + a s2/2),  A1 = -(r/2) s3,  A2 = -(1/2)(-b s1/(2i) + a s2/2).
We look for all deformations  Psi_t = Psi B(x),  B = B1 x + B0 + Bm/x, with
    A_t = [A, B] + B_x .
Part 1 solves this linear system exactly for (a_t, b_t, r_t, B).
Part 2 integrates the flow in float64 and checks that cos Theta (lib.cell) stays constant.
"""
import sys
import numpy as np
import sympy as sp

a, b, r = sp.symbols('a b r', real=True)
x = sp.symbols('x')
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])


def comm(X, Y):
    return X*Y - Y*X


def solve_flow():
    A0 = -sp.Rational(1, 2)*(b*s1/(2*sp.I) + a*s2/2)
    A1 = -r/2*s3
    A2 = -sp.Rational(1, 2)*(-b*s1/(2*sp.I) + a*s2/2)
    at, bt, rt = sp.symbols('a_t b_t r_t')
    u = sp.symbols('u0:9')
    B1 = u[0]*s1 + u[1]*s2 + u[2]*s3
    B0 = u[3]*s1 + u[4]*s2 + u[5]*s3
    Bm = u[6]*s1 + u[7]*s2 + u[8]*s3
    dA0 = -sp.Rational(1, 2)*(bt*s1/(2*sp.I) + at*s2/2)
    dA1 = -rt/2*s3
    dA2 = -sp.Rational(1, 2)*(-bt*s1/(2*sp.I) + at*s2/2)
    eqs = []
    # powers x^1, x^0, x^-1, x^-2, x^-3 of  A_t - [A,B] - B_x
    E = {1: -comm(A0, B1),
         0: dA0 - comm(A0, B0) - comm(A1, B1) - B1,
         -1: dA1 - comm(A0, Bm) - comm(A1, B0) - comm(A2, B1),
         -2: dA2 - comm(A1, Bm) - comm(A2, B0) + Bm,
         -3: -comm(A2, Bm)}
    for k, Mx in E.items():
        eqs += [sp.expand(e) for e in Mx]
    unk = list(u) + [at, bt, rt]
    sol = sp.linsolve(eqs, unk)
    # the solution satisfies every equation identically (exact check)
    (s0,) = tuple(sol)
    d0 = dict(zip(unk, s0))
    assert all(sp.simplify(e.subs(d0)) == 0 for e in eqs), 'zero-curvature residual'
    print('zero-curvature equations: all', len(eqs), 'residuals vanish identically after substitution')
    return sol, unk


def main():
    sol, unk = solve_flow()
    (s,) = tuple(sol)
    free = sorted(set().union(*[e.free_symbols for e in s]) - {a, b, r}, key=str)
    print('free parameters of the solution space:', free)
    d = dict(zip(unk, s))
    at, bt, rt = unk[-3:]
    for name in (at, bt, rt):
        print(name, '=', sp.factor(d[name]))
    for i in range(9):
        print(unk[i], '=', sp.factor(d[unk[i]]))
    # normalise the free parameter so that d/dt is explicit
    f = free[0]
    va = sp.simplify(d[at]/f); vb = sp.simplify(d[bt]/f); vr = sp.simplify(d[rt]/f)
    print('flow direction (a_t, b_t, r_t) per unit of', f, ':', va, ',', vb, ',', vr)
    # invariants of the flow direction
    X2 = a**2 - b**2
    print('d(a^2-b^2)/dt =', sp.factor(2*a*va - 2*b*vb))
    U = sp.log((a + b)/(a - b))
    print('dU/dt, U = log((a+b)/(a-b)) :', sp.factor(sp.diff(U, a)*va + sp.diff(U, b)*vb))
    print('d(ab)/dt =', sp.factor(a*vb + b*va))
    sys.stdout.flush()

    # Part 2: float test
    sys.path.insert(0, 'swarm/M292')
    from lib import cell
    from scipy.integrate import solve_ivp
    fa = sp.lambdify((a, b, r), va, 'numpy')
    fb = sp.lambdify((a, b, r), vb, 'numpy')
    fr = sp.lambdify((a, b, r), vr, 'numpy')
    for (a0, b0, r0) in [(1.7, 0.6, 0.47), (3.1, 0.25, -0.8), (1.2, 1.0, 0.35)]:
        sol = solve_ivp(lambda t, y: [fa(*y), fb(*y), fr(*y)], (0, 1.0), [a0, b0, r0],
                        method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
        print(f'start (a,b,r)=({a0},{b0},{r0})')
        for t in np.linspace(0, sol.t[-1], 6):
            y = sol.sol(t)
            c, z, e, Y, M = cell(*y)
            print(f'  t={t:.3f} a={y[0]:.6f} b={y[1]:.6f} r={y[2]:.6f} '
                  f'cosTheta={c:.13f} pitch={z:.6f}')


if __name__ == '__main__':
    main()
