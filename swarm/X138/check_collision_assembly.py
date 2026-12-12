"""Prepare a local kernel check of the final proof given its 38 cluster-checked leaves.

swarm/sw run X138 swarm/X138/check_collision_assembly.py
swarm/sw lean X138 lake env lean scratch/X138ProofFromInputs.lean
"""

import re
from pathlib import Path


LEAN = Path(__file__).resolve().parents[2] / "lean"
PROOFS = LEAN / "QS/Proofs"
PREFIX = "NineRowsGenericFibre"
NUMERIC = [f"{PREFIX}{kind}{case}" for kind in ("Coefficients", "Divided")
           for case in ("K135", "G135", "G123")]


def prepare():
    names_and_types = []
    for module in NUMERIC:
        source = (PROOFS / f"{module}.lean").read_text()
        entries = re.findall(r"^theorem (\w+) : (.*?) := by decide \+kernel$", source, re.M)
        assert len(entries) == source.count("\ntheorem ")
        names_and_types.extend(entries)
    assert len(names_and_types) == len({name for name, _ in names_and_types}) == 38

    aggregate, collision, main = (PROOFS / f"{PREFIX}{suffix}.lean" for suffix in
                                  ("CollisionComparisons", "Collision", ""))
    replaced = {f"QS.Proofs.{name}" for name in [*NUMERIC, aggregate.stem, collision.stem]}
    imports = []
    bodies = []
    for path in (aggregate, collision, main):
        source = path.read_text()
        for module in re.findall(r"^(?:public )?import (\S+)$", source, re.M):
            if module not in replaced and module not in imports:
                imports.append(module)
        section = re.search(r"^(?:@\[expose\] )?public section$", source, re.M)
        assert section
        bodies.append(source[section.start():])

    # A section hypothesis supplies exactly the facts normally imported from the six modules.
    fields = "".join(f"  {name} : {typ}\n" for name, typ in names_and_types)
    names = " ".join(name for name, _ in names_and_types)
    context = (f"class NumericalResults : Prop where\n{fields}\n"
               f"export NumericalResults ({names})\n\n")
    variable = "variable [numeric : NumericalResults]\ninclude numeric\n\n"
    anchor = "theorem collision_comparisons"
    assert bodies[0].count(anchor) == 1
    bodies[0] = bodies[0].replace(anchor, context + variable + anchor)
    anchor = "/-- The 19 C1 coefficient"
    assert bodies[1].count(anchor) == 1
    bodies[1] = bodies[1].replace(anchor, variable + anchor)
    anchor = "open TStar TStar.Grading\n"
    assert bodies[2].count(anchor) == 1
    bodies[2] = bodies[2].replace(anchor, anchor + "\n" + variable)
    anchor = "QS.NineRowsGenericFibre.proof : QS.NineRowsGenericFibre"
    assert bodies[2].count(anchor) == 1
    bodies[2] = bodies[2].replace(anchor, "QS.NineRowsGenericFibre.proofFromNumericalResults "
                                         "[NumericalResults] : QS.NineRowsGenericFibre")

    source = ("module\n\n" + "".join(f"public import {name}\n" for name in imports) +
              "\n" + "\n\n".join(bodies))
    source += ("\n#print axioms QS.NineRowsGenericFibre.proofFromNumericalResults\n"
               "#print axioms QS.NineRowsGenericFibreProof.rowCoefficientCheck\n"
               "#print axioms QS.NineRowsGenericFibreProof.quadraticCheck\n")
    destination = LEAN / "scratch/X138ProofFromInputs.lean"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(source)
    print(f"Prepared the proof of the frozen statement with {len(names_and_types)} numerical hypotheses.")


if __name__ == "__main__":
    prepare()
