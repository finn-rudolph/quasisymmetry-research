"""First test (M152 brief writer): how large are the stored cofactors of X75's alternative-2 unit identities?

Runs X75's alt2_certificate.py unchanged, but replaces its certify_unit by a version that also measures the lift
cofactor matrix A (number of terms, characters of string(A), largest coefficient in bits).
Run: SW_CORES=0-7 swarm/sw run M152 swarm/M152/brief/cofactor_sizes_alt2.py
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "X75"))
sys.path.insert(0, str(ROOT))
from qslib import singular
import alt2_certificate as M

rows = []

def certify_unit(label, variables, polynomials):
    script = singular.ring(0, variables) + "\nideal I = " + ",\n".join(polynomials) + ";\n"
    script += "ideal target=1; matrix A=lift(I,target); matrix product=matrix(I)*A;\n"
    script += "int nt=0; int i; for(i=1;i<=nrows(A);i++){nt=nt+size(A[i,1]);}\n"
    script += "int ni=0; for(i=1;i<=ncols(I);i++){ni=ni+size(I[i]);}\n"
    script += singular.emit("unit", "product[1,1]==1")
    script += singular.emit("terms", "nt")
    script += singular.emit("inputterms", "ni")
    script += singular.emit("chars", "size(string(A))")
    script += singular.emit("inputchars", "size(string(I))")
    r = singular.run(script, timeout=600)
    if not r.ok:
        raise RuntimeError(f"{label}: {r.summary()} {r.error_lines}")
    assert r.value("unit") == "1"
    line = (f"{label}: {len(polynomials)} generators in {len(variables)} variables; input {r.value('inputterms')} terms, "
            f"{r.value('inputchars')} chars; cofactors {r.value('terms')} terms, {r.value('chars')} chars; {r.summary()}")
    rows.append(line)
    print(line, flush=True)

M.certify_unit = certify_unit
M.first_coefficients()
M.zero_chart()
M.nonzero_chart()
print("DONE", len(rows), "unit identities measured")
