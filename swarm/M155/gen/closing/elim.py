"""M155 fork: generator-side eliminator that mirrors M152's step semantics (swarm/M152/FORMAT.md, "Steps") and
records the steps.  Own code (no import of check.py); validate.py replays the steps with M152's run_steps."""
import json
import re
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx

CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
BASE = ["x1", "x2", "x3", "l1", "l2", "l3", "w0", "w1", "w2", "w3"] + CONST + ["idl"]


def read_eqs(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if "::" not in line:
            continue
        n, _, p = line.partition("::")
        out[n.strip()] = p.strip()
    return out


class Elim:
    def __init__(self, path, extra=()):
        self.vars = BASE + list(extra)
        self.ctx = fmpq_mpoly_ctx.get(tuple(self.vars), "degrevlex")
        self.G = dict(zip(self.vars, self.ctx.gens()))
        self.eqs = {n: self.poly(t) for n, t in read_eqs(path).items()}
        self.nonzero = {"dl": (self.G["dl"], "idl")}
        self.steps = []

    def poly(self, text):
        env = dict(self.G)
        env["Q"] = fmpq
        s = re.sub(r"(\d+)/(\d+)", r"Q(\1,\2)", text).replace("^", "**")
        x = eval(s, {"__builtins__": {}}, env)
        if not hasattr(x, "degrees"):
            x = self.ctx.constant(x)
        return x

    def units(self):
        return {n for n, (h, iv) in self.nonzero.items() if n in self.G and h == self.G[n]}

    def transform(self, f, i, roc, m):
        d = f.degrees()[i]
        if d <= 0:
            return f
        groups = {}
        for ex, c in f.to_dict().items():
            ex = list(ex)
            k = ex[i]
            ex[i] = 0
            groups.setdefault(k, {})[tuple(ex)] = c
        neg = -roc
        out = self.ctx.constant(0)
        for k in range(d, -1, -1):
            out = out * neg
            if k in groups:
                out = out + self.ctx.from_dict(groups[k]) * m ** (d - k)
        return out

    def pivot(self, eq, x, unit="1"):
        i = self.vars.index(x)
        f = self.eqs.pop(eq)
        assert f.degrees()[i] == 1, (eq, x)
        m = self.poly(unit)
        slope = f.derivative(x)
        q, r = divmod(slope, m)
        assert r == 0 and q.is_constant() and q != 0, (eq, x, slope)
        c = q.leading_coefficient()
        rest = f - slope * self.G[x]
        roc = rest * (fmpq(1) / c)
        self.eqs = {n: self.transform(h, i, roc, m) for n, h in self.eqs.items()}
        self.nonzero = {n: (self.transform(h, i, roc, m), iv) for n, (h, iv) in self.nonzero.items()}
        st = {"op": "pivot", "eq": eq, "var": x}
        if unit != "1":
            st["unit"] = unit
        self.steps.append(st)

    def divide(self, eq, by):
        m = self.poly(by)
        q, r = divmod(self.eqs[eq], m)
        assert r == 0
        self.eqs[eq] = q
        self.steps.append({"op": "divide", "eq": eq, "by": by})

    def drop_zero(self):
        self.eqs = {n: f for n, f in self.eqs.items() if f != 0}
        self.steps.append({"op": "drop_zero"})

    def keep(self, names):
        self.eqs = {n: f for n, f in self.eqs.items() if n in names}
        self.steps.append({"op": "keep", "eqs": sorted(names)})

    def unit_pivots(self, protected=("dl", "idl"), max_terms=None, verbose=True, allow_units=False):
        """Markowitz unit pivots (variable linear with a rational coefficient) until none is left."""
        while True:
            best = None
            occ = {}
            for f in self.eqs.values():
                for v, dg in zip(self.vars, f.degrees()):
                    if dg:
                        occ[v] = occ.get(v, 0) + 1
            for n, f in self.eqs.items():
                if f == 0:
                    continue
                degs = f.degrees()
                for j, v in enumerate(self.vars):
                    if v in protected or degs[j] != 1:
                        continue
                    s = f.derivative(v)
                    unit = None
                    if s.is_constant() and s != 0:
                        unit = "1"
                    elif allow_units and len(s) == 1:
                        ex = s.monoms()[0]
                        if all(e == 0 or self.vars[k] in self.units() for k, e in enumerate(ex)):
                            unit = "*".join(f"{self.vars[k]}^{e}" for k, e in enumerate(ex) if e)
                    if unit is not None:
                        cost = (len(f) - 1) * (occ[v] - 1)
                        if best is None or cost < best[0]:
                            best = (cost, n, v, unit)
            if best is None or (max_terms is not None and best[0] > max_terms):
                break
            self.pivot(best[1], best[2], best[3])
            if verbose:
                print(f"  pivot {best[1]} -> {best[2]} unit {best[3]} (cost {best[0]}); "
                      f"{sum(len(f) for f in self.eqs.values())} terms", flush=True)

    def size(self):
        nz = {n: f for n, f in self.eqs.items() if f != 0}
        used = sorted({v for f in nz.values() for v, d in zip(self.vars, f.degrees()) if d})
        return len(nz), sum(len(f) for f in nz.values()), used

    def dump(self, path):
        json.dump({"vars": self.vars, "eqs": {n: str(f) for n, f in self.eqs.items()},
                   "nonzero": {k: [str(h), iv] for k, (h, iv) in self.nonzero.items()},
                   "steps": self.steps}, open(path, "w"))


def singular_lift(E, names=None, timeout=600, target="1", order="dp", modp=False):
    """Singular lift of target in (eqs[names], nonzero generators) over Q; returns {generator: cofactor string}."""
    from qslib.singular import run, emit
    gens = {n: f for n, f in E.eqs.items() if f != 0 and (names is None or n in names)}
    for k, (h, iv) in E.nonzero.items():
        gens[f"nonzero:{k}"] = h * E.G[iv] - 1
    used = sorted({v for f in gens.values() for v, d in zip(E.vars, f.degrees()) if d}, key=E.vars.index)
    keys = list(gens)
    char = "32003" if modp else "0"
    body = f"ring r = {char}, ({','.join(used)}), {order};\n"
    body += "ideal I = " + ",\n".join(str(gens[k]) for k in keys) + ";\n"
    body += f"matrix T = lift(I, {target});\n"
    body += "poly chk = 0; int i; for (i = 1; i <= ncols(I); i++) { chk = chk + I[i]*T[i,1]; }\n"
    body += emit("chk", "chk")
    for i in range(len(keys)):
        body += emit(f"c{i}", f"T[{i+1},1]")
    r = run(body, timeout=timeout, max_rss_gb=1.8)
    if not r.ok:
        print("singular failed:", r.reason, r.errors[-500:])
        return None, r
    vals = r.values
    cof = {}
    for i, k in enumerate(keys):
        v = vals[f"c{i}"].strip()
        if v != "0":
            cof[k] = v
    return cof, r


def sing_vars(E, polys):
    return sorted({v for f in polys for v, d in zip(E.vars, f.degrees()) if d}, key=E.vars.index)


def gb_with_inverse(E, names, timeout=120, order="dp"):
    """reduced GB (Singular std over Q) of eqs[names] + dl*idl - 1; returns list of flint polys (in E's ring)"""
    from qslib.singular import run
    gens = [E.eqs[n] for n in names] + [E.G["dl"] * E.G["idl"] - 1]
    used = sing_vars(E, gens)
    body = f"ring r = 0, ({','.join(used)}), {order};\nideal I = " + ",\n".join(str(f) for f in gens) + ";\n"
    body += "option(redSB); ideal S = std(I); short = 0;\n"
    body += "int i; for (i=1; i<=size(S); i++) { print(\"GB:\" + string(S[i])); }\n"
    r = run(body, timeout=timeout, max_rss_gb=1.8)
    if not r.ok:
        return None
    return [E.poly(line[3:]) for line in r.output.splitlines() if line.startswith("GB:")]


def linear_candidates(E, gb, protected=("dl", "idl")):
    """GB elements g linear in a variable v whose slope is c*dl^a*idl^b; returns (size, g_cleared, v, unit)"""
    out = []
    dl, idl = E.G["dl"], E.G["idl"]
    for g in gb:
        for j, v in enumerate(E.vars):
            if v in protected or g.degrees()[j] != 1:
                continue
            s = g.derivative(v)
            if len(s) != 1:
                continue
            ex = dict(zip(E.vars, s.monoms()[0]))
            if any(e for k, e in ex.items() if k not in ("dl", "idl")):
                continue
            # clear idl: multiply by dl^B (B = max idl degree in g), reduce dl*idl -> 1
            B = g.degrees()[E.vars.index("idl")]
            h = g * dl ** B
            # replace dl^k idl^m by dl^(k-m)
            d = {}
            ii, di = E.vars.index("idl"), E.vars.index("dl")
            ok = True
            for mon, co in h.to_dict().items():
                mon = list(mon)
                m = min(mon[ii], mon[di])
                mon[ii] -= m
                mon[di] -= m
                if mon[ii]:
                    ok = False
                d[tuple(mon)] = d.get(tuple(mon), 0) + co
            if not ok:
                continue
            h = E.ctx.from_dict({k: c for k, c in d.items() if c != 0})
            sl = h.derivative(v)
            if len(sl) != 1:
                continue
            ex = dict(zip(E.vars, sl.monoms()[0]))
            unit = "*".join(f"{k}^{e}" for k, e in ex.items() if e) or "1"
            out.append((len(h), h, v, unit))
    out.sort(key=lambda x: x[0])
    return out


def derive(E, names, h, label, kmax=12, timeout=120):
    """find K with dl^K h in (eqs[names]) (no inverse), lift it, record lincomb (+ divide by dl^K); returns eq name"""
    from qslib.singular import run
    gens = [E.eqs[n] for n in names]
    used = sing_vars(E, gens + [h])
    body = f"ring r = 0, ({','.join(used)}), dp;\nideal I = " + ",\n".join(str(f) for f in gens) + ";\n"
    body += f"poly h = {h};\noption(redSB); ideal S = std(I); int K = -1; int k;\n"
    body += f"for (k = 0; k <= {kmax}; k++) {{ if (reduce(dl^k*h, S) == 0) {{ K = k; break; }} }}\n"
    body += "print(\"K:\" + string(K)); short = 0;\n"
    body += "if (K >= 0) { matrix T = lift(I, dl^K*h); int i; for (i=1; i<=ncols(I); i++) { print(\"C:\" + string(T[i,1])); } }\n"
    r = run(body, timeout=timeout, max_rss_gb=1.8)
    if not r.ok:
        print("derive failed:", r.reason, r.errors[-300:])
        return None
    K = int([l for l in r.output.splitlines() if l.startswith("K:")][0][2:])
    if K < 0:
        return None
    cs = [l[2:] for l in r.output.splitlines() if l.startswith("C:")]
    terms = [[n, c] for n, c in zip(names, cs) if c.strip() != "0"]
    acc = E.ctx.constant(0)
    for n, c in terms:
        acc = acc + E.eqs[n] * E.poly(c)
    dl = E.G["dl"]
    assert acc == h * dl ** K, "derive: lift check failed"
    E.eqs[label] = acc
    E.steps.append({"op": "lincomb", "name": label, "terms": terms})
    if K:
        E.divide(label, f"dl^{K}")
    assert E.eqs[label] == h
    return label, K, sum(len(c) for _, c in terms)
