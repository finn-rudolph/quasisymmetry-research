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
    ctx, names = cs.ring(N, extra=("idl", "ihF", "ix0"))
    if f.exists():
        raw = pickle.loads(f.read_bytes())
    else:
        eqs, ctx0, names0, vals = cs.equations(N)
        raw = {k: {ex: (int(c.p), int(c.q)) for ex, c in v.to_dict().items()} for k, v in eqs.items()}
        f.write_bytes(pickle.dumps(raw))
    n0 = len(names) - 3
    eqs = {k: ctx.from_dict({tuple(ex) + (0, 0, 0): fmpq(*c) for ex, c in d.items()}) for k, d in raw.items()}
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
    E = Elim(eqs, ctx, names, {"dl": (G["dl"], "idl"), "hF": (G["hF"], "ihF")}, frozen={"x0", "dl", "idl", "ihF", "ix0"})
    E.pivots()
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
    E.frozen = {"dl", "idl", "ihF", "ix0"}
    E.pivots(allow_units=True, strip=True)
    print("after x0 = 1 and pivots:", E.sizes()[:60], flush=True)
    print("nonzero:", {k: str(v[0]) for k, v in E.nonzero.items()}, flush=True)
    used = sorted({names[j] for f in E.eqs.values() for j, dg in enumerate(f.degrees()) if dg})
    print("variables left:", used, flush=True)
    if explore:
        for n, f in sorted(E.eqs.items(), key=lambda kv: len(kv[1]))[:12]:
            print(f"   {n}: {str(f)[:300]}")
    pickle.dump((E.steps, {k: str(v) for k, v in E.eqs.items()}, {k: (str(h), iv) for k, (h, iv) in E.nonzero.items()}),
                open(SCR / f"curve_ii_after_pivots_{N}.pkl", "wb"))


if __name__ == "__main__":
    main()
