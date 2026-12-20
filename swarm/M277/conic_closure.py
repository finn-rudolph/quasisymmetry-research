"""M277. Spatial closure test of a conic axis: K = A + e cos(2 om l), tau = J - om/K (eta = 1).

Run: swarm/sw run M277 swarm/M277/conic_closure.py A om J [digits]
The curve has half-turn symmetries about the principal normal lines at the extrema of K (X151 periodic.md).
One cell (length pi/|om|) acts by rho_1 rho_0: a screw motion about the common perpendicular of the two normal lines
n_0 (at l = 0) and n_1 (at l = pi/(2 om)), with translation 2 d and angle 2 theta (d = distance, theta = angle of the
lines).  Closed after m cells iff d = 0 and theta/pi = j/m.  Numerical (mpmath Taylor integration), to the digits
printed; the decision 'd != 0' is numerical.
"""
import sys
import mpmath as mp

mp.mp.dps = int(sys.argv[4]) if len(sys.argv) > 4 else 30
A, om, J = [mp.mpf(a) for a in sys.argv[1:4]]
e = mp.sqrt(A * A - 1)
half = mp.pi / (2 * abs(om))


def rhs(l, y):
    K = A + e * mp.cos(2 * om * l)
    k = mp.sqrt(K)
    tau = J - om / K
    X, T, N, B = y[0:3], y[3:6], y[6:9], y[9:12]
    return list(T) + [k * n for n in N] + [-k * t + tau * b for t, b in zip(T, B)] + [-tau * n for n in N]


y0 = [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1]
sol = mp.odefun(rhs, 0, y0)
y = sol(half)
X1, N1 = mp.matrix(y[0:3]), mp.matrix(y[6:9])
N0 = mp.matrix([0, 1, 0])
cross = mp.matrix([N0[1] * N1[2] - N0[2] * N1[1], N0[2] * N1[0] - N0[0] * N1[2], N0[0] * N1[1] - N0[1] * N1[0]])
cn = mp.norm(cross)
theta = mp.atan2(cn, N0.T * N1 if False else (N0[0] * N1[0] + N0[1] * N1[1] + N0[2] * N1[2]))
d = (X1[0] * cross[0] + X1[1] * cross[1] + X1[2] * cross[2]) / cn
print("A, om, J =", A, om, J)
print("half cell length      =", half)
print("angle of the normal lines theta/pi =", theta / mp.pi)
print("distance of the lines d            =", d)
print("cell translation 2 d               =", 2 * d, " (cell length", 2 * half, ")")
print("=> axis", "may close (d = 0 to the working precision)" if abs(d) < mp.mpf(10) ** (-mp.mp.dps + 8) else
      "does NOT close: each cell is a screw motion with nonzero translation")
