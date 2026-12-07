"""Generator (M152): the certificate of [c398917b], h_F != 0 part, X75 alternative 2 = X73 pole type (ii), in the
canonical chart.  Series: gen/curve_series.py (chart-form rows).  Elimination: unit pivots (as X75's triangular.py),
the hypothesis h_F != 0, dilation x0 = 1, then Singular `lift` for the last unit identity.

Run: SW_TIMEOUT=1800 swarm/sw run M152 swarm/M152/gen/curve_ii.py N [--explore]
Writes cert/curve_ii_alt2.json and cert/curve_ii_alt2.cof.json.
"""
import json
import hashlib
import pickle
import sys
import time
from pathlib import Path

from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import curve_series as cs  # noqa: E402
from qslib import singular  # noqa: E402

ROOT = cs.ROOT
SCR = ROOT / "scratch" / "M152"
SCR.mkdir(parents=True, exist_ok=True)


def load(N):
    f = SCR / f"curve_ii_eqs_{N}.pkl"
    extra = ("idl", "ihF", "ix0", "iW0", "L1", "L2", "B") + tuple(f"W{j}" for j in range(N + 1))
    ctx, names = cs.ring(N, extra=extra)
    if f.exists():
        raw = pickle.loads(f.read_bytes())
    else:
        eqs, ctx0, names0, vals = cs.equations(N)
        raw = {k: {ex: (int(c.p), int(c.q)) for ex, c in v.to_dict().items()} for k, v in eqs.items()}
        f.write_bytes(pickle.dumps(raw))
    n0 = len(names) - len(extra)
    pad = (0,) * len(extra)
    eqs = {k: ctx.from_dict({tuple(ex) + pad: fmpq(*c) for ex, c in d.items()}) for k, d in raw.items()}
    assert all(len(next(iter(d), ())) == n0 for d in raw.values() if d)
    return eqs, ctx, names


def priority(name):
    if name[0] in "vwx" and name[1:].isdigit():
        j = int(name[1:])
        return 40 + j if j >= 2 else 10
    if name in ("hFFFF", "hFFF", "mFFF", "mFFG", "mFGG", "mGGG"):
        return 29
    if name in ("lFF", "lFG", "lGG"):
        return 18
    if name in ("hF", "hFF"):
        return 15
    return 0


