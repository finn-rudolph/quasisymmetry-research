"""M278. Independent closure check of the closed example on Sigma: integrate the plain Frenet equations
T' = k N, N' = -k T + tau B, B' = -tau N, gamma' = T with k = sqrt(K), K = A + sqrt(A^2-1) cos(2 W s),
tau = W (v - 1/K), over m periods pi/W (RK4, float64, two step sizes). No use of X158's rotated frame."""
import sys, json
import numpy as np
sol = json.load(open(sys.argv[1]))
A, v, W, m = sol['A'], sol['v'], sol['W'], sol['m']
rt = np.sqrt(A*A - 1)
def rhs(s, F):
    K = A + rt*np.cos(2*W*s); k = np.sqrt(K); tau = W*(v - 1/K)
    T, N, B, g = F
    return np.array([k*N, -k*T + tau*B, -tau*N, T])
L = m*np.pi/W
for steps in (60000, 240000):
    F = np.eye(4, 3); h = L/steps; s = 0.0
    tot_tau = 0.0
    for i in range(steps):
        k1 = rhs(s, F); k2 = rhs(s + h/2, F + h/2*k1); k3 = rhs(s + h/2, F + h/2*k2); k4 = rhs(s + h, F + h*k3)
        F = F + h/6*(k1 + 2*k2 + 2*k3 + k4); s += h
    print(f"steps={steps}: |gamma(L)-gamma(0)| = {np.linalg.norm(F[3]):.3e}, Frenet frame defect |F(L)-F(0)| = {np.linalg.norm(F[:3]-np.eye(3)):.3e}, L = {L:.10f}")
ss = np.linspace(0, L, 200001)
K = A + rt*np.cos(2*W*ss)
print(f"total curvature / 2pi = {np.trapezoid(np.sqrt(K), ss)/(2*np.pi):.6f}, total torsion / 2pi = {np.trapezoid(W*(v - 1/K), ss)/(2*np.pi):.6f}")
