"""Generate a scratch test for the application while ORCH checks the closed recurrence.

The only extra premise is the exact Boolean test, passed explicitly to
the four theorems using it. The inverse check is made in this test too.
Run from the root with swarm/sw run X296 swarm/X296/application.py.
"""
from pathlib import Path

root = Path("lean-pressure")
src = root / "QS/Proofs"
dst = root / "scratch/X296application.lean"
dst.parent.mkdir(exist_ok=True)
audit = Path("swarm/X296/audit.lean").read_text()
head = """module

public import QS.Statements.ClockCurveExclusion_witness
public import QS.Statements.PressureP6Rigidity_witness
public import QS.Defs.IndependentClock
public import QS.Lib.ClockQuadraticExample
import QS.Statements.IndependentClockExclusion_witness
import QS.Proofs.QuarticExampleHelix
import QS.Proofs.ClockQuadraticExampleInputs
import QS.Proofs.ClockQuadraticExampleClocks

public section

namespace QS.ClockQuadraticExample

"""
checks = (src / "ClockQuadraticExampleChecks.lean").read_text()
inverse = next(line for line in checks.splitlines() if line.startswith("theorem inverse"))
premise = " (rows : QS.ClockQuadraticExample.check = true)"
main = (src / "ClockQuadraticExample.lean").read_text().split("namespace QS.ClockQuadraticExample\n")[1]
main = main.replace("theorem moving :", "theorem moving" + premise + " :")
main = main.replace("theorem independent :", "theorem independent" + premise + " :")
main = main.replace(":= moving\n", ":= moving rows\n")
text = head + inverse + "\n" + main
for f in ("ClockCurveExclusion_witness", "PressureP6Rigidity_witness"):
    body = (src / (f + ".lean")).read_text().split("public theorem ")[1]
    body = body.replace(".proof :", ".proof" + premise + " :")
    body = body.replace(":= QS.ClockQuadraticExample.moving\n", ":= QS.ClockQuadraticExample.moving rows\n")
    body = body.replace(":= QS.ClockCurveExclusion_witness.proof\n", ":= QS.ClockCurveExclusion_witness.proof rows\n")
    text += "\ntheorem " + body
text += "\n" + audit[audit.index("#print axioms"):].replace(
    "#print axioms QS.ClockQuadraticExample.rows", "#check QS.ClockQuadraticExample.moving"
).replace("example (h", "example" + premise + " (h").replace("Example.independent⟩", "Example.independent rows⟩")
dst.write_text(text)
