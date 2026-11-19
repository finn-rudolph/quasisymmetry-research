# Last updated 2026-11-18 21:46 by X37
"""Generate localized (AX)(ii-a) line inputs from M31's Cartesian equations."""
import argparse
import json
import math
import re
import sys
import time
from pathlib import Path

from flint import Ordering, fmpq, nmod_mpoly_ctx
from qslib.msolve import write_input

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
sys.path.insert(0, str(HERE.parent / "M31"))
from qexp import QEng


def read_rows(level, line, prime, form):
    """Choose the named pivots in the full export before restricting to a line."""
    cache = RUNS / f"iia_L{level}.raw.json"
    old = HERE.parent / "M31" / "runs" / f"iia_L{level}.json"
    if not cache.exists() and not old.exists():
        engine = QEng(level, "sym", "sym", "0", verbose=False)
        for stage in range(5, level + 1):
            engine.solve_stage(stage)
            print("exported Cartesian level", stage, flush=True)
        engine.dump(cache)
        del engine
    with (cache if cache.exists() else old).open() as source:
        raw = json.load(source)
    names = list(raw["names"])
    ctx = nmod_mpoly_ctx.get(names, prime, Ordering.degrevlex)
    gen = dict(zip(names, ctx.gens()))
    gval = -8 * gen["h0"] if line == "diag" else ctx.constant(6)
    hval = {"point": ctx.constant(1), "point0": ctx.constant(0)}.get(line, gen["h0"])
    if line == "plane":
        gval = gen["g0"]
    images = list(ctx.gens())
    images[names.index("g0")] = gval
    images[names.index("h0")] = hval
    if form != "loose":
        scale = gen["nr2"] if form.startswith("ratio") else ctx.constant(1)
        for i, n in enumerate(names):
            if n.startswith("s") and n.endswith("v"):
                j = int(n[1:-1])
                images[i] = scale * (gen[n] - (j + 1) * pow(2, -1, prime) * gen[f"ni{j+1}"])
            if n.startswith("ni") or (n.startswith("nr") and n != "nr2"):
                images[i] = scale * gen[n]
    out = []
    for stage, label, terms in raw["conds"]:
        coefficients = {}
        for exps, value in terms.items():
            num, sep, den = value.partition("/")
            coefficients[tuple(map(int, exps.split(",")))] = (
                int(num) * (pow(int(den), -1, prime) if sep else 1)
            ) % prime
        f = ctx.from_dict(coefficients).compose(*images)
        if not f.is_zero():
            out.append((stage, label, f))
    return ctx, names, out


class System:
    def __init__(self, ctx, names, allowed, prime):
        self.ctx = ctx
        self.names = names
        self.index = {n: i for i, n in enumerate(names)}
        self.unit_indices = [self.index[n] for n in allowed]
        self.prime = prime
        self.pivots = []

    def unit(self, f):
        if len(f) != 1:
            return False
        return all(not e or i in self.unit_indices for i, e in enumerate(f.degrees()))

    def inverse(self, coefficient):
        return pow(int(coefficient), -1, self.prime) if self.prime else fmpq(1) / coefficient

    def strip(self, f):
        if f.is_zero():
            return f
        divisor = list(f.term_content().degrees())
        divisor = [e if i in self.unit_indices else 0 for i, e in enumerate(divisor)]
        if any(divisor):
            f = f // self.ctx.term(exp_vec=tuple(divisor))
        return f * self.inverse(f.leading_coefficient())

    def replace(self, f, idx, numerator, denominator):
        """Taylor in one variable, then homogeneous evaluation at num/den."""
        deg = f.degrees()[idx]
        if deg <= 0:
            return f
        cur = f
        coefficients = [cur.subs({idx: 0})]
        for i in range(1, deg + 1):
            cur = cur.derivative(idx)
            coefficients.append(cur.subs({idx: 0}) * self.inverse(math.factorial(i)))
        acc = coefficients[-1]
        denpower = denominator
        for coefficient in reversed(coefficients[:-1]):
            acc = acc * numerator + coefficient * denpower
            denpower *= denominator
        return self.strip(acc)

    def clean(self, rows):
        seen = {}
        result = []
        for st, lab, f in rows:
            f = self.strip(f)
            if f.is_zero():
                continue
            group = seen.setdefault((len(f), tuple(f.degrees()), tuple(f.monomial(0))), [])
            if any(f == other for other in group):
                continue
            group.append(f)
            result.append((st, lab, f))
        return result

    def eliminate(self, rows, variable, label):
        idx = self.index[variable]
        st, _, eq = next(row for row in rows if row[1] == label)
        pivot = eq.derivative(idx)
        if eq.degrees()[idx] != 1 or not self.unit(pivot):
            raise ValueError(f"{label}, {variable}: pivot {str(pivot)[:240]}")
        numerator = -eq.subs({idx: 0})
        self.pivots.append((idx, numerator, pivot))
        print(f"pivot {variable} <- {label} = {pivot}; numerator terms {len(numerator)}", flush=True)
        return [(max(k, st) if f.degrees()[idx] > 0 else k, lab, self.replace(f, idx, numerator, pivot))
                for k, lab, f in rows if lab != label]

    def extra_pivots(self, rows, protected):
        """Only affine jet pivots that are units on the stated chart."""
        while True:
            choices = []
            for st, label, f in rows:
                for i, (name, degree) in enumerate(zip(self.names, f.degrees())):
                    if name in protected or degree != 1:
                        continue
                    if self.unit(f.derivative(i)):
                        choices.append((st, len(f), -int(re.search(r"\d+", name)[0]), name, label))
            if not choices:
                return rows
            _, _, _, var, lab = min(choices)
            rows = self.clean(self.eliminate(rows, var, lab))


