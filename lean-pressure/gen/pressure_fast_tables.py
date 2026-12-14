"""M209 (fast route for the input rows of companion 19). Literal checkpoints of the fast row-3 check.

A producer only: Lean recomputes the checkpoints from the frozen recursion (`QS/Lib/PressureFastTC.lean`,
`decide +kernel`) and compares them by `eqvO`, `eqvT` (up to scale and the guards); nothing here is trusted.
`w3` is the table of `W` of `beforeFree d 3` (M205's mirror `WO`, exactly as Lean's `fastW3`).

The fast route (`QS/Lib/PressureFastKey.lean`) reads single coefficients of the terminal polynomial:
`[terminal]_{i,j} = ((i+1) [Pv]_{i+1,j} - (j+1) [Pu]_{i,j+1}) / (m+1)`. The checkpoint `tc3` is the coefficient
`u v` of the terminal polynomial of `beforeFree d 3` (the input of the free term of `advance d 3`), as Lean's
`termAtO 3 1 1` forms it: scale `4 N_u N_v`, polynomial `2 N_u [Pv]_{2,1} - 2 N_v [Pu]_{1,2}`, reduced modulo the
guards and divided by the gcd. It is computed with M205's exact mirror of the table operations
(`pressure_input_tables.py`, imported unchanged).

Controls (`--check`): the coefficient `u v` of the terminal polynomial of the shape of degree 3 is zero (the free
term solves it); the coefficients `v^2`, `u^2` of the terminal polynomial of row 3, formed from single coefficients
as Lean does, match M190's jets `jet_C32_0 = 24 [v^2]`, `jet_Q3_0 = 24 nu [u^2]`, and so does the degree-2 row
`jet_Q2_0 = 3 nu [u]` (the keyed Q2 check of `PressureFastQ2`); a corrupted input (`I2 -> 2 I2`) breaks all
three; a corrupted checkpoint (one coefficient changed by one) is not equivalent to the true one.

Run from the repository root:

    swarm/sw run M209 lean-pressure/gen/pressure_fast_tables.py [--check] [--emit]

`--emit` writes `lean-pressure/QS/Data/PressureFastRow3Data.lean`.
"""
import hashlib
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pressure_input_tables as t  # noqa: E402  (M205's mirror, unchanged)

ROOT, LP = t.ROOT, t.LP


def entry(tab, key):
    N, T = tab
    return N, T.get(key, {})


def term_at(m, i, j, pu, pv):
    """Lean's `termAtO m i j pu pv` on (scale, polynomial) pairs, then the guards and the gcd."""
    (N1, P1), (N2, P2) = pu, pv
    N = (m + 1) * N1 * N2
    P = t.pred(t.padd(t.pscale(P2, (i + 1) * N1), t.pscale(P1, (j + 1) * N2), -1))
    g = N
    for c in P.values():
        g = math.gcd(g, c)
    return N // g, {mm: c // g for mm, c in P.items()}


def equiv(a, b):
    """Lean's `eqvO` on constant tables: `N_b a - N_a b` reduces to zero."""
    (Na, Pa), (Nb, Pb) = a, b
    return Na != 0 and t.pred(t.padd(t.pscale(Pa, Nb), t.pscale(Pb, Na), -1)) == {}


def jet_ok(c_entry, jet_poly, c, iv):
    """`N * jet == c * mono(iv) * P` modulo the guards (Lean's `finalCheck` on a constant table)."""
    N, P = c_entry
    lhs = t.pred(t.pscale(jet_poly, N))
    rhs = t.pred(t.pmul(t.pscale(P, c), {iv: 1}))
    return t.padd(lhs, rhs, -1) == {}


