"""Verify data provenance and write the certificate change inventory. Run via swarm/sw run X118."""
import csv
from functools import cache
from hashlib import sha256
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEAN = ROOT / "lean"
OUT = Path(__file__).resolve().parent
BASE = "c617ed7"
sys.path.insert(0, str(LEAN))
import check
sys.path.insert(0, str(LEAN/"gen"))
from stored_io import graph_doc
from stored_sums import reject_vacuous


@cache
def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def old(path):
    proc = subprocess.run(["git", "show", BASE+":"+path.relative_to(ROOT).as_posix()],
                          cwd=ROOT, capture_output=True)
    return proc.stdout if proc.returncode == 0 else None


def revision(name):
    if name.startswith("NZeroC1"):
        if name.endswith(("Row0Accept","Row3Accept","Row6Accept")):
            return "E1, frozen seed and its scale at dl=1"
        return "E8, graph id; C1 group drops obsolete word table import"
    if name.startswith("NZeroVertex"):
        return "E2, 13 nonvacuous relations"
    if name.startswith("M152StaticM148Prop3") and name.endswith("ReductionAccept"):
        return "homogeneous root target, frozen branch check, explicit a=1 equality"
    if name.startswith("M152Static") and name.endswith("Weights"):
        return "weighted export correction, original M152 top bands on every source row"
    if name.startswith("M152Static") and name.endswith("ReductionAccept"):
        return "E8, same root-form numerators; imported weighted blocks regenerated"
    if name.startswith("NZeroC2Corrections"):
        return "E7, imported C2 multipliers give h times the five corrected C3 generators"
    return {
        "M164ConicRowsAccept":"E3, census rows in the three-generator conic ideal",
        "M164RowDivisionAccept":"E5, expose A30 as a factor for reuse; same pseudo-division",
        "M164LineDivisionAccept":"E4, line division imports step 3 norms and exposes q30/q41",
        "M164LineGCDAccept":"E5/E6, includes specialization, degree, remainder and both unit gcd factors",
        "M164Q30AtFiveAccept":"E5, degree-preserving specialization to gcd operand 1",
        "M164Q41AtFiveAccept":"E5, degree-preserving specialization to gcd operand 2",
        "M164A30RemainderAccept":"E5, step 2 A30 has canonical nonzero remainder of v-degree < 2 on the line",
        "M164EliminantGCDAccept":"E6, both gcd factors equal [1]",
    }.get(name, "E8, graph id only")


def audit():
    rows, errors = check.read_register(str(LEAN))
    files = check.project_files(str(LEAN))
    errors.extend(check.forbidden(str(LEAN),files))
    for rel, row in rows.items():
        if row["state"] == "frozen" and digest(LEAN/rel) != row["sha"]:
            errors.append("frozen hash "+rel)
    for rel in files:
        if check.dir_class(rel) in check.REGISTERED and rel not in rows:
            errors.append("unregistered "+rel)
    sources = set()
    own_data = 0
    changes = []
    for entry in (LEAN/"STATEMENTS.md").read_text().splitlines():
        if not entry.startswith("| `QS/") or not any(
                tag in entry for tag in ("| draft X106 |","| draft X118 |")):
            continue
        path = LEAN/entry.split("`")[1]
        assert path.stat().st_size < 2_000_000
        if path.parent.name == "Data":
            own_data += 1
            assert "output sha256 "+digest(path) in entry, path
        generated=[path] if path.parent.name=="Data" else []
        if path.parent.name=="Statements":
            generated=[path,LEAN/"QS/Proofs"/path.name]
        for module in generated:
            hashes = re.findall(r"^-- sha256 (.*) ([a-f0-9]{64})$",module.read_text(),re.M)
            assert hashes, path
            for name, value in hashes:
                assert digest(ROOT/name) == value, name
                sources.add(name)
        if path.parent.name == "Statements":
            assert graph_doc(path.stem,path.read_text()) == path.read_text(), path
            before = old(path)
            category = ("new" if before is None else
                        "docstring" if check.strip_lean(before.decode()).split()==check.strip_lean(path.read_text()).split()
                        else "statement")
            changes.append((path.stem, category, revision(path.stem),
                            entry.split("|")[3].split("; `swarm/sw run")[0].strip()))
    assert not errors, errors
    assert len(changes)==250 and own_data==410
    with (OUT/"statement_changes.tsv").open("w") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows([
            ("QS name (Statements/<name>.lean, Proofs/<name>.lean)","Lean source difference",
             "revision including data dependencies","source"),
            *sorted(changes)])
    print(f"Verified {len(rows)} register rows, {own_data} stored data outputs, "
          f"{len(sources)} unique source hashes and all frozen hashes. Forbidden-source scan passed.")

    for pairs in ([([],[(1,0)])], [([(1,0)],[(2,3)]),([(-1,0)],[(2,3)])],
                  [([(2,3)],[(1,0)]),([(-2,3)],[(1,0)])]*2):
        try:
            reject_vacuous("negative control",pairs)
        except ValueError:
            continue
        raise AssertionError("vacuous sum passed")
    print("Vacuity guard rejected zero, self-cancellation and repeated cancelling products.")

    changed = subprocess.check_output(["git","diff","--name-status",BASE,"HEAD","--","lean/QS/Data"],
                                      text=True,cwd=ROOT).splitlines()
    with (OUT/"data_changes.tsv").open("w") as f:
        table=csv.writer(f, delimiter="\t", lineterminator="\n")
        table.writerow(("change","data module","before sha256","after sha256"))
        for line in changed:
            op,name=line.split("\t")
            path=ROOT/name
            before=old(path)
            table.writerow((op,path.stem,sha256(before).hexdigest() if before else "-",
                            digest(path) if path.exists() else "-"))


if __name__ == "__main__":
    audit()
