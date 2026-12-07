"""M144 review: two small checks behind Q2's verdicts 3-4.

(1) Lemma 6.1(i) from (L2) alone: for Killing data K = k0 e^{i t0 s}, Q = Qt e^{2 i t0 s} (Bishop frame, real data),
    g := K' + 2 conj(K) Q satisfies g' = h_F K - 2 conj(g) Q iff h_F = 4|Qt|^2 - t0^2, and 4 Im(conj(K) g) =
    4 k0^2 (t0 + 2 Im Qt). On a circle (t0 = 0) with w0 != 0 this forces h_F = 4|Qt|^2 > 0.
(2) The (LM) bounds at h_F <= 0 (not only h_F < 0): with h_F = c1^2 + <rho^2> + w^2 <k^-4> - 2 w <tau k^-2>
    (w = omega0), random closed-curve data with h_F <= 0 satisfy |4w| <= 8 sup|tau| sup k^2 and |c1| <= 2 sup|tau|.
"""
import numpy as np, sympy as sp

s, t0, k0 = sp.symbols("s t0 k0", real=True)
qr, qi = sp.symbols("qr qi", real=True)
hF = sp.Symbol("h_F", real=True)
Qt = qr + sp.I * qi
K = k0 * sp.exp(sp.I * t0 * s)
Q = Qt * sp.exp(2 * sp.I * t0 * s)
g = sp.diff(K, s) + 2 * sp.conjugate(K) * Q
res = sp.simplify(sp.expand((sp.diff(g, s) - (hF * K - 2 * sp.conjugate(g) * Q)) / K))
sol = sp.solve(sp.Eq(res, 0), hF)
print("(1) h_F from level 2:", sol, " expected", sp.expand(4 * (qr**2 + qi**2) - t0**2))
w0 = sp.simplify(4 * sp.im(sp.expand(sp.conjugate(K) * g)))
print("    4 Im(conj(K) g) =", sp.factor(w0), " expected", sp.factor(4 * k0**2 * (t0 + 2 * qi)))
assert len(sol) == 1 and sp.simplify(sol[0] - (4 * (qr**2 + qi**2) - t0**2)) == 0
assert sp.simplify(w0 - 4 * k0**2 * (t0 + 2 * qi)) == 0

rng = np.random.default_rng(1)
n, trials, hits, worst = 512, 200000, 0, (0.0, 0.0)
x = np.linspace(0, 2 * np.pi, n, endpoint=False)
for _ in range(trials):
    m = rng.integers(1, 6)
    kap = 1 + 0.5 * rng.uniform(-1, 1) * np.cos(m * x + rng.uniform(0, 6.3))
    tau = rng.normal() * 10 ** rng.uniform(-3, 0) * np.cos(rng.integers(0, 4) * x + rng.uniform(0, 6.3))
    w = rng.normal() * 10 ** rng.uniform(-3, 1)
    c1 = rng.normal() * 10 ** rng.uniform(-3, 0)
    rho2 = abs(rng.normal()) * 10 ** rng.uniform(-6, 0)
    h = c1**2 + rho2 + w**2 * np.mean(kap**-4) - 2 * w * np.mean(tau * kap**-2)
    if h > 0:
        continue
    hits += 1
    r1 = abs(4 * w) / (8 * np.max(abs(tau)) * np.max(kap**2))
    r2 = abs(c1) / (2 * np.max(abs(tau)))
    worst = (max(worst[0], r1), max(worst[1], r2))
print(f"(2) samples with h_F <= 0: {hits}; max |W|/(8 sup|tau| sup k^2) = {worst[0]:.4f}, max |c1|/(2 sup|tau|) = {worst[1]:.4f}")
assert hits > 1000 and worst[0] <= 1 and worst[1] <= 1
print("OK")
