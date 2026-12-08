"""M164 first test, step 0: export X84's eight cleared census polynomials (algebraic_centre.md, 'Varying ratio')
to brief/census8.txt, one Singular polynomial per line, in the order H30,W30,W31,H40,H41,H42,H43,H44.
Reads X84's own generator (position_samples.inputs), which also asserts that the conic (1) lies on all eight."""
import os; ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # the repository root
import sys, hashlib
sys.path.insert(0, ROOT + "/swarm/X84")
import position_samples as PS  # noqa: E402
pp = PS.inputs()
out = ROOT + "/swarm/M164/brief/census8.txt"
with open(out, "w") as fh:
    for k, p in pp.items():
        fh.write(k + " " + str(p).replace("**", "^") + "\n")
print("degrees", [(k, int(p.total_degree()), p.degrees(), len(p)) for k, p in pp.items()])
print("sha256", hashlib.sha256(open(out, "rb").read()).hexdigest())
