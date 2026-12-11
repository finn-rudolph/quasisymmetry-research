"""Emit the bounded R=1 refutation on the frozen M155 series numerators.

The original proof uses ten resultants and one univariate gcd. Replace these
steps by explicit Bezout linear combinations and retain the other checked tree
operations. The generator checks each polynomial identity over Q before export.
Run from the repository root: swarm/sw run X135 lean/gen/curve_no_pole_i_tree.py
"""

import hashlib
import inspect
import json
import re
import sys
from pathlib import Path

from flint import fmpq_poly

from stored_closings import reader
from stored_io import ROOT, ls
from stored_series import packed
from stored_trees import TreeWriter

BASE = "CurveNoPoleIR1Tree"
NS = "QS.CurveNoPoleIProof.R1Tree"
SOURCE = ROOT / "swarm/M155/cert/alt1_R1_finite.json"
PINS = {
    "swarm/M155/cert/alt1_R1_finite.json": "95245e55f6ab1325bfe95efbe63cb9b011471db797a7ae7036a9cb80e6eb6c56",
    "swarm/M155/check.py": "2eafa3565e9190a410f6d8a0d938417b4181aca135ca475a40ef2b1dc86b1a47",
    "lean/gen/stored_trees.py": "b7ee0b2e6e9a67f1ee41b5ad4ae55dd6f509800a178fa8bf61f5248971283df4",
}
COMMAND = "swarm/sw run X135 lean/gen/curve_no_pole_i_tree.py"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def coefficients(poly, index):
    ctx = poly.context()
    result = [{} for _ in range(poly.degrees()[index] + 1)]
    for exponents, value in poly.terms():
        exponents = list(exponents)
        power, exponents[index] = exponents[index], 0
        result[power][tuple(exponents)] = value
    return [ctx.from_dict(values) for values in result]


def resultant_cofactors(f, g, variable):
    """Solve Af + Bg = Res(f,g) with fraction-free Sylvester elimination."""
    ctx = f.context()
    index = ctx.names().index(variable)
    ff, gg = coefficients(f, index), coefficients(g, index)
    m, n = len(ff) - 1, len(gg) - 1
    size = m + n
    zero, one = ctx.constant(0), ctx.constant(1)
    res = f.resultant(g, variable)
    matrix = [
        [ff[k-j] if 0 <= k-j <= m else zero for j in range(n)]
        + [gg[k-j] if 0 <= k-j <= n else zero for j in range(m)]
        + [res if k == 0 else zero]
        for k in range(size)
    ]
    previous = one
    for j in range(size - 1):
        if not matrix[j][j]:
            k = next(k for k in range(j + 1, size) if matrix[k][j])
            matrix[j], matrix[k] = matrix[k], matrix[j]
        pivot = matrix[j][j]
        for k in range(j + 1, size):
            for col in range(j + 1, size + 1):
                matrix[k][col] = (matrix[k][col]*pivot - matrix[k][j]*matrix[j][col]) / previous
            matrix[k][j] = zero
        previous = pivot
    x = [zero] * size
    for j in reversed(range(size)):
        tail = sum((matrix[j][k]*x[k] for k in range(j+1, size)), zero)
        x[j] = (matrix[j][-1] - tail) / matrix[j][j]
    u = ctx.gens()[index]
    a = sum((v*u**j for j, v in enumerate(x[:n])), zero)
    b = sum((v*u**j for j, v in enumerate(x[n:])), zero)
    assert a*f + b*g == res
    return a, b


def gcd_cofactors(f, g):
    ctx = f.context()
    used = [j for j in range(len(ctx.names())) if max(f.degrees()[j], g.degrees()[j]) > 0]
    [j] = used

    def to_univariate(p):
        return fmpq_poly([v.leading_coefficient() if v else 0 for v in coefficients(p, j)])

    def lift(p):
        return sum((c*ctx.gens()[j]**k for k, c in enumerate(p.coeffs())), ctx.constant(0))

    h, a, b = to_univariate(f).xgcd(to_univariate(g))
    scale = f.gcd(g) / lift(h)
    a, b = lift(a)*scale, lift(b)*scale
    assert a*f+b*g == f.gcd(g)
    return a, b


