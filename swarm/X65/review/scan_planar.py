"""How large is the class of planar references that pass X65's moment test?  (referee, X65; numerical, float64)

A convex plane curve is given by its radius of curvature rho(theta) > 0 in the normal angle, without first
harmonics (closure).  Moments are angular means <Z f rho> with Z in {cos, sin, H} (H the support function); the common
normalisation and the common sign of the Frenet normal cancel in c0.  Columns (lane's (1)):
    C0 = M(1/y), C1 = M((y^2)'/y) = M(4 rho_theta), C2 = M(A_*/y), M(y),   y = rho^2,
    A_* = (2/rho) (rho E_theta)_theta,  E = rho_theta^2/rho^4 + 1/(4 rho^2).
Test: the columns are independent and 3 c0 > mean(y^2) = <rho^5>/<rho>.
Derivatives spectrally (FFT, 1024 nodes).  The value at the lane's curve is compared with check_moments_indep.py.
"""
import numpy as np

N = 1024
TH = 2 * np.pi * np.arange(N) / N
K = np.fft.fftfreq(N, 1.0 / N)


def d(f):
    return np.real(np.fft.ifft(1j * K * np.fft.fft(f)))


def test(coef):
    """coef: dict n -> (a_n, b_n), n >= 2.  Returns (c0, mean_y2, smin_rel, rho_min)."""
    rho = np.ones(N)
    H = np.ones(N)
    for n, (a, b) in coef.items():
        c, s = np.cos(n * TH), np.sin(n * TH)
        rho += a * c + b * s
        H += (a * c + b * s) / (1 - n * n)
    if rho.min() <= 0:
        return None
    rt = d(rho)
    E = rt**2 / rho**4 + 1 / (4 * rho**2)
    Astar = 2 / rho * d(rho * d(E))
    Z = [np.cos(TH), np.sin(TH), H]
    cols = [1 / rho**2, 4 * rt, Astar / rho**2]
    Mat = np.array([[np.mean(z * f * rho) for f in cols] for z in Z])
    My = np.array([np.mean(z * rho**2 * rho) for z in Z])
    sv = np.linalg.svd(Mat, compute_uv=False)
    if sv[-1] < 1e-10 * sv[0]:
        return np.nan, np.mean(rho**5) / np.mean(rho), sv[-1] / sv[0], rho.min()
    c = np.linalg.solve(Mat, My)
    my2 = np.mean(rho**5) / np.mean(rho)
    return c[0], my2, sv[-1] / sv[0], rho.min()


def lane_curve():
    return {2: (0.25, 0.0), 3: (0.125, 0.0)}


if __name__ == "__main__":
    c0, my2, srel, rmin = test(lane_curve())
    print(f"lane curve: c0 = {c0:.13f} (mpmath: 0.9896555923330), mean y^2 = {my2:.13f}, 3c0 - mean y^2 = "
          f"{3*c0-my2:.4f}, smin/smax = {srel:.2e}")
    assert abs(c0 - 0.9896555923330) < 1e-10 and abs(my2 - 11517 / 8192) < 1e-12

    print("\n1. rho = 1 + a cos 2t + b cos 3t (grid, rho_min > 0.05):")
    rows = []
    for a in np.linspace(-0.6, 0.6, 25):
        for b in np.linspace(-0.6, 0.6, 25):
            if abs(b) < 1e-9:
                continue
            r = test({2: (a, 0.0), 3: (b, 0.0)})
            if r is None or r[3] < 0.05:
                continue
            rows.append((a, b) + r)
    rows = np.array(rows)
    sing = np.isnan(rows[:, 2])
    print(f"   rank loss (smin/smax < 1e-10; rotationally symmetric): {sing.sum()} curves, e.g. a=0")
    rows = rows[~sing]
    passed = rows[:, 2] * 3 > rows[:, 3]
    print(f"   {len(rows)} curves, pass {passed.sum()}, fail {(~passed).sum()}; "
          f"min smin/smax = {rows[:,4].min():.1e}")
    if (~passed).any():
        for row in rows[~passed][:8]:
            print("   fail: a=%.3f b=%.3f c0=%.4f mean y^2=%.4f smin/smax=%.1e rho_min=%.3f" % tuple(row))
    margin = 3 * rows[:, 2] - rows[:, 3]
    print(f"   3c0 - mean y^2: min {margin.min():.3f}, max {margin.max():.3f}")
    print("   finer grid (49 x 49), pass rate by rho_min (rank-loss curves b = 0 or a = 0 removed):")
    rows = []
    for a in np.linspace(-0.6, 0.6, 49):
        for b in np.linspace(-0.6, 0.6, 49):
            if abs(b) < 1e-9:
                continue
            r = test({2: (a, 0.0), 3: (b, 0.0)})
            if r is None or np.isnan(r[0]):
                continue
            rows.append((a, b) + r)
    rows = np.array(rows)
    for rm in (0.05, 0.2, 0.3, 0.4, 0.5):
        sel = rows[:, 5] >= rm
        p = 3 * rows[sel, 2] > rows[sel, 3]
        print(f"   rho_min >= {rm}: {sel.sum()} curves, pass {p.sum()}, fail {(~p).sum()}; "
              f"c0 in [{rows[sel,2].min():.3f}, {rows[sel,2].max():.3f}]")

    print("\n2. Near the circle, rho = 1 + eps (2 cos 2t + cos 3t):")
    for eps in (0.1, 0.03, 0.01, 0.003, 0.001):
        c0, my2, srel, _ = test({2: (2 * eps, 0.0), 3: (eps, 0.0)})
        print(f"   eps={eps:<6} c0={c0:.6f} mean y^2={my2:.6f} 3c0-mean y^2={3*c0-my2:.4f} smin/smax={srel:.1e}")

    print("\n3. Random curves rho = 1 + sum_{n=2}^{6} (a_n cos nt + b_n sin nt), coefficients N(0, s^2/n^2):")
    rng = np.random.default_rng(65)
    for s in (0.05, 0.15, 0.3, 0.5):
        npass = nfail = nbad = 0
        worst = []
        for _ in range(400):
            coef = {n: tuple(rng.normal(0, s / n, 2)) for n in range(2, 7)}
            r = test(coef)
            if r is None or r[3] < 0.05:
                nbad += 1
                continue
            if 3 * r[0] > r[1]:
                npass += 1
            else:
                nfail += 1
                worst.append(r)
        print(f"   s={s}: pass {npass}, fail {nfail}, discarded (rho_min<0.05) {nbad}")
        for r in worst[:4]:
            print("      fail: c0=%.4f mean y^2=%.4f smin/smax=%.1e rho_min=%.3f" % r)

    print("\n4. Constant width (odd harmonics only; C1 = 0 identically), rho = 1 + a cos 3t + b cos 5t + c sin 5t:")
    for a, b, c in [(0.3, 0.1, 0.0), (0.3, 0.0, 0.1), (0.2, 0.1, 0.1), (0.0, 0.2, 0.0)]:
        r = test({3: (a, 0.0), 5: (b, c)})
        print(f"   a={a} b={b} c={c}: c0={r[0]:.4f} mean y^2={r[1]:.4f} smin/smax={r[2]:.1e}")