class Elim:
    def __init__(self, eqs, ctx, names, nonzero, frozen):
        self.eqs = {k: v for k, v in eqs.items() if v != 0}
        self.ctx, self.names = ctx, names
        self.G = dict(zip(names, ctx.gens()))
        self.nonzero = dict(nonzero)    # name -> (poly, inverse var)
        self.frozen = set(frozen)
        self.steps = []

    def subst(self, f, j, expr):
        if f.degrees()[j] == 0:
            return f
        args = [expr if i == j else g for i, g in enumerate(self.ctx.gens())]
        return f.compose(*args)

    def units(self):
        return {n for n, (h, iv) in self.nonzero.items() if n in self.G and h == self.G[n]}

    def unit_slope(self, slope, units):
        """slope = c * m with c a nonzero rational and m a monomial in unit variables: return (c, m) else None."""
        if len(slope) != 1:
            return None
        (ex, c), = slope.to_dict().items()
        if any(e and self.names[i] not in units for i, e in enumerate(ex)):
            return None
        return fmpq(c), self.ctx.from_dict({tuple(ex): 1})

    def strip(self, f, units):
        if f == 0:
            return f
        ds = f.degrees()
        idx = [i for i, n in enumerate(self.names) if n in units and ds[i]]
        if not idx:
            return f
        mins = {i: min(ex[i] for ex in f.monoms()) for i in idx}
        if not any(mins.values()):
            return f
        m = self.ctx.from_dict({tuple(mins.get(i, 0) for i in range(len(self.names))): 1})
        q, r = divmod(f, m)
        assert r == 0
        return q

    def transform(self, f, j, rest_over_c, m):
        """m^d f(var_j = -rest/(c m)), d = deg_j f; rest_over_c = rest/c."""
        d = f.degrees()[j]
        if d == 0:
            return f
        groups = {}
        for ex, c in f.to_dict().items():
            ex = list(ex)
            i = ex[j]
            ex[j] = 0
            groups.setdefault(i, {})[tuple(ex)] = c
        neg = -rest_over_c
        out = self.ctx.constant(0)
        for i in range(d, -1, -1):
            out = out * neg
            if i in groups:
                out = out + self.ctx.from_dict(groups[i]) * m ** (d - i)
        return out

    def define(self, var, expr, unit=None):
        """new equation unit*var - expr with var fresh (sound: var := expr/unit)."""
        j = self.names.index(var)
        assert all(f.degrees()[j] == 0 for f in self.eqs.values())
        m = self.G[unit] if unit else self.ctx.constant(1)
        st = {"op": "define", "var": var, "expr": str(expr)}
        if unit:
            st["unit"] = unit
        self.steps.append(st)
        self.eqs[f"def:{var}"] = m * self.G[var] - expr

    def pivot_on(self, k, var, strip=False):
        units = self.units()
        j = self.names.index(var)
        p = self.eqs[k]
        us = self.unit_slope(p.derivative(j), units)
        assert p.degrees()[j] == 1 and us is not None, (k, var)
        c, m = us
        p = self.eqs.pop(k)
        rest = p - self.G[var] * c * m
        st = {"op": "pivot", "eq": k, "var": var}
        if m != 1:
            st["unit"] = str(m)
        if strip:
            st["strip_units"] = True
        self.steps.append(st)
        roc = rest * (fmpq(1) / c)
        new = {}
        for n, f in self.eqs.items():
            g = self.transform(f, j, roc, m)
            if strip:
                g = self.strip(g, units)
            if g != 0:
                new[n] = g
        self.eqs = new
        self.nonzero = {n: (self.transform(h, j, roc, m), iv) for n, (h, iv) in self.nonzero.items()}

    def pivots(self, verbose=True, allow_units=False, strip=False):
        while True:
            best = None
            units = self.units() if allow_units else set()
            for k, p in self.eqs.items():
                if p.is_constant():
                    raise RuntimeError(f"constant equation {k}: {p}")
                for j, dg in enumerate(p.degrees()):
                    if dg != 1 or self.names[j] in self.frozen:
                        continue
                    us = self.unit_slope(p.derivative(j), units)
                    if us is not None:
                        key = (us[1] == 1, priority(self.names[j]), -len(p), k, -j)
                        if best is None or key > best[0]:
                            best = (key, k, j, us)
            if best is None:
                return
            _, k, j, (c, m) = best
            p = self.eqs.pop(k)
            var = self.G[self.names[j]]
            rest = p - var * c * m
            st = {"op": "pivot", "eq": k, "var": self.names[j]}
            if m != 1:
                st["unit"] = str(m)
            if strip:
                st["strip_units"] = True
            self.steps.append(st)
            if verbose:
                print(f"  pivot {k} -> {self.names[j]} ({len(rest)} terms{', unit ' + str(m) if m != 1 else ''})",
                      flush=True)
            roc = rest * (fmpq(1) / c)
            new = {}
            for n, f in self.eqs.items():
                g = self.transform(f, j, roc, m)
                if strip:
                    g = self.strip(g, units)
                if g != 0:
                    new[n] = g
            self.eqs = new
            self.nonzero = {n: (self.transform(h, j, roc, m), iv) for n, (h, iv) in self.nonzero.items()}

    def drop_zero(self):
        self.steps.append({"op": "drop_zero"})

    def sizes(self):
        return sorted(((len(f), n) for n, f in self.eqs.items()))


def poly_text(f, names):
    return singular.poly(f, names)