def build(line, level, prime, form):
    start = time.monotonic()
    chart = form != "loose"
    ctx, names, raw = read_rows(level, line, prime, form)
    params = ["g0"] if line == "plane" else (["h0"] if line == "diag" else [])
    if form.endswith("_h") and line != "diag":
        if line not in ("g6","plane"):
            raise ValueError("h0-split is for a symbolic h0")
        params.append("h0")
    system = System(ctx, names, params + (["nr2"] if chart else []), prime)
    active = []
    for stage in range(5, level + 1):
        incoming = [row for row in raw if row[0] == stage]
        for idx, num, den in system.pivots:
            incoming = [(k, lab, system.replace(f, idx, num, den)) for k, lab, f in incoming]
        active.extend(incoming)
        if chart:
            j = stage - 4
            active = system.eliminate(active, f"ni{j+1}", f"D[{j-1},0,1]")
            if j >= 3:
                active = system.eliminate(active, f"a{j}v", f"T[{j-3},0,3]")
        if active:
            print("stage", stage, "rows", len(active), "largest", max(len(f) for _, _, f in active),
                  "seconds", round(time.monotonic()-start, 2), flush=True)
    active = system.clean(active)
    protected = {"g0", "h0", "nr2", "nr3", "a2v"} | {n for n in names if n.startswith("a")}
    if not chart:
        protected.add("s1v")
    active = system.extra_pivots(active, protected)
    print("time before writer", round(time.monotonic()-start, 3), flush=True)
    return ctx, names, active, system


def write_case(line, level, prime, form, variant, output):
    ctx, names, rows, system = build(line, level, prime, form)
    gen = dict(zip(names, ctx.gens()))
    guard = gen["nr2"]
    if line == "diag" or form.endswith("_h"):
        guard *= gen["h0"]
    if line == "plane":
        guard *= gen["g0"]
    if variant == "drop":
        g = -8 * gen["h0"] if line == "diag" else 6
        guard *= (g-gen["h0"]) * (g-3*gen["h0"])
    used = [n for i, n in enumerate(names) if guard.degrees()[i] or any(f.degrees()[i] for _, _, f in rows)]
    small = nmod_mpoly_ctx.get(used, prime, Ordering.degrevlex)
    polynomials = [f.project_to_context(small) for _, _, f in rows]
    guard = guard.project_to_context(small)
    if variant == "sat":
        info = write_input(output, polynomials + [guard], prime, used)
    else:
        info = write_input(output, polynomials, prime, used, target=guard, target_name="tt", aux_last=True)
    summary = dict(line=line, level=level, prime=prime, form=form, variant=variant,
                   variables=info.variables, polynomial_count=len(rows), bytes=info.nbytes,
                   guard=str(guard), sha256=info.sha256,
                   rows=[(k, lab, len(f), int(f.total_degree())) for k,lab,f in rows],
                   max_terms=max(len(f) for _,_,f in rows), max_degree=max(int(f.total_degree()) for _,_,f in rows))
    Path(str(output) + ".meta.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({k:v for k,v in summary.items() if k != "rows"}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--line", choices=["diag", "g6", "point", "point0", "plane"], required=True)
    parser.add_argument("--level", type=int, choices=[9,10,11], default=10)
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--form", choices=["chart","chart_h","ratio","ratio_h","loose"], default="chart")
    parser.add_argument("--variant", choices=["rab","drop","sat"], default="rab")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    write_case(args.line, args.level, args.prime, args.form, args.variant, args.out)
