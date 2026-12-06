"""Referee check (X87 session 3): the lane's raw full-speed jet table full7.json against M23's engine lineage.

Independent of X87's exporter: rows from M23's engine.py/engine_p.py with the level-6 sources (session 1's
review/m23_laurent_compare.py setB), on the pole chart of session 2 (review/s2/m23_pole.py, PoleEngine) at r = -1.

At each seed every quantity is a random rational: nu, X1..X7, P1..P7 (all seven, unlike full_m23.py, which has
X4..X7 = P4..P7 = 0), all 25 stored profile constants (odd v-degree ones stored divided by J, as in the lane), with
the presentation quantities b20, b02, c30, pp, j2 independent (the raw table is unreduced).  The germ is
    x = J (1 + sum X_j h^j),   l = kappa'/(nu kappa) = J sum P_j h^j - x,   h = T^2 = kappa^-2,
torsion from the exact Riccati equation (M23's), and T_j := [h^j](z + h) read off M23's spin z = (tau - I2)/nu.
Every coefficient h^0..h^7 of the ten scaled rows is compared exactly, allowing a fixed phase 1 or J per row; the
lane's Ric rows must vanish at these T_j.

Usage: swarm/sw run X87 swarm/X87/review/s3/m23_raw.py [seeds...]  (full7.json from X87_POLE_SCRATCH or the lane)
"""
import json
import os
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, "swarm/X87/review/s2")
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, Ordering  # noqa: E402
from m23_pole import PoleEngine, ROWS  # noqa: E402
from m23_laurent_compare import LOWER, UPPER  # noqa: E402

ODD = {"b11", "c21", "c03", "e31", "e13", "g41", "g23", "g05"}


def main():
    seeds = [int(s) for s in sys.argv[1:]] or [11, 12, 13, 14]
    src = Path(os.environ.get("X87_POLE_SCRATCH", "swarm/X87/scratch")) / "full7.json"
    data = json.loads(src.read_text())
    names = data["names"]
    ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
    raw = {k: fmpq_mpoly(v, ctx) for k, v in data["raw"].items()}
    print("lane table", src, "entries", len(raw), flush=True)
    allok = True
    for seed in seeds:
        t0 = time.time()
        rnd = random.Random(seed)
        rat = lambda: fmpq(rnd.choice([-1, 1]) * rnd.randint(1, 50), rnd.randint(1, 13))
        nu = rat()
        X = {j: rat() for j in range(1, 8)}
        P = {j: rat() for j in range(1, 8)}
        stored = {c: rat() for c in LOWER + UPPER}
        fixed = {c: ((fmpq(0), v) if c in ODD else v) for c, v in stored.items()}   # physical = J * stored
        jetvals = {}
        for j in range(1, 8):
            jetvals["x%d" % (2 * j)] = (fmpq(0), X[j])
            jetvals["l%d" % (2 * j)] = (fmpq(0), P[j] - X[j])
        E = PoleEngine(fmpq(-1), nu, 14, 14, None, None, even=True, upper=True, fixed=fixed, jetvals=jetvals)
        E.setB()
        E.first_order()
        rows = {}
        for m in range(2, 6):
            c, ode = E.level(m)
            for j in range(2, m):
                rows["C%d%d" % (m, j)] = c[j]
            rows["Q%d" % m] = ode
        J = E.g["J"]
        z = E.red((E.tau - E.g["I2"]) * E.nui)
        assert all(E.power(z, e).is_zero() for e in (0, 1, 2, 3, 4)), "z not O(h)"
        T = {j: E.power(z, -2 * j) + (1 if j == 1 else 0) for j in range(1, 8)}
        val = {"h": fmpq(0), "nu": nu, "ni": 1 / nu, "J": fmpq(0), "u": fmpq(0), "v": fmpq(0), "F": fmpq(0),
               "Fp": fmpq(0), "pp4": fmpq(0)}
        val.update(stored)
        val["d"] = 2 * stored["j2"] / nu   # d = 2 j2/nu appears only in the presentation, not in raw rows
        for j in range(1, 8):
            val["X%d" % j], val["P%d" % j] = X[j], P[j]
        # T_j as elements of Q(J): they must be rational (real structure of the chart)
        for j, t in T.items():
            d = t.to_dict()
            assert all(m[E.idx["J"]] == 0 and all(e == 0 for i, e in enumerate(m) if i != E.idx["J"]) for m in d), t
            val["T%d" % j] = d[next(iter(d))] if d else fmpq(0)
        img = [ctx.constant(val[s]) for s in names]
        ok_seed = True
        # Ric rows
        for j in range(8):
            key = "Ric_h%d" % j
            if key in raw:
                v = raw[key].compose(*img)
                if not v.is_zero():
                    ok_seed = False
                    print("  Ric_h%d nonzero: %s" % (j, v), flush=True)
        for m in range(2, 6):
            for nm in ROWS[m]:
                phases = ["1", "J"]
                for j in range(8):
                    actual = E.power(rows[nm], 2 * m - 2 * j)
                    st = raw.get("%s_h%d" % (nm, j))
                    s = fmpq(0) if st is None else st.compose(*img)
                    s = s.to_dict()[next(iter(s.to_dict()))] if (st is not None and not s.is_zero()) else fmpq(0)
                    keep = []
                    for ph in phases:
                        expect = E.ctx.constant(s) * (J if ph == "J" else 1)
                        if E.red0(actual - expect).is_zero():
                            keep.append(ph)
                    phases = keep
                    if not phases:
                        print("  MISMATCH %s_h%d: M23 %s, lane %s" % (nm, j, actual, s), flush=True)
                        break
                ok_seed &= len(phases) >= 1
                print("  seed %d %s: 8 coefficients h^0..h^7 %s, phase %s" % (seed, nm,
                      "MATCH" if phases else "DIFFER", phases), flush=True)
        allok &= ok_seed
        print("seed %d nu=%s: %s, %.0fs" % (seed, nu, "ALL MATCH" if ok_seed else "MISMATCH", time.time() - t0),
              flush=True)
    print("M23_RAW_TABLE_MATCH" if allok else "M23_RAW_TABLE_MISMATCH")


if __name__ == "__main__":
    main()
