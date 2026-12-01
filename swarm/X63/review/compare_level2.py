"""Compare X63's level-2 sign criterion (10) with the level-2 loop identities (LM) and (S4.1) on random data.

(LM): h = <p^2 + q^2> - 2 c <u tau>, so h > 0 is automatic when c <u tau> <= 0.
(S4.1) pointwise: x^2 + tau^2 <= R everywhere gives h >= 0.
Run from the repository root: taskset -c 16-19 ~/Code/lanes/.venv/bin/python -B swarm/X63/review/compare_level2.py
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_sign as cs

s = np.linspace(0, cs.L, 20001)[:-1]
n10 = n10_notLM = n10_notS41 = n_S41 = 0
lm_err = 0
for i in range(2000):
    m, lu = cs.random_curve()
    c = cs.rng.choice([-1, 1]) * cs.rng.uniform(0.2, 2.0)
    h = abs(cs.rng.normal(0, 1.5))
    d = cs.level2(m, lu, c, h, s)
    if d["R"].min() < 1e-6:
        continue
    u = 1 / d["kap"] ** 2
    lm = (d["p"] ** 2 + d["q"] ** 2).mean() - 2 * c * (u * d["tau"]).mean()
    lm_err = max(lm_err, abs(lm - h))
    crit10 = np.max(np.abs(d["th1"] + 2 * d["tau"]) / (2 * d["r"])) <= 1
    s41 = np.all(d["x"] ** 2 + d["tau"] ** 2 <= d["R"])
    n_S41 += s41
    if crit10:
        n10 += 1
        n10_notLM += c * (u * d["tau"]).mean() > 0
        n10_notS41 += not s41
print(f"(LM) identity check on the same data: max |<p^2+q^2> - 2c<u tau> - h| = {lm_err:.1e}")
print(f"(10) holds in {n10} samples; of these {n10_notLM} have c<u tau> > 0 (sign not automatic from (LM)), "
      f"{n10_notS41} fail the pointwise (S4.1) test; pointwise (S4.1) holds in {n_S41} samples")
