"""M278. The closed axis on Sigma in high precision (mpmath Taylor integrator, 40 digits).

Same two equations as sigma_closed.py: z(A, v) = 0 (the extremal principal normals meet) and angle = 2 pi/3, with
y = W^2 the + root of F_q(A, v, y) = 0. Newton from the float64 solution; prints the residuals, the Jacobian (a
nondegenerate root persists under small perturbations of the equations), and the closure of the curve after three
periods. Frame system: X158 sharpness.md (1), t = W s.
usage: sigma_closed_hp.py swarm/M278/review/rerun/sigma_closed_2_3.json
"""
import sys
import json
import mpmath as mp

mp.mp.dps = 40
sol = json.load(open(sys.argv[1]))
TARGET = mp.mpf(sol['target'][0])/sol['target'][1]


def yroot(A, v):
    c2 = (A*A - 1)*4*v*v*(3*A*v*v + A - 2*v)
    c1 = (A*A - 1)*2*(4*v*v - 1)
    c0 = -3*A + 8*v
    return (-c1 + mp.sqrt(c1*c1 - 4*c2*c0))/(2*c2)


def flow(A, v, W, tend):
    a, b = mp.sqrt((A + 1)/2), mp.sqrt((A - 1)/2)
    c, d = (a + b)/W, (a - b)/W
    def F(t, y):
        ct, st = c*mp.cos(t), d*mp.sin(t)
        T, U, V = y[0:3], y[3:6], y[6:9]
        return ([ct*U[i] - st*V[i] for i in range(3)] + [-ct*T[i] + v*V[i] for i in range(3)]
                + [st*T[i] - v*U[i] for i in range(3)] + list(T))
    y0 = [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]
    return mp.odefun(F, 0, [mp.mpf(t) for t in y0])(tend)


def resid(A, v):
    W = mp.sqrt(yroot(A, v))
    y = flow(A, v, W, mp.pi/2)
    V, Y = y[6:9], y[9:12]
    n1 = [-V[0], -V[1], -V[2]]                      # second normal; the first is U(0) = (0, 1, 0)
    z = Y[2]*n1[0] - Y[0]*n1[2]                     # Y . (n0 x n1)
    return mp.matrix([z, mp.acos(n1[1])/mp.pi - TARGET])


A, v = mp.mpf(repr(sol['A'])), mp.mpf(repr(sol['v']))
h = mp.mpf(10)**(-14)
for it in range(8):
    r = resid(A, v)
    J = mp.matrix(2, 2)
    for j, (dA, dv) in enumerate([(h, 0), (0, h)]):
        col = (resid(A + dA, v + dv) - resid(A - dA, v - dv))/(2*h)
        J[0, j], J[1, j] = col[0], col[1]
    step = mp.lu_solve(J, r)
    A, v = A - step[0], v - step[1]
    print(f'Newton {it}: |residual| = {mp.nstr(mp.norm(r), 5)}  |step| = {mp.nstr(mp.norm(step), 5)}', flush=True)
    if mp.norm(step) < mp.mpf(10)**(-34):
        break
r = resid(A, v)
W = mp.sqrt(yroot(A, v))
print('A =', mp.nstr(A, 34))
print('v =', mp.nstr(v, 34))
print('W = n =', mp.nstr(W, 34))
print('residuals (z, angle/pi - 2/3) =', mp.nstr(r[0], 5), mp.nstr(r[1], 5))
print('Jacobian d(z, angle/pi)/d(A, v) =', [[mp.nstr(J[i, j], 12) for j in range(2)] for i in range(2)],
      ' determinant', mp.nstr(mp.det(J), 12), ' singular values', [mp.nstr(t, 8) for t in mp.svd_r(J, compute_uv=False)])
print('moved from the float64 solution by', mp.nstr(abs(A - mp.mpf(repr(sol['A']))), 3), mp.nstr(abs(v - mp.mpf(repr(sol['v']))), 3))
y = flow(A, v, W, 3*mp.pi)
T, U, V, Y = y[0:3], y[3:6], y[6:9], y[9:12]
print('after 3 periods: |gamma(L) - gamma(0)| =', mp.nstr(mp.norm(mp.matrix(Y))/W, 5))
print('   T =', [mp.nstr(t, 8) for t in T], ' U =', [mp.nstr(t, 8) for t in U], ' V =', [mp.nstr(t, 8) for t in V])
frame = mp.norm(mp.matrix([T[0] - 1, T[1], T[2], abs(U[1]) - 1, U[0], U[2], abs(V[2]) - 1, V[0], V[1]]))
print('   frame defect from diag(1, +-1, +-1):', mp.nstr(frame, 5), ' length L = 3 pi/W =', mp.nstr(3*mp.pi/W, 30))
assert mp.norm(r) < mp.mpf(10)**(-30) and mp.norm(mp.matrix(Y))/W < mp.mpf(10)**(-28) and abs(mp.det(J)) > mp.mpf(10)**(-3)
print('PASS: nondegenerate solution of the two closure equations to 30 digits; the axis closes after three periods')