def lift(label, gens, names, timeout=900):
    """Singular lift of 1 in the ideal of gens (dict name -> poly); returns {name: cofactor text}."""
    used = [v for v in names if any(f.degrees()[names.index(v)] for f in gens.values())]
    keys = list(gens)
    script = singular.ring(0, used) + "\noption(redSB);\nideal I = " + ",\n".join(
        singular.poly(gens[k], names).replace(" ", "") for k in keys) + ";\n"
    script += "ideal target=1; matrix A=lift(I,target); matrix product=matrix(I)*A;\n"
    script += singular.emit("unit", "product[1,1]==1")
    for i in range(len(keys)):
        script += singular.emit(f"c{i}", f"A[{i+1},1]") + "\n"
    t0 = time.time()
    res = singular.run(script, timeout=timeout, max_rss_gb=3)
    if not res.ok:
        raise RuntimeError(f"{label}: {res.summary()} {res.error_lines[:3]}")
    assert res.values["unit"] == "1", label
    cof = {k: res.values[f"c{i}"] for i, k in enumerate(keys) if res.values[f"c{i}"] != "0"}
    print(f"  {label}: lift OK in {time.time()-t0:.1f} s, {sum(len(c) for c in cof.values())} bytes", flush=True)
    return cof


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    explore = "--explore" in sys.argv
    t0 = time.time()
    eqs, ctx, names = load(N)
    G = dict(zip(names, ctx.gens()))
    print(f"{len(eqs)} coefficient equations at N={N} ({time.time()-t0:.1f} s)", flush=True)
    leading = {"R1_W12[-4]": -60 * G["v1"], "Da[0]": G["x0"] ** 2 + G["x1"] - G["hF"]}
    for k, v in leading.items():
        assert eqs[k] == v, (k, eqs[k])
    EXTRA = {"idl", "ihF", "ix0", "iW0", "L1", "L2", "B"} | {f"W{j}" for j in range(N + 1)}
    E = Elim(eqs, ctx, names, {"dl": (G["dl"], "idl"), "hF": (G["hF"], "ihF")}, frozen={"x0", "dl"} | EXTRA)
    E.pivots()
    # spin coefficients in units of dl (reflection parity), and the two combinations of the l's
    for j in range(N + 1):
        if any(f.degrees()[names.index(f"w{j}")] for f in E.eqs.values()):
            E.define(f"W{j}", G[f"w{j}"], unit="dl")
            E.pivot_on(f"def:W{j}", f"w{j}", strip=True)
    print("after W:", E.sizes()[:40], flush=True)
    print("after common pivots:", E.sizes()[:40], flush=True)
    print("nonzero:", {k: str(v[0]) for k, v in E.nonzero.items()}, flush=True)
    if explore:
        for n, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1]))[:12]:
            print(f"   {n}: {str(f)[:300]}")
    # h_F != 0 has become 2 x0^2 != 0: x0 is a unit; dilation x0 = 1 (all equations weighted homogeneous)
    assert E.nonzero["hF"][0] == 2 * G["x0"] ** 2
    E.steps.append({"op": "nonzero_divisor", "from": "hF", "poly": "x0", "inverse": "ix0"})
    E.nonzero["x0"] = (G["x0"], "ix0")
    W = cs.weights(names)
    for n, f in E.eqs.items():
        ws = {sum(W.get(v, 0) * e for v, e in zip(names, ex)) for ex in f.monoms()}
        assert len(ws) == 1, (n, ws)
    E.steps.append({"op": "normalize", "var": "x0", "weights": {k: v for k, v in W.items()}})
    one = ctx.constant(1)
    j0 = names.index("x0")
    E.eqs = {n: E.subst(f, j0, one) for n, f in E.eqs.items()}
    E.eqs = {n: f for n, f in E.eqs.items() if f != 0}
    E.nonzero = {n: (E.subst(h, j0, one), iv) for n, (h, iv) in E.nonzero.items() if n != "x0"}
    E.nonzero = {n: v for n, v in E.nonzero.items() if not v[0].is_constant()}
    E.define("L1", G["lFF"] + 2 * G["lFG"] + G["lGG"])
    E.pivot_on("def:L1", "lFF")
    E.define("L2", -22 * G["lFF"] - 42 * G["lFG"] - 20 * G["lGG"])
    E.pivot_on("def:L2", "lFG", strip=True)
    print("after L:", E.sizes()[:40], flush=True)
    E.frozen = {"dl"} | EXTRA - {"L1", "L2"} - {f"W{j}" for j in range(N + 1)}
    E.pivots(allow_units=True, strip=True)
    jd = names.index("dl")
    odd = [n for n, f in E.eqs.items() if any(ex[jd] % 2 for ex in f.monoms())]
    print("equations odd in dl:", odd, flush=True)
    print("after x0 = 1 and pivots:", E.sizes()[:60], flush=True)
    print("nonzero:", {k: str(v[0]) for k, v in E.nonzero.items()}, flush=True)
    used = sorted({names[j] for f in E.eqs.values() for j, dg in enumerate(f.degrees()) if dg})
    print("variables left:", used, flush=True)
    if explore:
        for n, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1]))[:12]:
            print(f"   {n}: {str(f)[:300]}")
    state = (E.steps, {k: str(v) for k, v in E.eqs.items()}, {k: (str(h), iv) for k, (h, iv) in E.nonzero.items()})
    pickle.dump(state, open(SCR / f"curve_ii_state_{N}.pkl", "wb"))
    if "--emit" in sys.argv:
        cofs = {}
        # a minimal subset (found modulo 32003 by deletion, scratch script subset.py), for smaller cofactors
        zero = zero_branch_resultants(E, names)
        nonz = nonzero_branch_reduce(E, names)
        if "--close-nonzero" in sys.argv:
            E2 = Elim(E.eqs, ctx, names, dict(E.nonzero, W0=(G["W0"], "iW0")), frozen=E.frozen)
            cofs["W0!=0"] = close_branch("W0!=0", E2, {}, timeout=3000)
            nonz = [{"op": "unit", "kind": "identity with stored cofactors", "cofactors": "curve_ii_alt2.cof.json",
                     "key": "W0!=0"}]
        closing = [{"op": "split", "kind": "zero_nonzero", "poly": "W0", "inverse": "iW0", "zero": zero,
                    "nonzero": nonz}]
        if cofs:
            cpath = ROOT / "swarm/M152/cert/curve_ii_alt2.cof.json"
            cpath.write_text(json.dumps(cofs, indent=0) + "\n")
            print("cofactors", cpath.stat().st_size, "bytes", flush=True)
        emit(N, E, names, closing)
    pickle.dump((E.steps, {k: str(v) for k, v in E.eqs.items()}, {k: (str(h), iv) for k, (h, iv) in E.nonzero.items()}),
                open(SCR / f"curve_ii_after_pivots_{N}.pkl", "wb"))


