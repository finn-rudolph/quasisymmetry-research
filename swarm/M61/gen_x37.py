# Last updated 2026-11-21 09:55 by M61 (Claude Opus 5.5)
"""Generate localized (AX)(ii-a) line inputs from M31's Cartesian equations.
M61 copy of swarm/X37/generate.py (X37's first chart, r2 = nr2 != 0), unchanged except: the cache directory RUNS
(raw export cache) is $M61_SCR or the lane's scratch directory instead of swarm/X37/runs, M31's qexp is imported
from swarm/M31 by absolute path, and --kummer v=k,... applies a Kummer substitution v -> v^k to every polynomial and
to the guard before writing (weighted F4, knowledge K70; sound for a [1]). The raw export read is
swarm/M31/runs/iia_L10.json (M31's exporter qexp; untracked, sha256 589e1d85...)."""
import argparse
import json
import math
import re
import sys
import time
from pathlib import Path
from tempfile import TemporaryDirectory

from flint import Ordering, fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx
from qslib.msolve import write_input

HERE = Path(__file__).resolve().parent
import os
RUNS = Path(os.environ.get("M61_SCR", "/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L"))
RUNS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE.parent / "M31"))  # swarm/M31 (qexp)
from qexp import QEng


def parameters(line, ctx, gen):
    h = {"point": ctx.constant(1), "point0": ctx.constant(0), "hzero": ctx.constant(0)}.get(line,gen["h0"])
    g = gen["g0"] if line in ("plane","hzero") else (-8*h if line=="diag" else ctx.constant(6))
    return h,g


def raw_export(level):
    cache = RUNS / f"iia_L{level}.raw.json"
    old = HERE.parent / "M31" / "runs" / f"iia_L{level}.json"
    for path in (cache, old):
        if path.is_file():
            return path
    engine = QEng(level, "sym", "sym", "0", verbose=False)
    for stage in range(5, level + 1):
        engine.solve_stage(stage)
        print("exported Cartesian level", stage, flush=True)
    # Separate cluster jobs can generate the same missing rational export.
    with TemporaryDirectory(dir=RUNS) as scratch:
        completed = Path(scratch) / cache.name
        engine.dump(completed)
        completed.replace(cache)
    return cache


def read_rows(level, line, prime, form):
    """Choose the named pivots in the full export before restricting to a line."""
    with raw_export(level).open() as source:
        raw = json.load(source)
    assert raw["L"]==level and max(row[0] for row in raw["conds"])==level
    names = list(raw["names"])
    ctx = (nmod_mpoly_ctx.get(names,prime,Ordering.degrevlex) if prime
           else fmpq_mpoly_ctx.get(names,Ordering.degrevlex))
    half = pow(2,-1,prime) if prime else fmpq(1,2)
    gen = dict(zip(names, ctx.gens()))
    hval,gval = parameters(line,ctx,gen)
    images = list(ctx.gens())
    images[names.index("g0")] = gval
    images[names.index("h0")] = hval
    if form.startswith("imag"):
        amp = gen["s1v"]
        for i,n in enumerate(names):
            if n.startswith("n"):
                images[i] = ctx.constant(0) if n=="nr2" else amp*gen[n]
            if n.startswith("s") and n.endswith("v"):
                j = int(n[1:-1])
                b = amp if j==1 else amp*gen[n]
                images[i] = b-(j+1)*half*amp*gen[f"ni{j+1}"]
    elif form != "loose":
        scale = gen["nr2"] if form.startswith("ratio") else ctx.constant(1)
        for i, n in enumerate(names):
            if n.startswith("s") and n.endswith("v"):
                j = int(n[1:-1])
                images[i] = scale * (gen[n] - (j + 1) * half * gen[f"ni{j+1}"])
            if n.startswith("ni") or (n.startswith("nr") and n != "nr2"):
                images[i] = scale * gen[n]
    out = []
    for stage, label, terms in raw["conds"]:
        coefficients = {}
        for exps, value in terms.items():
            num, sep, den = value.partition("/")
            denominator = int(den) if sep else 1
            scalar = (int(num)*pow(denominator,-1,prime) % prime if prime
                      else fmpq(int(num),denominator))
            coefficients[tuple(map(int, exps.split(",")))] = scalar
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
    imag = form.startswith("imag")
    params = ["g0"] if line in ("plane","hzero") else (["h0"] if line == "diag" else [])
    if form.endswith("_h") and line != "diag":
        if line not in ("g6","plane"):
            raise ValueError("h0-split is for a symbolic h0")
        params.append("h0")
    normal = "s1v" if imag else "nr2"
    system = System(ctx, names, params + ([normal] if chart else []), prime)
    active = []
    for stage in range(5, level + 1):
        incoming = [row for row in raw if row[0] == stage]
        for idx, num, den in system.pivots:
            incoming = [(k, lab, system.replace(f, idx, num, den)) for k, lab, f in incoming]
        active.extend(incoming)
        if chart:
            j = stage - 4
            active = system.eliminate(active, f"ni{j+1}", f"D[{j-1},0,1]")
            if j >= 3 and imag:
                active = system.eliminate(active, f"a{j-1}v", f"T[{j-1},1,0]")
            elif j >= 3:
                active = system.eliminate(active, f"a{j}v", f"T[{j-3},0,3]")
        if active:
            print("stage", stage, "rows", len(active), "largest", max(len(f) for _, _, f in active),
                  "seconds", round(time.monotonic()-start, 2), flush=True)
    active = system.clean(active)
    protected = {"g0", "h0", "nr2", "nr3", "a2v"} | {n for n in names if n.startswith("a")}
    if imag:
        protected = {"g0","h0","s1v"}
    elif not chart:
        protected.add("s1v")
    active = system.extra_pivots(active, protected)
    print("time before writer", round(time.monotonic()-start, 3), flush=True)
    return ctx, names, active, system


