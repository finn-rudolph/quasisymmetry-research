"""Generate QS/Data/CertBranchExamples.lean from two real closing arguments.

SW_CORES=0-3 swarm/sw run X93 lean/gen/cert_branch.py
Both source checkers run to completion. The captured branch inputs come from their
computed contexts. Every polynomial identity in the output is checked separately in Lean.
"""
import hashlib
import importlib.util
import math
from fractions import Fraction
from pathlib import Path

import certfmt

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "lean/QS/Data/CertBranchExamples.lean"
STATIC = "swarm/M152/cert/static_M148_prop2.json"
ALT3 = "swarm/M155/cert/alt3_finite.json"
DIGEST = {
    STATIC: "d051bcfbc7b90375254c13ac8e7917d30484f5c2e44b0fd0d62b18d01e2cd8d6",
    ALT3: "74b37c018fd25ec6164cbb1942faae9ed7b3d6d7e578cfc0b0139434821ff41a",
}


def source_checker(source):
    path = ROOT / source
    assert hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST[source]
    spec = importlib.util.spec_from_file_location("branch_source", path.parents[1] / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Checker


def capture_static():
    class Capture(source_checker(STATIC)):
        def unit(self, step, eqs, nonzero, label):
            super().unit(step, eqs, nonzero, label)
            assert label == "root" and step["op"] == "identity" and not nonzero
            self.closing = step, eqs

    check = Capture(ROOT / STATIC)
    check.run()
    return check


def capture_alt3():
    class Capture(source_checker(ALT3)):
        def split(self, step, eqs, nonzero, label):
            if label == "root/W0=0" and step["kind"] == "factors":
                assert not hasattr(self, "factor_split")
                self.factor_split = step, eqs, nonzero
            super().split(step, eqs, nonzero, label)

    check = Capture(ROOT / ALT3)
    check.run()
    return check


def lean_list(items):
    return "[" + ", ".join(items) + "]"


def rational(c):
    return Fraction(int(c.numerator), int(c.denominator))


class Packed:
    def __init__(self, check, inverse_names=()):
        self.check = check
        ordinary = [v for v in check.vars if v not in inverse_names]
        self.order = [check.vars.index(v) for v in [*ordinary, *inverse_names]]
        assert sorted(self.order) == list(range(len(check.vars)))
        self.arity = len(ordinary)

    def encode(self, f):
        d = {tuple(ex[j] for j in self.order): rational(c) for ex, c in f.to_dict().items()}
        return certfmt.encode(d, depth=0)

    def declaration(self, out, name, f):
        scale, terms = self.encode(f)
        out.append(f"def {name} : CPoly :=\n  {certfmt.lit(terms)}")
        return scale

    def closing(self, out, name, step, refs, target_scale):
        """P_i = s_i f_i. If sum a_i f_i = T, use a_i * target_scale / s_i on P_i."""
        scaled = []
        for key, expr in step["cofactors"].items():
            ref, eq_scale = refs[key]
            den, terms = self.encode(self.check.poly(expr))
            terms = [(Fraction(c * target_scale, den * eq_scale), m) for c, m in terms]
            scaled.append((ref, terms))
        common = math.lcm(*(c.denominator for _, p in scaled for c, _ in p))
        data = []
        for ref, terms in scaled:
            p = [(int(c * common), m) for c, m in terms]
            data.append((ref, p))
        pairs = [f"({ref}, {certfmt.lit(p)})" for ref, p in data]
        out.append(f"def {name} : List (GenRef × CPoly) :=\n  " + lean_list(pairs))
        return common


def emit_static(out):
    check = capture_static()
    step, eqs = check.closing
    packed = Packed(check)
    refs, names = {}, []
    for idx, (key, f) in enumerate(eqs.items()):
        name = f"static{key}"
        refs[key] = f".eq {idx}", packed.declaration(out, name, f)
        names.append(name)
    target_scale = packed.declaration(out, "staticTarget", check.poly(step["target"]))
    scale = packed.closing(out, "staticCofactors", step, refs, target_scale)
    out.append(f"""def staticClosing : Certificate where
  arity := {packed.arity}
  equations := {lean_list(names)}
  nonzero := []
  target := some staticTarget
  tree := .identity {scale} staticCofactors""")
    # Change exactly one integer coefficient in the encoded source cofactors.
    idx = list(step["cofactors"]).index("T3")
    out.append(f"""def staticChanged : Certificate :=
  let changed := staticCofactors.modify {idx} fun (ref, p) =>
    (ref, p.modify 0 fun (c, m) => (Int.sub c 1, m))
  {{ staticClosing with tree := .identity {scale} changed }}""")


def emit_alt3(out):
    check = capture_alt3()
    split, eqs, hyps = check.factor_split
    assert list(hyps) == ["dl", "X0"]
    packed = Packed(check, [iv for _, iv in hyps.values()])
    # Keep precisely the equations needed by this subtree. The factor equation is new in each child.
    keys = [split["eq"]]
    branches = []
    for steps, (expr, _) in zip(split["branches"], split["factors"], strict=True):
        assert [s["op"] for s in steps] == ["drop_zero", "drop_zero", "keep", "unit"]
        keep, unit = steps[-2]["eqs"], steps[-1]
        branch_key = f"[{expr}=0]"
        assert branch_key in keep
        for k in keep:
            if k != branch_key and k not in keys:
                keys.append(k)
        branches.append((branch_key, keep, unit))

    gens = []
    scales = {}
    for idx, key in enumerate(keys):
        name = f"altEq{idx}"
        out.append(f"-- {key}")
        scales[key] = packed.declaration(out, name, eqs[key])
        gens.append(name)
    nonzero, hyprefs = [], {}
    for idx, (key, (h, _)) in enumerate(hyps.items()):
        name = f"altHyp{idx}"
        assert packed.declaration(out, name, h) == 1  # h*i-1 uses the source's own h
        nonzero.append(name)
        hyprefs["nonzero:" + key] = f".hyp {idx}", 1

    powers = []
    product = check.ctx.constant(1)
    product_scale = 1
    children = []
    for idx, ((expr, e), (branch_key, keep, unit)) in enumerate(zip(split["factors"], branches, strict=True)):
        name = f"altFactor{idx}"
        h = check.poly(expr)
        scales[branch_key] = packed.declaration(out, name, h)
        product *= h**e
        product_scale *= scales[branch_key]**e
        powers.append(f"({name}, {e})")

        # drop_zero has no effect on the selected equations. keep puts these in its listed order.
        indices = [len(keys) if k == branch_key else keys.index(k) for k in keep]
        refs = {k: (f".eq {i}", scales[k]) for i, k in enumerate(keep)}
        cname = f"altCofactors{idx}"
        scale = packed.closing(out, cname, unit, refs | hyprefs, 1)
        child = f"altChild{idx}"
        out.append(f"def {child} : Tree :=\n  .step (.keep {indices}) (.unit {scale} {cname})")
        children.append(child)

    ratio, rem = divmod(eqs[split["eq"]], product)
    assert not rem and ratio.is_constant() and ratio != 0
    alpha = rational(ratio.leading_coefficient()) * scales[split["eq"]] / product_scale
    out.append(f"""def altSplit : Certificate where
  arity := {packed.arity}
  equations := {lean_list(gens)}
  nonzero := {lean_list(nonzero)}
  target := none
  tree := .factors 0 {alpha.denominator} ({alpha.numerator}) {lean_list(powers)}
    {lean_list(children)}""")


def main():
    sources = "\n".join(f"{path} sha256 {digest}" for path, digest in DIGEST.items())
    out = [f"""module

public import QS.Defs.CertBranch

/-! Generated by lean/gen/cert_branch.py. M152 Proposition 2, closing identity, and
M155 alternative 3, the W0=0 factor split and its two unit leaves.
{sources}
Variable order is ring.vars in the JSON, with the active inverse symbols moved to the end
in hypothesis order for M155. Equations are the integer numerators of the branch inputs. -/

@[expose] public section

namespace QS.Cert.Branch.Examples"""]
    emit_static(out)
    emit_alt3(out)
    out.append("end QS.Cert.Branch.Examples")
    OUTPUT.write_text("\n\n".join(out) + "\n")
    print(f"{OUTPUT.name}: {OUTPUT.stat().st_size} bytes, sha256 {hashlib.sha256(OUTPUT.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