def fast(scale_I2=1):
    st = t.stages(scale_I2)
    P = t.PIns(scale_I2)
    I2, I3 = t.Ins(2, P), t.Ins(3, P)
    tc = term_at(3, 1, 1, entry(st["PU3"], (1, 2)), entry(st["PV3"], (2, 1)))
    c32 = term_at(3, 0, 2, entry(st["PUX"], (0, 3)), entry(st["PVX"], (1, 2)))
    q3 = term_at(3, 2, 0, entry(st["PUX"], (2, 1)), entry(st["PVX"], (3, 0)))
    tcx = term_at(3, 1, 1, entry(st["PUX"], (1, 2)), entry(st["PVX"], (2, 1)))
    X2b = t.shapeO(2, I2, 2)
    W2 = t.WO(2, I2, X2b)
    q2 = term_at(2, 1, 0, entry(t.PuOf(2, I2, W2, X2b), (1, 1)), entry(t.PvOf(2, I2, W2, X2b), (2, 0)))
    w3 = t.WO(3, I3, st["BF3"])
    return dict(tc=tc, c32=c32, q3=q3, tcx=tcx, q2=q2, w3=w3, st=st)


def check():
    jets = {s: t.jet(s) for s in ("Q2", "C32", "Q3")}
    ok = True
    for label, scale in (("pilot", 1), ("corrupted I2 -> 2 I2", 2)):
        f = fast(scale)
        res = [jet_ok(f["q2"], jets["Q2"], 3, 256 ** 2), jet_ok(f["c32"], jets["C32"], 24, 0),
               jet_ok(f["q3"], jets["Q3"], 24, 256 ** 2)]
        print(label, "Q2, C32, Q3 from single coefficients:", res, "| [uv] of terminal(shape 3) is zero:",
              f["tcx"][1] == {}, "| tc3 terms:", len(f["tc"][1]), "scale", f["tc"][0], flush=True)
        if label == "pilot":
            ok &= all(res) and f["tcx"][1] == {}
            bad = (f["tc"][0], dict(f["tc"][1]))
            m0 = min(bad[1])
            bad[1][m0] += 1
            ctl = equiv(f["tc"], bad)
            print("corrupted checkpoint equivalent (must be False):", ctl)
            ok &= not ctl
        else:
            ok &= not any(res)
    return ok


def emit():
    f = fast()
    me = Path(__file__).resolve()
    srcs = [me, LP / "gen/pressure_input_tables.py"] + \
        [LP / f"QS/Lib/PressureInput{s}.lean" for s in ("Table", "Sources", "Shape", "Pilot")] + \
        [LP / "QS/Lib/PressureFastKey.lean", LP / "QS/Data/RowLiftBase.lean"]
    sha = "\n".join(f"{p.relative_to(ROOT)} {hashlib.sha256(p.read_bytes()).hexdigest()}" for p in srcs)
    out = ["module\n", "public import QS.Lib.CertPoly\n",
           "/-! M209. Literal checkpoints of the fast row-3 check, pilot instance, table degree 3: `tc3`, the\n"
           "coefficient `u v` of the terminal polynomial of `beforeFree d 3` (a constant table, key `(0, 0)`), the\n"
           "input of the free term; `w3N`, `w3L`, `w3T`, the table of `W` of `beforeFree d 3`.\n"
           "Lean recomputes both (`QS/Lib/PressureFastTC.lean`) and compares; nothing here is trusted.\n"
           "Generated by `lean-pressure/gen/pressure_fast_tables.py --emit`; do not edit. Source SHA-256:\n"
           + sha + " -/\n",
           "@[expose] public section\n", "namespace QS.PressureInput.Data\n", "noncomputable section\n",
           "open QS.Cert\n"]
    N, P = f["tc"]
    t.emit_tab("tc3", (N, {(0, 0): P}), out)
    for comp, c in zip("NLT", f["w3"]):
        t.emit_tab(f"w3{comp}", c, out)
    out += ["end\n", "end QS.PressureInput.Data\n"]
    path = LP / "QS/Data/PressureFastRow3Data.lean"
    path.write_text("\n".join(out))
    print("wrote", path.relative_to(ROOT), path.stat().st_size, "bytes, sha256",
          hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    if "--check" in sys.argv:
        good = check()
        print("CHECK", "PASS" if good else "FAIL")
        if not good:
            raise SystemExit(1)
    if "--emit" in sys.argv:
        emit()
