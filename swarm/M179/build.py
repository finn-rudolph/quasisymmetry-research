"""M179: fast-pole table from M23's recurrence, independent of X87's pullback, signed rows and pivot code.

Steps (see NOTES.md):
 1. general M23 rows (m23rows.py; loaded from scratch/m23rows.json if present);
 2. signed rows C32r, C32i by the ring map of signed.py;
 3. pivots in X87's order Ric_j -> X_j, Q2_j -> L_j, C32r_j -> Z_j (unit-monomial coefficients only);
 4. table [t^j](t^w R), 0 <= j <= 7, for Q2, C32, Q3, C42, C43, Q4, C32r, C32i in X87's normalization;
 5. exact comparison with X87's scratch/fast_7_4.json (sha256 c9035484...).

Run from the repository root:  swarm/M179/run.sh swarm/M179/build.py [--rows Q2,C32,...]
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, "swarm/M23")
from flint import fmpq_mpoly_ctx, Ordering, fmpq  # noqa: E402
from chart import Chart, FastState, m23_jets, pullback  # noqa: E402
import signed  # noqa: E402

SCR = Path("swarm/M179/scratch")
X87 = Path("swarm/X87/scratch/fast_7_4.json")
X87_SHA = "c90354847b3f2e26fcda23d8f5ef6425c8c807e17c19a374f2b94f5c0e473a1f"
W87 = {"Q2": 4, "C32": 8, "Q3": 9, "C42": 13, "C43": 12, "Q4": 14, "C32r": 7, "C32i": 8}
T0 = time.time()


def log(*a):
    print("[%5.0fs]" % (time.time() - T0), *a, flush=True)


def load_rows(levels, spec=None):
    from m23rows import General, build
    if spec:
        return build(levels, spec)
    path = SCR / "m23rows.json"
    E = General(pmax=10)
    if path.is_file() and max(levels) == 4:
        data = json.loads(path.read_text())
        assert data["names"] == E.names
        rows = {k: fmpq_mpoly_ctx.get(E.names).from_str(v) for k, v in data["rows"].items()}
        log("rows loaded", {k: len(v) for k, v in rows.items()},
            "sha256", hashlib.sha256(path.read_bytes()).hexdigest()[:16])
        return E, rows
    E, rows = build(levels)
    return E, rows


def weight_top(poly, weights):
    sh, names = poly.ctx.shift, poly.ctx.names
    ws = [(sh[i], weights[n]) for i, n in enumerate(names) if n in weights]
    return max(sum(((k >> s) & 0xFFFF) * w for s, w in ws) for k in poly.d)


class Pivots:
    def __init__(self, ch):
        self.ch = ch
        self.val = {}
        self.pivots, self.constraints, self.log = [], {}, []

    def image(self, p):
        if not self.val or not p:
            return p
        ch = self.ch
        dg = p.degrees()
        if not any(dg[ch.idx[n]] > 0 for n in self.val):
            return p
        imgs = [self.val.get(n, gen) for n, gen in zip(ch.names, ch.ctx.gens())]
        return ch.red(p.compose(*imgs))

    def unit_inverse(self, a):
        ch = self.ch
        if len(a) != 1:
            return None
        (key, c), = a.d.items()
        ex = dict(zip(ch.names, ch.ctx.unpack(key)))
        if any(e for n, e in ex.items() if n not in ("J", "nu", "ni")):
            return None
        g = ch.g
        inv = (-g["J"]) ** ex["J"] * g["nu"] ** ex["ni"] * g["ni"] ** ex["nu"] * (1 / fmpq(1) if False else 1)
        return ch.red(inv * fmpq(1) / c)

    def impose(self, label, p, var):
        ch = self.ch
        p = self.image(p)
        if not p:
            self.log.append((label, var, "zero"))
            return "zero"
        i = ch.idx[var]
        if p.degrees()[i] == 1:
            a = p.coefficient_of(i, 1)
            inv = self.unit_inverse(a)
            if inv is not None:
                v = ch.red(-(p - a * ch.g[var]) * inv)
                assert v.degrees()[i] <= 0
                imgs = [v if n == var else gen for n, gen in zip(ch.names, ch.ctx.gens())]
                self.val = {n: (ch.red(w.compose(*imgs)) if w.degrees()[i] > 0 else w) for n, w in self.val.items()}
                self.val[var] = v
                self.pivots.append((label, var))
                self.log.append((label, var, "pivot coefficient " + str(a)))
                return "pivot"
        self.constraints[label] = p
        self.log.append((label, var, "constraint, %d terms" % len(p)))
        return "constraint"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", default="Q2,C32,Q3,C42,C43,Q4")
    ap.add_argument("--depth", type=int, default=7)
    ap.add_argument("--tag", default="table")
    ap.add_argument("--modp", type=int, default=0, help="work mod this prime with random profile constants")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--keep", default="", help="profile constants kept symbolic in mod-p runs (comma list)")
    o = ap.parse_args()
    want = o.rows.split(",")
    import chart
    import flint
    import random
    if o.modp:
        flint.set_modulus(o.modp)
        rnd = random.Random(o.seed)
        keep = set(filter(None, o.keep.split(",")))
        vals = {c: rnd.randrange(1, o.modp) for c in chart.PROF}
        chart.SPEC.update({c: v for c, v in vals.items() if c not in keep})
        log("mod", o.modp, "seed", o.seed, "random profile constants; J, nu, the jets and", sorted(keep),
            "stay symbolic")
    spec = chart.spec
    E, rows = load_rows(sorted({2, 3} | {int(n[1]) for n in want}), dict(chart.SPEC) or None)
    mw = {"k0": 1, "L": -1, "k1": 2}
    for j in range(E.kmax + 1):
        mw[f"P{j}"], mw[f"T{j}"] = j + 1, j
    tops = {n: weight_top(rows[n], mw) for n in rows}
    log("formal weights (M23 jets)", tops)

    # signed rows
    S, num, Q2s, info = signed.build(E, rows["Q2"], rows["C32"])
    log("signed construction", info)
    sw = {"k": 1, "ki": -1, "s": 0, "Js": 0}
    for j in range(7):
        sw[f"R{j}"] = j + 1
    for j in range(6):
        sw[f"F{j}"] = j + 2
    top_signed = weight_top(num, sw)
    log("formal weight of R^m C32red (signed jets)", top_signed)

    margin = max([tops[n] - W87[n] for n in want] + [top_signed - 7, top_signed - 8, 0])
    D = o.depth + margin
    log("series depth", D)
    ch = Chart(D)
    st = FastState(ch)
    scal = {"nu": "nu", "nui": "ni"}
    scal.update({c: c for c in E.cnames})
    sscal = {"nu": "nu", "ni": "ni", "Js": "Js"}
    sscal.update({c: c for c in E.cnames})

    def split_signed(ser):
        iJ = ch.idx["Js"]
        re = [ch.red(c.coefficient_of(iJ, 0)) for c in ser]
        im = [ch.red(c.coefficient_of(iJ, 1)) for c in ser]
        assert all(c.degrees()[iJ] <= 1 for c in ser)
        return re, im

    def normalized(Wtop, ser, w87, name):
        """[t^j](t^{w87} R) for j <= depth from t^{Wtop} R; checks the extra low orders vanish."""
        gap = Wtop - w87
        low = [j for j in range(max(gap, 0)) if ser[j]]
        out = {}
        for j in range(o.depth + 1):
            m = j + gap
            out[j] = ser[m] if 0 <= m <= D else ch.zero
        return out, low

    # ---------------- phase 1: pivots with symbolic jets
    jets = m23_jets(ch, st, E.kmax)
    _, q2ser, _ = pullback(ch, rows["Q2"], jets, scal)
    sj = signed.jets(ch, st)
    Wn, numser, _ = pullback(ch, num, sj, sscal)
    re, im = split_signed(numser)
    q2n, low = normalized(tops["Q2"], q2ser, W87["Q2"], "Q2")
    assert not low
    Wre = Wn
    crn, lowr = normalized(Wn, re, W87["C32r"], "C32r")
    log("C32r: orders below X87 weight nonzero:", lowr)
    ric = st.ric()
    log("phase-1 series built; Q2 terms by order", [len(c) for c in q2ser], "re", [len(c) for c in re])

    # K identity: Q2 at t^2 after Riccati only (X1, X2)
    pv0 = Pivots(ch)
    pv0.impose("Ric1", ric[1], "X1")
    pv0.impose("Ric2", ric[2], "X2")
    q2_2 = pv0.image(q2n[2])
    g = ch.g
    X, L1, K = g["X0"], g["L1"], g["K"]
    rel = (8 - 4 * X * X) * K - 12 * g["b11"] * X + 12 * g["b20"] - 4 * L1 * L1 - 18 * L1 * X + 6 * g["pp"] - 12 * X * X - 1
    relK = rel.compose(*[ch.red(g["b02"] - 2 * g["b20"] - g["pp"] / 2) if n == "K" else gen
                         for n, gen in zip(ch.names, ch.ctx.gens())])
    diffK = ch.red(-6 * g["ni"] ** 2 * q2_2 - spec(relK))
    log("K identity after Ric1, Ric2 only:", "HOLDS" if not diffK else "FAILS: " + str(diffK))
    log("Q2 at t^0, t^1 (after Ric1):", str(pv0.image(q2n[0])), "|", str(pv0.image(q2n[1])))

    pv = Pivots(ch)
    for j in range(1, D + 1):
        # jets of index > depth only enter through the formal-weight margin; solve them when the row is available
        pv.impose(f"Ric{j}", ric[j], f"X{j}")
        m = j + tops["Q2"] - W87["Q2"]
        if m <= D:
            pv.impose(f"Q2_{j}", q2ser[m], f"L{j}")
        m = j + Wn - W87["C32r"]
        if m <= D:
            pv.impose(f"realC_{j}", re[m], f"Z{j}")
        log("order", j, [e for e in pv.log if e[0].endswith(str(j))][-3:])
    pv.constraints = {k: q for k, v in pv.constraints.items() if (q := pv.image(v))}
    log("constraints", {k: len(v) for k, v in pv.constraints.items()})

    # ---------------- phase 2: state with solved jets, all rows
    sub = lambda p: pv.image(p)  # noqa: E731
    st2 = FastState(ch)
    st2.x = [sub(c) for c in st.x]
    st2.ell = [sub(c) for c in st.ell]
    st2.z = [sub(c) for c in st.z]
    jets2 = m23_jets(ch, st2, E.kmax)
    table = {}
    for n in want:
        _, ser, _ = pullback(ch, rows[n], jets2, scal)
        nr, low = normalized(tops[n], ser, W87[n], n)
        table[n] = nr
        log(n, "weight", tops[n], "X87", W87[n], "low nonzero", low, "terms", [len(nr[j]) for j in range(o.depth + 1)])
    sj2 = signed.jets(ch, st2)
    Wn2, numser2, _ = pullback(ch, num, sj2, sscal)
    re2, im2 = split_signed(numser2)
    for n, ser in (("C32r", re2), ("C32i", im2)):
        nr, low = normalized(Wn2, ser, W87[n], n)
        table[n] = nr
        log(n, "formal weight", Wn2, "X87", W87[n], "low nonzero", low, "terms", [len(nr[j]) for j in range(o.depth + 1)])

    used = set()
    for r in list(table.values()):
        for c in r.values():
            if c:
                used |= {n for n, e in zip(ch.names, c.degrees()) if e > 0}
    for c in pv.constraints.values():
        used |= {n for n, e in zip(ch.names, c.degrees()) if e > 0}
    log("variables in table and constraints:", sorted(used))

    # ---------------- compare with X87
    raw = X87.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == X87_SHA
    x87 = json.loads(raw)
    xctx = fmpq_mpoly_ctx.get(x87["names"])
    absent = [i for i, n in enumerate(x87["names"]) if n not in ch.g]
    log("X87 names absent from this chart (must not occur):", [x87["names"][i] for i in absent])
    conv_imgs = [ch.g.get(n, ch.zero) if n != "L0" else ch.red(ch.g["J"] * ch.g["ni"] / 2) for n in x87["names"]]

    def conv(s):
        p = xctx.from_str(s)
        dg = p.degrees()
        assert all(dg[i] <= 0 for i in absent), "X87 entry uses a variable absent here"
        return ch.red(spec(p.compose(*conv_imgs, ctx=ch.ctx)))
    report = {"rows": {}, "constraints": {}, "solved": {}}
    allok = True
    for n in table:
        for j in range(min(o.depth, 7) + 1):     # X87's table stops at order 7
            theirs = conv(x87["rows"].get(n, {}).get(str(j), "0"))
            mine = table[n][j]
            ok = (mine == theirs)
            allok &= ok
            report["rows"][f"{n}[{j}]"] = (len(mine), "agree" if ok else "DIFFER")
    for k in set(x87["constraints"]) | set(pv.constraints):
        theirs = conv(x87["constraints"].get(k, "0"))
        mine = pv.constraints.get(k, ch.zero)
        ok = mine == theirs
        allok &= ok
        report["constraints"][k] = (len(mine), "agree" if ok else "DIFFER")
    for k, s in x87["solved"].items():
        if k == "L0" or int(k[1:]) > 7:
            continue
        mine = pv.val.get(k)
        ok = mine is not None and mine == conv(s)
        allok &= ok
        report["solved"][k] = "agree" if ok else "DIFFER"
    log("pivots", pv.pivots)
    log("X87 pivots", x87["pivots"])
    for sec, d in report.items():
        log(sec, d)
    out = {"depth": o.depth, "names": ch.names, "pivots": pv.pivots, "log": pv.log,
           "solved": {k: str(v) for k, v in pv.val.items()},
           "constraints": {k: str(v) for k, v in pv.constraints.items()},
           "rows": {n: {str(j): str(c) for j, c in r.items() if c} for n, r in table.items()},
           "K_identity": "holds" if not diffK else str(diffK), "signed": info}
    SCR.mkdir(exist_ok=True)
    path = SCR / f"{o.tag}.json"
    path.write_text(json.dumps(out, sort_keys=True, separators=(",", ":")))
    log("sha256", hashlib.sha256(path.read_bytes()).hexdigest(), path.name)
    log("ALL_AGREE_WITH_X87" if allok else "DISAGREEMENT_WITH_X87")


if __name__ == "__main__":
    main()
