"""M301: a planar closed curve passing the rank-one axis tests (R1)-(R4) of rank_one.md with lambda0 = 0.
k_s = cos(w l)(alpha + gamma cos(w l)), w = 2 pi n / L, gamma = 4 pi / L, alpha > gamma.
Checks numerically (float64, a sample, not a proof): closure, embeddedness (no self-intersection of the polygon),
beta = alpha + gamma cos > 0, beta'' = 0 at the zeros of cos (exact by hand), number of curvature zeros.
"""
import numpy as np

def curve(n, alpha, L=2*np.pi, N=20000):
    w = 2*np.pi*n/L; gamma = 4*np.pi/L
    l = np.linspace(0, L, N, endpoint=False)
    theta = (alpha/w)*np.sin(w*l) + gamma*(l/2 + np.sin(2*w*l)/(4*w))
    dl = L/N
    x = np.cumsum(np.cos(theta))*dl; y = np.cumsum(np.sin(theta))*dl
    return l, x, y, theta, w, gamma

def segments_intersect(p, q, r, s):
    def orient(a, b, c):
        return np.sign((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))
    return orient(p, q, r)*orient(p, q, s) < 0 and orient(r, s, p)*orient(r, s, q) < 0

def embedded(x, y, M=1200):
    idx = np.linspace(0, len(x)-1, M).astype(int)
    P = np.stack([x[idx], y[idx]], 1)
    segs = [(P[i], P[(i+1) % M]) for i in range(M)]
    # coarse bounding-box grid test
    for i in range(M):
        for j in range(i+2, M):
            if i == 0 and j == M-1:
                continue
            a, b = segs[i]; c, d = segs[j]
            if max(a[0], b[0]) < min(c[0], d[0]) or max(c[0], d[0]) < min(a[0], b[0]):
                continue
            if max(a[1], b[1]) < min(c[1], d[1]) or max(c[1], d[1]) < min(a[1], b[1]):
                continue
            if segments_intersect(a, b, c, d):
                return False
    return True

for n, alpha in [(3, 2.5), (4, 2.5), (6, 3.0)]:
    l, x, y, theta, w, gamma = curve(n, alpha)
    close = np.hypot(x[-1]-x[0] + np.cos(theta[0])*(l[1]-l[0]), y[-1]-y[0] + np.sin(theta[0])*(l[1]-l[0]))
    ks = np.cos(w*l)*(alpha + gamma*np.cos(w*l))
    zeros = np.sum(np.sign(ks[1:]) != np.sign(ks[:-1])) + (np.sign(ks[0]) != np.sign(ks[-1]))
    emb = embedded(x, y)
    print(f"n={n} alpha={alpha} gamma={gamma:.3f}: closure gap={close:.2e}, sign changes of k_s={zeros}, "
          f"beta min={alpha-gamma:.3f}, embedded={emb}")
