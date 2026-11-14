"""Gauge-fix (s -> s + g(p,b), X_z(p,b,0) = 0) saved s-gauge solutions and compare coefficient sizes.
Usage: gfix_test.py N file.npy out.npy [es=..]"""
import sys, numpy as np, jax.numpy as jnp
from m2lib import Chart, sfix_chart, s_gauge_fix

N, f, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
fes = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
kw = dict(fix_Xe=1.0, fix_C=0.7, fix_es=fes)
S0 = Chart(N, gauge='s', **kw)
S1 = sfix_chart(N, **kw)
y0 = np.load(f)
y1, rz = s_gauge_fix(S0, y0, S1)
F0 = np.linalg.norm(np.asarray(S0.F(jnp.asarray(y0))))
F1 = np.linalg.norm(np.asarray(S1.F(jnp.asarray(y1))))
print(f"N={N}: |F| before {F0:.2e}, after gauge fix {F1:.2e} (max |X_z(p,b,0)| {rz:.1e}); unknowns {S0.ny} -> {S1.ny}")
for nm, S, y in (("before", S0, y0), ("after ", S1, y1)):
    d = S.parts(jnp.asarray(y))
    es = np.asarray(S.A.d(S.e_series(d), 2))
    print(f"  {nm}: |y|={np.linalg.norm(y):.2e}; coef max by degree: " +
          " ".join(f"{np.max(np.abs(y[S.degy == k])):.1e}" for k in range(1, N + 1)))
    print(f"          e_s by degree: " + " ".join(f"{np.max(np.abs(es[S.A.deg[:len(es)] == k])):.1e}" for k in range(N - 1)))
np.save(out, y1)
