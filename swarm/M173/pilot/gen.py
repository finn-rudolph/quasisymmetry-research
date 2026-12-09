"""M173 pilot P2/P3: write the Lean files of the measurements into scratch/M173/gen/.

Inputs (scratch, regenerable): scratch/M173/minors/*.json (export_minors.py), scratch/M173/sylv/inputs.json
(export_sylv.py). The core `core_det.lean` (kernel) or `core_det_src.lean` (native) is inlined into every file.
Every value the Lean check is meant to find is first computed here in Python (det mod p by flint; Sylvester
determinants by exact Bareiss in Python against Horner of the stored eliminant).

usage: python gen.py p2 <minor.json> [--native] [--control]
       python gen.py p3 <pair 3P_34|3P_45> <w0> <count> [--step s] [--per-theorem k] [--native] [--control]
       python gen.py p3k <pair> <K>          (Kronecker point w = 2^K, one determinant)
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / "scratch/M173/gen"
OUT.mkdir(parents=True, exist_ok=True)
CHUNK = 256
NC = ["noncomputable "]  # data defs: noncomputable for the kernel files, plain for native_decide


def lit_int(z):
    return f"Int.ofNat (nat_lit {z})" if z >= 0 else f"Int.negSucc (nat_lit {-z - 1})"


def chunked(name, typ, items, out):
    """defs name_0 .. name_k of at most CHUNK items, and name := List.flatten [...]"""
    parts = []
    for c in range(0, max(len(items), 1), CHUNK):
        nm = f"{name}_{c // CHUNK}"
        out.append(f"{NC[0]}def {nm} : List ({typ}) := [{', '.join(items[c:c + CHUNK])}]")
        parts.append(nm)
    out.append(f"{NC[0]}def {name} : List ({typ}) := List.flatten [{', '.join(parts)}]")


def header(native, hb=None):
    core = (HERE / ("core_det_src.lean" if native else "core_det.lean")).read_text()
    h = core.replace("end M173\n", "")
    h += "\nset_option profiler true\nset_option Elab.async false\n"
    if hb:
        h += ("-- maxHeartbeats: the kernel check of the largest instances exceeds the default 200000 "
              "(M167: the kernel obeys it); a finite cap.\n" f"set_option maxHeartbeats {hb}\n")
    return h


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def tac(native):
    return "native_decide" if native else "decide +kernel"


def p2(path, native, control, hb):
    d = json.loads(Path(path).read_text())
    M = d["matrix"]
    n = len(M)
    out = [header(native, hb), f"-- source {Path(path).name} sha256 {sha(path)}; det mod 65521 = {d['det_mod_65521']}"]
    rows = []
    for i, r in enumerate(M):
        items = [f"(nat_lit {j}, {lit_int(x)})" for j, x in enumerate(r) if x]
        chunked(f"row{i}", "Nat × Int", items, out)
        rows.append(f"row{i}")
    out.append(f"{NC[0]}def mat : List (List (Nat × Int)) := [{', '.join(rows)}]")
    nm = Path(path).stem
    meth = "native" if native else "kernel"
    assert d["det_mod_65521"] != 0
    out.append(f"theorem {nm}_{meth}_pass : nonsingModP 65521 {n} mat = true := by {tac(native)}")
    if control:
        # the last row replaced by the first: singular, the check must return false
        rows_c = rows[:-1] + [rows[0]]
        out.append(f"{NC[0]}def matc : List (List (Nat × Int)) := [{', '.join(rows_c)}]")
        out.append(f"theorem {nm}_{meth}_control : nonsingModP 65521 {n} matc = false := by {tac(native)}")
    out.append(f"#print axioms {nm}_{meth}_pass")
    out.append("end M173\n")
    f = OUT / f"P2_{nm}_{meth}{'_c' if control else ''}.lean"
    f.write_text("\n\n".join(out))
    print(f)


def bareiss_py(A):
    A = [r[:] for r in A]
    n = len(A)
    d = 1
    for k in range(n):
        a = A[k][k]
        if a == 0:
            return None
        for i in range(k + 1, n):
            h = A[i][k]
            for j in range(k + 1, n):
                num = a * A[i][j] - h * A[k][j]
                assert num % d == 0
                A[i][j] = num // d
        d = a
    return d


def sylv_py(fd, gd, w):
    fa = [sum(c * w ** e for e, c in enumerate(co)) for co in fd]
    gb = [sum(c * w ** e for e, c in enumerate(co)) for co in gd]
    m, n = len(fd) - 1, len(gd) - 1
    rows = [[0] * r + fa + [0] * (n - 1 - r) for r in range(n)] + [[0] * r + gb + [0] * (m - 1 - r) for r in range(m)]
    return rows


def p3(pair, ws, native, control, per, hb, tag):
    src = ROOT / "scratch/M173/sylv/inputs.json"
    d = json.loads(src.read_text())
    a, b = pair.split("_")
    fd = list(reversed(d["B"][a]))   # descending in U, each ascending in W0
    gd = list(reversed(d["B"][b]))
    R = d["R"][pair]
    m, n = len(fd) - 1, len(gd) - 1
    import flint
    for w in sorted(set(ws[:3] + ws[-1:])):
        A = sylv_py(fd, gd, w)
        if w < 2 ** 64:
            assert bareiss_py(A) is not None, f"zero pivot at w={w}"
        det = int(flint.fmpz_mat(A).det())
        assert det == sum(c * w ** e for e, c in enumerate(R)), f"det != R(w) at w={w}"
    out = [header(native, hb), f"-- source scratch/M173/sylv/inputs.json sha256 {sha(src)}; pair {pair}; m={m}, n={n}"]
    for nm, co in (("fd", fd), ("gd", gd)):
        names = []
        for i, c in enumerate(co):
            chunked(f"{nm}{i}", "Int", [lit_int(x) for x in c], out)
            names.append(f"{nm}{i}")
        out.append(f"{NC[0]}def {nm} : List (List Int) := [{', '.join(names)}]")
    chunked("R", "Int", [lit_int(x) for x in R], out)
    Rc = R[:-1] + [R[-1] + 1]
    if control:
        chunked("Rc", "Int", [lit_int(x) for x in Rc], out)
    meth = "native" if native else "kernel"
    nm = f"P3_{pair}_{tag}_{meth}"
    for t in range(0, len(ws), per):
        chunk = ws[t:t + per]
        out.append(f"theorem {nm}_pass{t // per} : sylvAll {m} {n} fd gd R [{', '.join(lit_int(w) for w in chunk)}] "
                   f"= true := by {tac(native)}")
    if control:
        out.append(f"theorem {nm}_control : sylvAll {m} {n} fd gd Rc [{lit_int(ws[0])}] = false := by {tac(native)}")
    out.append(f"#print axioms {nm}_pass0")
    out.append("end M173\n")
    f = OUT / f"{nm}{'_c' if control else ''}.lean"
    f.write_text("\n\n".join(out))
    print(f)


if __name__ == "__main__":
    args = sys.argv[1:]
    native = "--native" in args
    if native:
        NC[0] = ""
    control = "--control" in args
    hb = None
    if "--hb" in args:
        hb = int(args[args.index("--hb") + 1])
    if args[0] == "p2":
        p2(args[1], native, control, hb)
    elif args[0] == "p3":
        pair, w0, cnt = args[1], int(args[2]), int(args[3])
        step = int(args[args.index("--step") + 1]) if "--step" in args else 1
        per = int(args[args.index("--per-theorem") + 1]) if "--per-theorem" in args else cnt
        ws = [w0 + step * i for i in range(cnt)]
        p3(pair, ws, native, control, per, hb, f"w{w0}n{cnt}p{per}")
    elif args[0] == "p3k":
        pair, K = args[1], int(args[2])
        p3(pair, [2 ** K], native, control, 1, hb, f"K{K}")
