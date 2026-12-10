"""Export the terminal cofactor identities of the *existing* M152/1 and M155/1 trees.

Run: SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_closings.py
Optional positional arguments select certificate basenames. The original reader reconstructs
the exact equations at the terminal node of the named input. Only the Lean checker certifies
the emitted identities. No search for lifts, no changes to source certificates.
"""
import argparse
import importlib.util
import json
import math
import re
from fractions import Fraction
from pathlib import Path

from certfmt import encode, lean_poly
from stored_io import Modules, ROOT, ls


def reader(source):
    path = source.parent.parent / "check.py"
    spec = importlib.util.spec_from_file_location("stored_source", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.Checker


def ratio(c):
    return Fraction(int(c.p), int(c.q))


def module_name(source):
    return source.parents[1].name + "".join(s[0].upper() + s[1:] for s in re.findall(r"[A-Za-z0-9]+", source.stem))


def closing(check, step, eqs, nonzero, label, number, base, mods):
    cof = step["cofactors"]
    if isinstance(cof, str):
        data = json.loads((check.base / cof).read_text())
        cof = data[step.get("key", label)]
    eq_keys = [key for key in cof if not key.startswith("nonzero:")]
    hyps = [key.split(":", 1)[1] for key in cof if key.startswith("nonzero:")]
    invs = [nonzero[h][1] for h in hyps]
    # Only the inverse slots used by a cofactor are auxiliary. Give each its original
    # unscaled polynomial. Rescaling a hypothesis without rescaling its inverse is unsound.
    polynomial_names = [v for v in check.vars if v not in invs]
    order = [check.vars.index(v) for v in [*polynomial_names, *invs]]
    def terms(f):
        return encode({tuple(ex[i] for i in order): ratio(c) for ex, c in f.terms()}, depth=0)

    ds, refs, eq_list, nz_list = [], {}, [], []
    for i, key in enumerate(eq_keys):
        n = f"eq{i}"
        scale, p = terms(eqs[key])
        ds.append(f"-- {key}\n" + lean_poly(n, p))
        eq_list.append(n)
        refs[key] = (f".eq {i}", Fraction(1, scale))
    for i, key in enumerate(hyps):
        n = f"hyp{i}"
        f = nonzero[key][0]
        scale, p = terms(f)
        ds.append(f"-- {key}, inverse {invs[i]}\n" + lean_poly(n, p))
        nz_list.append(n)
        refs["nonzero:" + key] = (f".hyp {i}", Fraction(1))
        if scale != 1:
            raise ValueError(f"{label}: inverse coordinate of a rational nonzero needs rescaling")
    ident = step["op"] == "identity"
    target_scale, target = terms(check.poly(step["target"])) if ident else (1, [(1, 0)])
    if ident:
        ds.append(lean_poly("target", target))
    parts = []
    for key, txt in cof.items():
        den, p = terms(check.poly(txt))
        ref, factor = refs[key]
        factor *= Fraction(target_scale, den)
        parts.append((key, ref, [(c*factor, m) for c, m in p]))
    s = math.lcm(*(c.denominator for _, _, p in parts for c, _ in p))
    cofs = []
    for i, (key, ref, p) in enumerate(parts):
        n = "cof" + str(i)
        ds.append(f"-- Multiplier of {key}\n" + lean_poly(n, [(int(c*s), m) for c, m in p]))
        cofs.append(f"({ref}, {n})")
    ds.append(f"""def cert : Branch.Certificate where
  arity := {len(polynomial_names)}
  equations := {ls(eq_list)}
  nonzero := {ls(nz_list)}
  target := {"some target" if ident else "none"}
  tree := .{"identity" if ident else "unit"} {s} {ls(cofs)}""")
    mod = f"{base}Closing{number}"
    ns = "QS.Cert.Data." + mod
    hd = (f"@[expose] public section\n\nnamespace {ns}\n\nnoncomputable section\n\n"
          f"-- Source branch {label}\n-- Polynomial alphabet: {', '.join(polynomial_names)}\n"
          f"-- Inverse slots, in order: {', '.join(invs)}\n")
    end = f"\n\nend\n\nend {ns}"
    # Large families are split at polynomial declarations, without splitting any product identity.
    imports, batch, chunk = ["QS.Defs.CertBranch"], [], 0
    for d in ds:
        if batch and sum(map(len, batch)) + len(d) > 1_600_000:
            nm = f"{mod}Part{chunk}"
            mods.write("Data", nm, ["QS.Defs.CertBranch"], hd + "\n\n".join(batch) + end,
                       f"`{ns}` polynomial data", label)
            imports.append("QS.Data." + nm)
            chunk += 1
            batch = []
        batch.append(d)
    mods.write("Data", mod, imports, hd + "\n\n".join(batch) + end, f"`{ns}.cert`", label)
    print(mod, label, len(eq_keys), len(hyps), flush=True)
    return mod


def convert(source):
    cert = json.loads(source.read_text())
    base = module_name(source)
    input_dir = source.parent / cert["input"]["dir"]
    files = [source, source.parent.parent / "check.py"]
    files += [input_dir / f for f in cert["input"]["sha256"]]
    mods = Modules(__file__, [str(f.resolve().relative_to(ROOT)) for f in files])
    for name, h in cert["input"]["sha256"].items():
        assert mods.hashes[str((input_dir / name).resolve().relative_to(ROOT))] == h
    leaves = []
    class Export(reader(source)):
        def unit(self, st, eqs, nonzero, label):
            leaves.append(closing(self, st, eqs, nonzero, label, len(leaves), base, mods))
    check = Export(source)
    check.run()
    assert leaves, source
    st = base + "Closings"
    doc = f"{source.relative_to(ROOT)}, terminal polynomial obligations. The frozen checker accepts every listed closing."
    conditions = [f"Cert.Branch.check Cert.Data.{nm}.cert = true" for nm in leaves]
    mods.write("Statements", st, ["QS.Data." + nm for nm in leaves],
               f"@[expose] public section\n\nnamespace QS\n\n/-- {doc} -/\ndef {st} : Prop :=\n  " +
               " ∧\n  ".join(conditions) + "\n\nend QS", f"`QS.{st}`", doc)
    proofs = [f"private theorem leaf{i} : {c} := by decide +kernel" for i,c in enumerate(conditions)]
    parts = ", ".join(f"leaf{i}" for i in range(len(proofs)))
    proof = "leaf0" if len(leaves) == 1 else "⟨" + parts + "⟩"
    mods.write("Proofs", st, ["QS.Statements." + st], "namespace QS\n\n" + "\n\n".join(proofs) +
               f"\n\npublic theorem {st}.proof : {st} := {proof}\n\nend QS", "", "")
    mods.register()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names", nargs="*")
    args = ap.parse_args()
    all_paths = sorted((ROOT / "swarm").glob("M15[25]/cert/*.json"))
    selected = [p for p in all_paths if not args.names or p.stem in args.names]
    assert not set(args.names) - {p.stem for p in selected}, args.names
    for source in selected:
        convert(source)


if __name__ == "__main__":
    main()