def close_branch(label, E, extra, k=None, timeout=900, subset=None):
    """unit identity over the k smallest equations (or a subset) plus the extra generators (dict name -> poly)."""
    items = sorted(E.eqs.items(), key=lambda kv: (len(kv[1]), kv[0]))
    if k:
        items = items[:k]
    if subset:
        items = [(n, E.eqs[n]) for n in subset]
    gens = dict(items)
    for n, (h, iv) in E.nonzero.items():
        gens[f"nonzero:{n}"] = h * E.G[iv] - 1
    gens.update(extra)
    cof = lift(label, gens, E.names, timeout=timeout)
    return cof


def dl_split(f, j):
    """f = sum_k dl^k f_k: {k: f_k}"""
    out = {}
    for ex, c in f.to_dict().items():
        ex = list(ex)
        k = ex[j]
        ex[j] = 0
        out.setdefault(k, {})[tuple(ex)] = c
    ctx = f.context()
    return {k: ctx.from_dict(v) for k, v in out.items()}


def zero_branch_resultants(E, names):
    """W0 = 0: eliminate dl and W2 by stored-multiplier combinations, then resultants and a gcd (recomputations)."""
    G = E.G
    ctx = E.ctx
    jW0, jdl, jW2 = names.index("W0"), names.index("dl"), names.index("W2")
    zero = ctx.constant(0)
    eq = {n: E.subst(f, jW0, zero) for n, f in E.eqs.items()}
    steps = [{"op": "pivot", "eq": "[W0=0]", "var": "W0"}]
    e1, e2, e3 = eq["R1_W12[-1]"], eq["R1_W12[0]"], eq["R0_Xi[3]"]
    s2, s3 = dl_split(e2, jdl), dl_split(e3, jdl)
    assert set(s2) == {0, 2} and set(s3) == {0, 2}, (set(s2), set(s3))
    P2, P3 = s2[2], s3[2]
    X23 = P3 * e2 - P2 * e3
    assert X23.degrees()[jdl] <= 0 and X23.degrees()[jW2] <= 0
    steps.append({"op": "lincomb", "name": "X23", "terms": [["R1_W12[0]", str(P3)], ["R0_Xi[3]", str(-P2)]],
                  "what": "dl^2 eliminated between R1_W12[0] and R0_Xi[3] (both affine in dl^2)"})
    r0 = e1.resultant(X23, "omG")
    steps.append({"op": "resultant", "name": "r0", "a": "R1_W12[-1]", "b": "X23", "var": "omG"})
    e4, e5 = eq["R0_Xi[4]"], eq["R5_H22[0]"]
    assert e4.degrees()[jW2] == 1 and e5.degrees()[jW2] == 1
    s4, s5 = e4.derivative(jW2), e5.derivative(jW2)
    X45 = s5 * e4 - s4 * e5
    assert X45.degrees()[jW2] <= 0
    steps.append({"op": "lincomb", "name": "X45", "terms": [["R0_Xi[4]", str(s5)], ["R5_H22[0]", str(-s4)]],
                  "what": "W2 eliminated between R0_Xi[4] and R5_H22[0] (both linear in W2)"})
    Y45 = X45.resultant(e2, "dl")
    steps.append({"op": "resultant", "name": "Y45", "a": "X45", "b": "R1_W12[0]", "var": "dl"})
    r1 = e1.resultant(Y45, "omG")
    steps.append({"op": "resultant", "name": "r1", "a": "R1_W12[-1]", "b": "Y45", "var": "omG"})
    g = r0.gcd(r1)
    print(f"  W0=0: r0 degrees {r0.degrees()}, r1 degrees {r1.degrees()}, gcd {g}", flush=True)
    assert g.is_constant() and g != 0
    steps.append({"op": "gcd", "name": "g", "eqs": ["r0", "r1"]})
    steps.append({"op": "unit", "kind": "a nonzero constant in the ideal", "cofactors": {"g": str(1 / g.leading_coefficient())}})
    return steps