def write_case(line, level, prime, form, variant, output, kummer=""):
    ctx, names, rows, system = build(line, level, prime, form)
    gen = dict(zip(names, ctx.gens()))
    h,g = parameters(line,ctx,gen)
    guard = gen["nr2"]
    if form.startswith("imag"):
        guard = gen["s1v"]*(16*h+g)
    if line == "diag" or form.endswith("_h"):
        guard *= gen["h0"]
    if line in ("plane","hzero"):
        guard *= gen["g0"]
    if variant == "drop":
        guard *= (g-h)*(g-3*h)
    if kummer:
        kimg = list(ctx.gens())
        for item in kummer.split(","):
            v, k = item.split("=")
            kimg[names.index(v)] = gen[v] ** int(k)
        rows = [(k_, lab, f.compose(*kimg)) for k_, lab, f in rows]
        guard = guard.compose(*kimg)
    used = [n for i, n in enumerate(names) if guard.degrees()[i] or any(f.degrees()[i] for _, _, f in rows)]
    small = nmod_mpoly_ctx.get(used, prime, Ordering.degrevlex)
    polynomials = [f.project_to_context(small) for _, _, f in rows]
    guard = guard.project_to_context(small)
    if variant == "sat":
        info = write_input(output, polynomials + [guard], prime, used)
    else:
        info = write_input(output, polynomials, prime, used, target=guard, target_name="tt", aux_last=True)
    summary = dict(line=line, level=level, prime=prime, form=form, variant=variant, kummer=kummer,
                   variables=info.variables, polynomial_count=len(rows), bytes=info.nbytes,
                   guard=str(guard), sha256=info.sha256,
                   rows=[(k, lab, len(f), int(f.total_degree())) for k,lab,f in rows],
                   max_terms=max(len(f) for _,_,f in rows), max_degree=max(int(f.total_degree()) for _,_,f in rows))
    Path(str(output) + ".meta.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({k:v for k,v in summary.items() if k != "rows"}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--line", choices=["diag", "g6", "point", "point0", "plane","hzero"], required=True)
    parser.add_argument("--level", type=int, choices=[9,10,11], default=10)
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--form", choices=["chart","chart_h","ratio","ratio_h","imag","imag_h","loose"], default="chart")
    parser.add_argument("--variant", choices=["rab","drop","sat"], default="rab")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--kummer", default="")
    args = parser.parse_args()
    write_case(args.line, args.level, args.prime, args.form, args.variant, args.out, args.kummer)
