"""Export M152's eight static charts into the frozen weighted-block checker, in source order.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_weighted.py
The source of each comparison is the substituted, Laurent-normalized residual. Stored expect
polynomials are used where available. Otherwise the input specifies the weight slice itself.
"""
import argparse
import json
from fractions import Fraction
import math

from certfmt import encode
from cert_place import poly, weight
from stored_closings import module_name, ratio, reader
from stored_io import Modules, ROOT, ls


def pack(f):
    return encode({e: ratio(c) for e, c in f.terms()}, depth=0)


def emit(source):
    cert = json.loads(source.read_text())
    base = module_name(source) + "Weights"
    inputs = cert["input"]
    paths = [source, source.parents[1] / "check.py",
             *((source.parent / inputs["dir"] / f).resolve() for f in inputs["sha256"])]
    mods = Modules(__file__, [str(p.relative_to(ROOT)) for p in paths])
    items = [i for i in cert["residuals"] if "weights" in i]
    expects = {s["eq"]: s["value"] for s in cert["steps"] if s["op"] == "expect"}
    done = []
    block_counts = []

    class Export(reader(source)):
        def top_form(self, f, w):
            top, form = super().top_form(f, w)
            item = items[len(done)]
            label = item["name"]
            if label in expects:
                assert form == self.poly(expects[label]), (base, label, "M152 expect")
            ws = [ratio(w[n]) if n in w else 0 for n in self.vars]
            k = math.lcm(*(v.denominator for v in ws))
            ws = [int(k * v) for v in ws]
            scaled = k * ratio(top)
            assert scaled.denominator == 1 and scaled == k * Fraction(item["top_weight"])
            # weight(ws, code) may be a FLINT fmpz. Compare two integers: its
            # mixed equality with Fraction can be false even at the same value.
            degree = scaled.numerator
            ps = [(self.vars.index(a), self.vars.index(b)) for a,b in cert["chart"]["inverse_pairs"]]
            den, terms = pack(f)
            mod = base + label
            ns = "QS.Cert.Data." + mod
            hd = (f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert.Place\nnoncomputable section\n\n"
                  f"-- Source {source.name}, {label} = {item['expr']}, weights multiplied by {k}.\n"
                  f"-- Alphabet: {', '.join(self.vars)}.\n\n")
            end = "\n\nend\n\nend " + ns
            imports = ["QS.Defs.CertWeighted"]
            chunks = []
            selected = []
            for i in range(0, len(terms), 96):
                block = terms[i:i + 96]
                band = [(c,m) for c,m in block if weight(ws,m) == degree]
                selected.extend(band)
                chunks.append(f"def band{i//96} : Poly × Poly :=\n  ({poly(den,block)}, {poly(den,band)})")
            fd,ft = pack(form)
            assert ft and [(c*fd,m) for c,m in selected] == [(c*den,m) for c,m in ft], (
                base, label, "exported bands disagree with the source's complete top form")
            prefix = mod + "Part"
            # Group many short polynomial declarations into a module.
            for start in range(0, len(chunks), 40):
                part = prefix + str(start//40)
                mods.write("Data", part, ["QS.Defs.CertWeighted"], hd + "\n\n".join(chunks[start:start+40]) + end,
                           f"`{ns}.band{start}` and following blocks", f"{source.name}, {label}")
                imports.append("QS.Data." + part)
            value = (f"def cert : WeightedBlocks where\n  weights := {ls(ws)}\n  inverses := {ls(ps)}\n"
                     f"  degree := {degree}\n  blocks := {ls('band'+str(i) for i in range(len(chunks)))}\n"
                     f"  form := {poly(*pack(form))}")
            mods.write("Data", mod, imports, hd + value + end, f"`{ns}.cert`", f"{source.name}, {label}")
            done.append(mod)
            block_counts.append(len(chunks))
            print(mod, len(terms), len(form), flush=True)
            return top, form

    check = Export(source)
    check.load_inputs()
    check.make_ring()
    check.chart_static(cert["chart"])
    check.residuals()
    assert len(done) == len(items)
    tests = [f"Cert.Place.checkBlocks Cert.Data.{mod}.cert = true" for mod in done]
    mods.write("Statements", base, ["QS.Data."+s for s in done],
               "@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {source.name}. Each substituted residual has the listed highest-weight component. -/\n"
               f"def {base} : Prop :=\n  " + " ∧\n  ".join(tests) + "\n\nend QS", f"`QS.{base}`", source.name)
    if max(block_counts)>40:  # at least one row spans multiple generated data modules
        quarter=(max(block_counts)+3)//4
        goals=", ".join("?_" for _ in tests)
        body=(f"namespace QS\n\n-- Each residual checks its header, four portions of the stored block list, "
              "and the complete sum.\n-- The constituent kernel reductions share the declaration's elaboration budget.\n"
              "set_option maxHeartbeats 3000000 in\n"
              f"public theorem {base}.proof : {base} := by\n  refine ⟨{goals}⟩\n  all_goals\n"
              "    apply Cert.Place.checkBlocks_of_bands\n    · decide +kernel\n"
              f"    · apply Cert.Place.all_of_take_drop {2*quarter}\n"
              f"      all_goals apply Cert.Place.all_of_take_drop {quarter} <;> decide +kernel\n"
              "    · decide +kernel\n\nend QS")
        mods.write("Proofs",base,["QS.Statements."+base],body,"","",proof_imports=["QS.Lib.CertWeightedReplay"])
    else:
        facts = [f"private theorem row{i} : {t} := by decide +kernel" for i,t in enumerate(tests)]
        proof = "⟨" + ", ".join("row"+str(i) for i in range(len(facts))) + "⟩"
        mods.write("Proofs", base, ["QS.Statements."+base], "namespace QS\n\n" + "\n\n".join(facts) +
                   f"\n\npublic theorem {base}.proof : {base} := {proof}\n\nend QS", "", "")
    mods.register()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*")
    args = parser.parse_args()
    for p in sorted((ROOT/"swarm/M152/cert").glob("static*.json")):
        if not args.names or p.stem in args.names:
            emit(p)