def nonzero_branch_reduce(E, names):
    """W0 != 0: eliminate dl with R1_W12[-1] = a dl^2 - C (a = 12/5 W0^2) by `reduce` steps, kill the odd parts of
    R0_Xi[3], R0_Xi[4], R5_H22[0] modulo the reduced R1_W12[0], replace R1_W12[1] = R_e + dl R_o by its norm
    a R_e^2 - C R_o^2.  Leaves 5 equations in W2, W0, omF, omG; the branch stays OPEN (exact closing not found)."""
    G, ctx = E.G, E.ctx
    jW0, jdl = names.index("W0"), names.index("dl")
    e1 = E.eqs["R1_W12[-1]"]
    s1 = dl_split(e1, jdl)
    assert set(s1) == {0, 2}
    a, C = s1[2], -s1[0]
    assert a == fmpq(12, 5) * G["W0"] ** 2, a
    atxt = "12/5*W0^2"
    steps = []

    def w0strip(f):
        m = min(ex[jW0] for ex in f.monoms())
        return m

    def reduce_dl(n):
        f = E.eqs[n]
        parts = dl_split(f, jdl)
        d = max(k // 2 for k in parts)
        r = ctx.constant(0)
        for k, fk in parts.items():
            r += fk * a ** (d - k // 2) * C ** (k // 2) * G["dl"] ** (k % 2)
        name = f"M:{n}"
        steps.append({"op": "lincomb", "name": name, "terms": [[n, f"({atxt})^{d}"]]})
        steps.append({"op": "reduce", "mod": "R1_W12[-1]", "remainders": {name: str(r)},
                      "what": f"dl^2 -> C/a in {n}"})
        m = w0strip(r)
        if m:
            steps.append({"op": "divide", "eq": name, "by": f"W0^{m}"})
            r = divmod(r, G["W0"] ** m)[0]
        return name, r

    nF, F2 = reduce_dl("R1_W12[0]")
    assert F2.degrees()[jdl] <= 0
    kept = [nF]
    for n in ["R0_Xi[3]", "R0_Xi[4]", "R5_H22[0]"]:
        name, r = reduce_dl(n)
        sp = dl_split(r, jdl)
        assert set(sp) <= {0, 1}
        q, rem = divmod(sp.get(1, ctx.constant(0)), F2)
        assert rem == 0, n
        Re = sp[0]
        steps.append({"op": "reduce", "mod": nF, "remainders": {name: str(Re)},
                      "what": f"the dl-odd part of {name} is {q} * dl * {nF}"})
        m = w0strip(Re)
        if m:
            steps.append({"op": "divide", "eq": name, "by": f"W0^{m}"})
            Re = divmod(Re, G["W0"] ** m)[0]
        kept.append(name)
    name, r = reduce_dl("R1_W12[1]")
    sp = dl_split(r, jdl)
    Re, Ro = sp[0], sp[1]
    Nm = a * Re ** 2 - C * Ro ** 2
    steps.append({"op": "lincomb", "name": "N:R1_W12[1]",
                  "terms": [[name, str((Re - G["dl"] * Ro) * a)], ["R1_W12[-1]", str(Ro ** 2)]],
                  "what": "norm: a (R_e - dl R_o)(R_e + dl R_o) + R_o^2 (a dl^2 - C) = a R_e^2 - C R_o^2"})
    m = w0strip(Nm)
    if m:
        steps.append({"op": "divide", "eq": "N:R1_W12[1]", "by": f"W0^{m}"})
        Nm = divmod(Nm, G["W0"] ** m)[0]
    kept.append("N:R1_W12[1]")
    steps.append({"op": "keep", "eqs": kept})
    steps.append({"op": "open", "scope": "the ideal of these 5 equations in Q[W2, W0, omF, omG] with W0 invertible: "
                  "unit ideal modulo 32003 (Singular std, generator side, 2 s); without the norm N:R1_W12[1] it is "
                  "zero-dimensional of degree 172 modulo 32003 (W0-eliminant factors 1+3+4+20+27+117); exact std "
                  "over Q timed out (150 s). X75 closed this case modulo 65521 and 65519 only."})
    print("  W0!=0 reduced:", [(n, len(E.eqs.get(n, ctx.constant(0)))) for n in kept], "norm", len(Nm),
          Nm.degrees(), flush=True)
    return steps


def chart(N):
    jets = [["r2", "A + e"], ["s2", "A - e"]]
    for j in range(2, 6):
        jets += [[f"r{j+1}", f"D(r{j}) + u*r{j}"], [f"s{j+1}", f"D(s{j}) + v*s{j}"]]
    return {
        "kind": "laurent",
        "uniformizer": "p",
        "ramification": "t = -p^2/4 (index 2 over t; p = sqrt(-4t) exists by Hensel, residue field C)",
        "D_form": "D = V(p) d/dp, V = 1 + v1 p + ... (transversal order 0; V(0) = 1 is the type-(ii) normalization "
                  "l^2/k -> -1 with the sign of p chosen)",
        "series": {"V": {"val": 0, "coeffs": ["1"] + [f"v{i}" for i in range(1, N + 1)]},
                   "x": {"val": 0, "coeffs": [f"x{i}" for i in range(N + 1)]},
                   "w": {"val": 0, "coeffs": [f"w{i}" for i in range(N + 1)]}},
        "D_uniformizer": "V",
        "canonical_in_definitions": ["A"],
        "define": [["t", "-1/4*p^2"], ["ti", "1/t"], ["c", "(V/p + x + w)/2"], ["d", "(V/p + x - w)/2"],
                   ["ci", "1/c"], ["di", "1/d"], ["a", "x - dl*t/2"], ["sigma", "dl*t + 2*(c - d)"],
                   ["u", "D(c)/c - sigma"], ["v", "D(d)/d + sigma"], ["e", "D(u) + u^2 - A"]] + jets,
        "field_check": ["D(t) - D_t", "D(c) - D_c", "D(d) - D_d", "D(u) - D_u"],
    }


def emit(N, E, names, closing):
    """write the certificate; closing: the steps after the common elimination"""
    vals = {"Da": -1, "Dv": -2, "De": -3, "R0_Xi": -2, "R1_W12": -5, "R2_W21": -7, "R3_H04": -2, "R4_H13": -4,
            "R5_H22": -6, "R6_H31": -8, "R7_H40": -10}
    exprs = {"Da": "D(a) - D_a", "Dv": "D(v) - D_v", "De": "D(e) - D_e"}
    residuals = [{"name": k, "expr": exprs.get(k, k), "orders": [v, v + N]} for k, v in vals.items()]
    sha = {f: hashlib.sha256((cs.ROWS / f).read_bytes()).hexdigest() for f in ("field.txt", "rows_jet.txt")}
    cert = {
        "format": "M152/1",
        "id": "c398917b/alt2/type-ii",
        "node": "c398917b, h_F != 0 part: X75 alternative 2 (= X73 pole type (ii) of [58f63063])",
        "stratum": "a place of the smooth projective model of a D-invariant curve S in Z, D != 0, over t = 0 with "
                   "x bounded and l = Dk/k unbounded (type (ii)); constants with dl*hF != 0",
        "case_split": "X73 classifies the poles of k into types (i)-(iii) (hand, [58f63063]); type (ii) is this "
                      "chart (valuations: nu(t) = 2, c, d simple poles with c+d = V/p + x, c-d = w bounded). Inside "
                      "the certificate every split is machine-checked: h_F != 0 gives x0 != 0, dilation x0 = 1 "
                      "(weights checked), then W0 = 0 or W0 != 0.",
        "lemma_clause": "E (ramification 2), C (curve place, transversal order 0, recursion to relative order "
                        f"{N}), S (leading stage)",
        "input": {"dir": "../../M146/attach/rows", "sha256": sha},
        "ring": {"vars": names, "constants": cs.CONST},
        "nonzero": {"dl": "idl", "hF": "ihF"},
        "chart": chart(N),
        "residuals": residuals,
        "leading": {"R1_W12[-4]": "-60*v1", "Da[0]": "x0^2 + x1 - hF"},
        "steps": [{"op": "expect", "eq": "R1_W12[-4]", "value": "-60*v1"},
                  {"op": "expect", "eq": "Da[0]", "value": "x0^2 + x1 - hF"}] + E.steps + closing,
    }
    out = ROOT / "swarm/M152/cert/curve_ii_alt2.json"
    out.write_text(json.dumps(cert, indent=1) + "\n")
    print("wrote", out.relative_to(ROOT), out.stat().st_size, "bytes", flush=True)


if __name__ == "__main__":
    main()
