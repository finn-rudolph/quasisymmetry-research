"""Consistency checks of the T3 least-squares forms against the nonlinear metrics (small steps)."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import t23, metrics
cfg = t23.Config(sys.argv[1] if len(sys.argv) > 1 else "QHb5")
rng = np.random.default_rng(1)
x = rng.standard_normal(len(cfg.keys)) * cfg.off
x *= 0.01 / cfg.budget(x)
for sc in cfg.scores:
    a, M = sc.quad()
    v, g = sc.value(x)
    print("score quad vs value:", np.sum((a + M @ x) ** 2) / v - 1, " base:", np.sum(a ** 2) / sc.value()[0] - 1)
print("budget(x) =", cfg.budget(x))
# trust region sanity: random problem
A = rng.standard_normal((50, 6)); a = rng.standard_normal(50); Bm = np.eye(6) * 2
y, mu = t23.tr_solve(a, A, Bm, 0.3)
print("TR: constraint", np.sqrt(y @ Bm @ y), "mu", mu)
# unconstrained case
y2, mu2 = t23.tr_solve(a, A, Bm, 100.0)
print("TR unconstrained matches lstsq:", np.allclose(y2, np.linalg.lstsq(A, -a, rcond=None)[0]), mu2)
