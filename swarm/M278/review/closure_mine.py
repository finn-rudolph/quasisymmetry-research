"""M278 referee: independent closure check of the lane's closed example on Sigma and of the two lambda = 4/3 points.
Plain Frenet equations T' = k N, N' = -k T + tau B, B' = -tau N, gamma' = T in arclength s (not the lane's rotating
frame system), k = sqrt(K), K = A + sqrt(A^2 - 1) cos(2 om s), tau = om (v - 1/K) (3a5e47e5 / X151 conic,
tau = I2 + (1 - lambda) A om - om/K with I2 = om (v + (lambda - 1) A)). mpmath Taylor integrator, 30 digits.
Sigma: om = n = sqrt(y), y the root of F_q(A, v, y) = 0 near the lane's value (computed here)."""
import mpmath as mp
mp.mp.dps = 30

def frenet(A, v, om, s_end, s_out):
    rt = mp.sqrt(A*A - 1)
    def F(s, y):
        K = A + rt*mp.cos(2*om*s); k = mp.sqrt(K); tau = om*(v - 1/K)
        T, N, B = y[0:3], y[3:6], y[6:9]
        return [k*N[i] for i in range(3)] + [-k*T[i] + tau*B[i] for i in range(3)] + [-tau*N[i] for i in range(3)] + list(T)
    sol = mp.odefun(F, 0, [mp.mpf(t) for t in [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]], tol=mp.mpf(10)**(-28), degree=30)
    return [sol(s) for s in s_out]

def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def dot(a, b): return sum(x*y for x, y in zip(a, b))

def analyse(name, A, v, om, periods):
    P = mp.pi/om                       # period of K in s
    pts = [P/2] + ([periods*P] if periods else [])
    out = frenet(A, v, om, pts[-1], pts)
    y = out[0]
    n0, n1, Y = [0, 1, 0], y[3:6], y[9:12]    # principal normals at s = 0 (K max) and s = P/2 (K min)
    z = dot(Y, cross(n0, n1))
    ang = mp.acos(dot(n0, n1))
    print(f"{name}: A={mp.nstr(A, 15)} v={mp.nstr(v, 15)} om={mp.nstr(om, 15)}  z = {mp.nstr(z, 6)}  angle/pi = {mp.nstr(ang/mp.pi, 12)}")
    if periods:
        y = out[1]
        disp = mp.sqrt(sum(t*t for t in y[9:12]))
        fr = mp.sqrt(sum((y[i] - [1, 0, 0, 0, 1, 0, 0, 0, 1][i])**2 for i in range(9)))
        print(f"   after {periods} periods (s = {mp.nstr(periods*P, 15)}): |gamma(L)-gamma(0)| = {mp.nstr(disp, 5)}, Frenet frame defect = {mp.nstr(fr, 5)}")

# Sigma example (lane's 34-digit values of A, v; n from F_q here)
A = mp.mpf('1.920607394135041561166478321688787'); v = mp.mpf('0.4720172312968257813072123537077473')
c2 = (A*A - 1)*4*v*v*(3*A*v*v + A - 2*v); c1 = (A*A - 1)*2*(4*v*v - 1); c0 = -3*A + 8*v
ys = [(-c1 + sgn*mp.sqrt(c1*c1 - 4*c2*c0))/(2*c2) for sgn in (1, -1)]
print("roots y of F_q:", [mp.nstr(t, 20) for t in ys])
om = mp.sqrt(ys[0])
print("n = om =", mp.nstr(om, 30), " w_0 = n L/(2 pi) with L = 3 pi/n:", mp.nstr(om*3*mp.pi/om/(2*mp.pi), 10))
analyse("Sigma example", A, v, om, 3)
# lambda = 4/3 points (my polished values, check43.txt): om = W = sqrt(y)
for (a, b, yy) in [('1.00008024385743', '0.372188491659524', '6.82590857371281'), ('2.09728605032101', '0.792792474799126', '0.0828398728826221')]:
    analyse("lambda=4/3 point", mp.mpf(a), mp.mpf(b), mp.sqrt(mp.mpf(yy)), 0)
