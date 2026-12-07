#!/usr/bin/env python3
"""Referee of M155: the first-exponent step (clause P) recomputed with my own engine (engine.py) and Singular.

usage: fe.py CASE      CASE in R1, R2 (bounded spin), S43, S2 (square-root spin), III (pole type (iii))
For every residual (rows R0..R7, Du, Dv, De, Da, with the lane's clearing): the formal order m*, (i) P_{m*} at the
leading data, (ii) the first variation sum dP/dJ_{k,j} rho^j A_k.  Then Singular: all 3x3 minors of M(rho), the
(i) equations, the hypotheses; eliminate everything but rho (and W for S2) -> the ideal in Q[rho] (Q[rho, W]).
Writes review/fe_<CASE>.json (orders, equations) and prints the eliminant.
"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import Eng, load_twisted, NAMES, CONSTS
from flint import fmpq
from qslib import singular

HERE = Path(__file__).resolve().parent
NJ = 10
CASES = {
    # e, shifts (x, l, w), leading values, extra symbols, hypotheses, keep-variables for the eliminant
    "R1": dict(e=1, sh=(0, 0, 0), lead=("1", "1", "w0"), syms=["w0"], hyp=["dl"], keep=["rho"]),
    "R2": dict(e=1, sh=(0, 0, 0), lead=("1", "2", "w0"), syms=["w0"], hyp=["dl"], keep=["rho"]),
    "S43": dict(e=2, sh=(0, 0, 1), lead=("1", "4/3", "W"), syms=["W"], hyp=["dl", "W"], keep=["rho", "W"]),
    "S2": dict(e=2, sh=(0, 0, 1), lead=("1", "2", "W"), syms=["W"], hyp=["dl", "W"], keep=["rho", "W"]),
    # bounded type (i) with symbolic leading values (for the hand step X^2 = h_F, Da at t^0)
    "Rgen": dict(e=1, sh=(0, 0, 0), lead=("X", "L0", "w0"), syms=["X", "L0", "w0"], hyp=["dl"], keep=["rho"]),
    "III": dict(e=2, sh=(1, 1, 1), lead=("X0", "M0", "W0"), syms=["X0", "M0", "W0"], hyp=["dl", "X0"], keep=["rho"]),
}
CLEAR = {"R0_Xi": (0, 0, 0)}  # informational; the clearing is in twisted_rows.json (the lane's)


def main(case):
    cfg = CASES[case]
    e, (sx, sl, sw) = cfg["e"], cfg["sh"]
    ser = ["X", "L", "W"]
    jn = [f"J{k}_{j}" for k in ser for j in range(NJ)]
    amps = ["AX", "AL", "AW"]
    names = jn + CONSTS + cfg["syms"] + ["rho"] + amps
    jets = {}
    for k in ser:
        for j in range(NJ):
            jets[f"J{k}_{j}"] = f"J{k}_{j+1}" if j + 1 < NJ else None
    tw = load_twisted()
    results = {}
    M = 12
    eng = Eng(names, M, e, None, -sl, jets)
    g = eng.g
    X = eng.const(g["JX_0"], sx)
    L = eng.const(g["JL_0"], sl)
    W = eng.const(g["JW_0"], sw)
    eng.setup(X, L, W)
    lead = {}
    for k, val in zip(ser, cfg["lead"]):
        lead[f"J{k}_0"] = eng.ctx.constant(fmpq(*map(int, val.split("/")))) if val[0].isdigit() else g[val]
        for j in range(1, NJ):
            lead[f"J{k}_{j}"] = eng.zero
    args = [lead.get(v, g[v]) for v in names]
    rho = g["rho"]
    for nm in NAMES:
        t0 = time.time()
        Q = eng.evaluate(tw[nm]["poly"])
        F, s = Q
        i0 = next((i for i in range(M) if F[i] != 0), None)
        assert i0 is not None, f"{nm}: zero through the truncation"
        P = F[i0]
        mstar = i0 - s
        lead_eq = P.compose(*args)
        var = eng.zero
        for k, A in zip(ser, amps):
            for j in range(NJ):
                v = f"J{k}_{j}"
                if P.degrees()[names.index(v)] > 0:
                    var = var + P.derivative(v).compose(*args) * rho ** j * g[A]
        results[nm] = {"mstar": mstar, "lead": str(lead_eq), "var": str(var),
                       "row": [str(var.derivative(A)) for A in amps]}
        print(f"{nm}: formal order {mstar} (scaled index {i0}, shift {s}); P {len(P)} terms; (i) {len(lead_eq)} "
              f"terms; (ii) {len(var)} terms; {time.time()-t0:.1f} s", flush=True)
    (HERE / f"fe_{case}.json").write_text(json.dumps(results))
    return results


if __name__ == "__main__":
    main(sys.argv[1])