def linear_steps(cls):
    # Use the same observer as stored_elim.py: the pinned reader supplies its
    # actual operands, including all previous reductions and divisions.
    lines, start = inspect.getsourcelines(cls.run_steps)
    at = start + next(i for i, line in enumerate(lines) if line.strip() == 'op = st["op"]')
    result = {}

    def line(frame, event, _):
        if event == "line" and frame.f_lineno == at:
            st, eqs = frame.f_locals["st"], frame.f_locals["eqs"]
            if st["op"] == "resultant":
                keys = [st["a"], st["b"]]
                cof = resultant_cofactors(eqs[keys[0]], eqs[keys[1]], st["var"])
            elif st["op"] == "gcd":
                keys = st["eqs"]
                cof = gcd_cofactors(*(eqs[k] for k in keys))
            else:
                return line
            assert st["name"] not in result
            result[st["name"]] = dict(op="lincomb", name=st["name"],
                                     terms=[[k, str(c)] for k, c in zip(keys, cof, strict=True)])
        return line

    sys.settrace(lambda f, event, arg: line if f.f_code is cls.run_steps.__code__ else None)
    try:
        cls(SOURCE).run()
    finally:
        sys.settrace(None)
    assert len(result) == 11
    return result


def replace_steps(obj, replacements):
    if isinstance(obj, list):
        return [replace_steps(v, replacements) for v in obj]
    if isinstance(obj, dict):
        if obj.get("op") in ("gcd", "resultant"):
            return replacements[obj["name"]]
        return {k: replace_steps(v, replacements) for k, v in obj.items()}
    return obj


def words(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for v in obj:
            yield from words(v)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from words(v)


class Writer(TreeWriter):
    def denom(self, h, hyps):
        """A denominator may use the nonmonomial hypothesis at the last split."""
        assert h
        factors = []
        for j, (p, _) in enumerate(hyps.values()):
            if p.is_constant():
                continue
            e = 0
            while not h % p:
                h = h / p
                e += 1
            if e:
                factors.append(f"({j}, {e})")
        assert h.is_constant()
        c = h.leading_coefficient()
        return int(c.q), f"⟨{int(c.p)}, {ls(factors)}⟩"

    def export(self, steps, eqs, hyps):
        used = set(words(steps))
        actual = {n: f*packed(f)[0] for n, f in eqs.items() if n in used}
        orig = {n: eqs[n] for n in actual}
        indices = [self.names.index(n) for n in actual]
        slots = {iv: self.ck.vars.index(iv) for _, iv in hyps.values()}
        root = self.tree(steps, orig, actual, dict(hyps), slots)
        root = self.step_node(f".step (.keep {ls(indices)}) {root}")
        rows = [f"(QS.Cert.Data.{self.base}Series{r['name'].replace('_', '')}.cert.expected.map Place.Poly.num)"
                for r in self.ck.cert["residuals"]]
        self.blocks.append(f"""def cert : Branch.Certificate where
  arity := {self.root_arity}
  equations := {ls(rows)}.flatten
  nonzero := {ls(self.initial_nonzero)}
  target := none
  tree := {root}""")
        emit(self.blocks, self.imports, self.paths)


def emit(blocks, imports, paths):
    paths = sorted(set(paths) | {ROOT/p for p in PINS})
    header = ["module", "", f"-- Generated by lean/gen/{Path(__file__).name}."]
    header += [f"-- sha256 {p.relative_to(ROOT)} {sha(p)}" for p in paths]
    chunks = [[]]
    for b in blocks:
        if sum(map(len, chunks[-1])) + len(b) > 900_000:
            chunks.append([])
        chunks[-1].append(b)
    rows = []
    for i, block in enumerate(chunks):
        name = BASE if i + 1 == len(chunks) else f"{BASE}Part{i}"
        text = "\n".join(header + [""] + ["public import " + m for m in imports] + [
            "", "@[expose] public section", "namespace " + NS, "open QS.Cert", "noncomputable section", "",
            "\n\n".join(block), "", "end", "end " + NS, ""])
        rel = f"QS/Data/{name}.lean"
        path = ROOT / "lean" / rel
        assert len(text.encode()) < 2_000_000
        path.write_text(text)
        rows.append(f"| `{rel}` | `{NS}` bounded R=1 tree | {SOURCE.relative_to(ROOT)}; "
                    f"`{COMMAND}` (output sha256 {sha(path)}) | light (brief X135) | draft X135 | — |")
        imports = ["QS.Data." + name]
    register = ROOT / "lean/STATEMENTS.md"
    lines = [l for l in register.read_text().splitlines() if not l.startswith("| `QS/Data/" + BASE)]
    register.write_text("\n".join(lines + rows) + "\n")


def main():
    for path, digest in PINS.items():
        assert sha(ROOT/path) == digest, path
    cls = reader(SOURCE)
    replacements = linear_steps(cls)

    class Export(cls):
        def run_steps(self, steps, eqs, hyps, label):
            assert label == "root"
            Writer(self, SOURCE, eqs, hyps).export(replace_steps(steps, replacements), eqs, hyps)

    Export(SOURCE).run()


if __name__ == "__main__":
    main()
