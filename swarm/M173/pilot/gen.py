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
import sys as _sys
_sys.set_int_max_str_digits(0)
import math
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


def p2(path, native, control, hb, packed=False):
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
    meth = ("native" if native else "kernel") + ({"1": "Pk", "R": "PkR"}.get(packed, ""))
    fn = {"1": "nonsingModPk", "R": "nonsingModPkR"}.get(packed, "nonsingModP")
    assert d["det_mod_65521"] != 0
    out.append(f"theorem {nm}_{meth}_pass : {fn} 65521 {n} mat = true := by {tac(native)}")
    if control:
        # the last row replaced by the first: singular, the check must return false
        rows_c = rows[:-1] + [rows[0]]
        out.append(f"{NC[0]}def matc : List (List (Nat × Int)) := [{', '.join(rows_c)}]")
        out.append(f"theorem {nm}_{meth}_control : {fn} 65521 {n} matc = false := by {tac(native)}")
    out.append(f"#print axioms {nm}_{meth}_pass")
    out.append("end M173\n")
    f = OUT / f"P2_{nm}_{meth}{'_c' if control else ''}.lean"
    f.write_text("\n\n".join(out))
    print(f)


def packed_sim(M, p, n, k_stop):
    """the kernel's packed elimination (nonsingModPk) in Python: the packed rows after each step in k_stop"""
    W, s = 72, 49
    mu = (1 << 49) // p
    MQ = ((1 << (W - s)) - 1) * (((1 << (n * W)) - 1) // ((1 << W) - 1))
    rows = []
    for r in M:
        acc = 0
        for j, x in enumerate(r):
            if x:
                acc += (x % p) << (j * W)
        rows.append(acc)
    out = {}
    for step in range(n):
        piv, new = None, []
        for R in rows:
            h, T = R & ((1 << W) - 1), R >> W
            if piv is None:
                if h % p == 0:
                    new.append(T)
                else:
                    piv = (h, T)
            else:
                if h % p == 0:
                    new.append(T)
                else:
                    a, P = piv
                    V = a * T + (2 * p - h) * P
                    Q = ((V * mu) >> s) & MQ
                    new.append(V - Q * p)
        assert piv is not None
        rows = new
        if step + 1 in k_stop:
            out[step + 1] = rows
    return out


def packed_sim_R(M, p, n, k_stop):
    """the kernel's salted packed elimination (nonsingModPkR) in Python"""
    W, s = 72, 49
    mu = (1 << 49) // p
    MQ = ((1 << (W - s)) - 1) * (((1 << ((n + 1) * W)) - 1) // ((1 << W) - 1))
    rows = []
    for i, r in enumerate(M):
        acc = (i + 1) * 40503 % p
        for j, x in enumerate(r):
            if x:
                acc += (x % p) << ((n - j) * W)
        rows.append(acc)
    out = {}
    for step in range(n):
        ln = n - step
        piv, new = None, []
        for R in rows:
            h, T = R >> (ln * W), R & ((1 << (ln * W)) - 1)
            if piv is None:
                if h % p == 0:
                    new.append(T)
                else:
                    piv = (h, T)
            else:
                if h % p == 0:
                    new.append(T)
                else:
                    a, P = piv
                    V = a * T + (2 * p - h) * P
                    Q = ((V * mu) >> s) & MQ
                    new.append(V - Q * p)
        assert piv is not None
        rows = new
        if step + 1 in k_stop:
            out[step + 1] = rows
    return out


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


def hadamard_bits(fd, gd, w):
    """bits of N! c^N (Mathlib's Matrix.det_le), the bound the kernel checks"""
    A = sylv_py(fd, gd, w)
    N = len(A)
    c = max(abs(x) for r in A for x in r)
    return (math.factorial(N) * c ** N).bit_length()


def euclid_ok(fd, gd, R, w, M):
    """the kernel's resAtE in Python"""
    f = [sum(c * w ** e for e, c in enumerate(co)) for co in fd]
    g = [sum(c * w ** e for e, c in enumerate(co)) for co in gd]
    N = len(f) + len(g) - 2
    c = max(abs(x) for x in f + g)
    Rw = sum(c_ * w ** e for e, c_ in enumerate(R))
    if not math.factorial(N) * c ** N + abs(Rw) < M:
        return False
    f, g = [x % M for x in f], [x % M for x in g]
    F, C = 1, 1
    m, n = len(f) - 1, len(g) - 1
    while True:
        if n == 0:
            V = C * pow(g[0], m, M) % M
            break
        if m == 0:
            V = C * pow(f[0], n, M) % M
            break
        if m < n:
            C = C * (M - 1 if (m * n) % 2 else 1) % M
            f, g, m, n = g, f, n, m
            continue
        a, b = f[0], g[0]
        f = [(b * f[i] - a * (g[i] if i < len(g) else 0)) % M for i in range(1, m + 1)]
        F = F * pow(b, n, M) % M
        C = C * b * (M - 1 if n % 2 else 1) % M
        m -= 1
    return math.gcd(F, M) == 1 and V == Rw % M * F % M


def modM_ok(fd, gd, R, w, M):
    """the kernel's sylvAtM in Python"""
    A = sylv_py(fd, gd, w)
    N = len(A)
    c = max(abs(x) for r in A for x in r)
    Rw = sum(c_ * w ** e for e, c_ in enumerate(R))
    if not math.factorial(N) * c ** N + abs(Rw) < M:
        return False
    A = [[x % M for x in r] for r in A]
    F, k = 1, N - 1
    while k > 0:
        a, pr = A[0][0], A[0][1:]
        if math.gcd(a, M) != 1:
            return False
        F = F * pow(a, k - 1, M) % M
        A = [[(a * x + (M - r[0]) * y) % M for x, y in zip(r[1:], pr)] for r in A[1:]]
        k -= 1
    return A[0][0] == Rw % M * F % M


def p3(pair, ws, native, control, per, hb, tag, modM=False, allcheck=False, euclid=False):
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
    nm = f"P3{'E' if euclid else ('M' if modM else '')}_{pair}_{tag}_{meth}"
    if modM:
        # M odd, M > 2 (Hadamard bound of Syl(w) + |R(w)|) at the largest |w|: then det = R(w) iff equal mod M
        wmax = max(ws, key=abs)
        hb_bits = hadamard_bits(fd, gd, wmax)
        rb = abs(sum(c * wmax ** e for e, c in enumerate(R))).bit_length()
        K = int(max(hb_bits, rb)) + 3
        while not all(K % q for q in range(2, int(K ** 0.5) + 1)):
            K += 1
        M = 2 ** K - 1   # K prime: every prime factor of M is 1 mod 2K, so pivots share none in practice
        for w in (ws if allcheck else sorted(set(ws[:2] + ws[-1:]))):
            assert (euclid_ok if euclid else modM_ok)(fd, gd, R, w, M), f"mod-M check fails at w={w}"
        fn, arg = ("resAllE" if euclid else "sylvAllM"), f"{M} "
        out.append(f"-- M = 2^{K} - 1 (N! c^N {hb_bits} bits, |R(w)| {rb} bits at w = {wmax})")
    else:
        fn, arg = "sylvAll", ""
    for t in range(0, len(ws), per):
        chunk = ws[t:t + per]
        out.append(f"theorem {nm}_pass{t // per} : {fn} {arg}{m} {n} fd gd R [{', '.join(lit_int(w) for w in chunk)}] "
                   f"= true := by {tac(native)}")
    if control:
        out.append(f"theorem {nm}_control : {fn} {arg}{m} {n} fd gd Rc [{lit_int(ws[0])}] = false := by {tac(native)}")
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
        p2(args[1], native, control, hb, packed=("R" if "--salted" in args else ("1" if "--packed" in args else "")))
    elif args[0] == "p3":
        pair, w0, cnt = args[1], int(args[2]), int(args[3])
        step = int(args[args.index("--step") + 1]) if "--step" in args else 1
        per = int(args[args.index("--per-theorem") + 1]) if "--per-theorem" in args else cnt
        ws = [w0 + step * i for i in range(cnt)]
        p3(pair, ws, native, control, per, hb, f"w{w0}n{cnt}p{per}")
    elif args[0] == "p3m":
        pair, w0, cnt = args[1], int(args[2]), int(args[3])
        step = int(args[args.index("--step") + 1]) if "--step" in args else 1
        per = int(args[args.index("--per-theorem") + 1]) if "--per-theorem" in args else cnt
        ws = [w0 + step * i for i in range(cnt)]
        p3(pair, ws, native, control, per, hb, f"w{w0}n{cnt}p{per}", modM=True)
    elif args[0] == "p3e":
        pair, w0, cnt = args[1], int(args[2]), int(args[3])
        per = int(args[args.index("--per-theorem") + 1]) if "--per-theorem" in args else cnt
        ws = [w0 + i for i in range(cnt)]
        p3(pair, ws, native, control, per, hb, f"w{w0}n{cnt}p{per}", modM=True, euclid=True)
    elif args[0] == "p3all":
        # route A in full: the points w = 1 .. rowmax+1 of the pair (row-max degree bound), split into files of
        # <files> points, one theorem per point; every point checked in Python first
        pair, size = args[1], int(args[2])
        per = int(args[args.index("--per-theorem") + 1]) if "--per-theorem" in args else 1
        d = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())
        D = d["rowmax"][pair]
        ws = list(range(1, D + 2))
        for t in range(0, len(ws), size):
            p3(pair, ws[t:t + size], native, False, per, hb, f"all{t // size}", modM=True, allcheck=True,
               euclid="--euclid" in args)
    elif args[0] == "p2seg":
        # P2 packed in segments: checkpoints after the steps listed (comma-separated), one file per segment
        path, cps = args[1], [int(x) for x in args[2].split(",")]
        d = json.loads(Path(path).read_text())
        Mx = d["matrix"]
        n = len(Mx)
        salted = "--salted" in args
        sim = (packed_sim_R if salted else packed_sim)(Mx, 65521, n, set(cps))
        nm = Path(path).stem
        bounds = [0] + cps + [n]
        for i in range(len(bounds) - 1):
            k0, k1 = bounds[i], bounds[i + 1]
            out = [header(False, hb), f"-- source {Path(path).name} sha256 {sha(path)}; segment steps {k0}..{k1}"]
            if k0 == 0:
                rows = []
                for r_i, r in enumerate(Mx):
                    items = [f"(nat_lit {j}, {lit_int(x)})" for j, x in enumerate(r) if x]
                    chunked(f"row{r_i}", "Nat × Int", items, out)
                    rows.append(f"row{r_i}")
                out.append(f"noncomputable def mat : List (List (Nat × Int)) := [{', '.join(rows)}]")
            else:
                chunked("cpIn", "Nat", [f"nat_lit {x}" for x in sim[k0]], out)
            if k1 < n:
                chunked("cpOut", "Nat", [f"nat_lit {x}" for x in sim[k1]], out)
                if salted:
                    stmt = (f"segPkR0 65521 {n} {k1} mat cpOut" if k0 == 0
                            else f"segPkR 65521 {n} {k1 - k0} {n - k0} cpIn cpOut")
                else:
                    stmt = (f"segPk0 65521 {n} {k1} mat cpOut" if k0 == 0 else f"segPk 65521 {n} {k1 - k0} cpIn cpOut")
            else:
                stmt = f"segPk{'R' if salted else ''}Last 65521 {n} {k1 - k0} cpIn"
            out.append(f"theorem {nm}_seg{i}_pass : {stmt} = true := by decide +kernel")
            out.append(f"#print axioms {nm}_seg{i}_pass")
            out.append("end M173\n")
            f = OUT / f"P2S{'R' if salted else ''}_{nm}_seg{i}.lean"
            f.write_text("\n\n".join(out))
            print(f, f.stat().st_size)
    elif args[0] == "gcd":
        # kind 7's closing: S_i = R_i / W0^(L_i) coprime mod p, with p not dividing lc(S1)
        import flint
        src = ROOT / "scratch/M173/sylv/inputs.json"
        d = json.loads(src.read_text())
        R1, R2 = d["R"]["3P_34"], d["R"]["3P_45"]
        L1 = next(i for i, c in enumerate(R1) if c)
        L2 = next(i for i, c in enumerate(R2) if c)
        P = 65521
        g = flint.nmod_poly([c % P for c in R1[L1:]], P).gcd(flint.nmod_poly([c % P for c in R2[L2:]], P))
        assert g.degree() == 0 and R1[-1] % P != 0, "not coprime mod p"
        out = [header(native, hb), f"-- source scratch/M173/sylv/inputs.json sha256 {sha(src)}; L1 = {L1}, L2 = {L2}"]
        chunked("R1", "Int", [lit_int(x) for x in R1], out)
        chunked("R2", "Int", [lit_int(x) for x in R2], out)
        meth = "native" if native else "kernel"
        out.append(f"theorem gcd_{meth}_pass : coprimeModP {P} {L1} {L2} R1 R2 = true := by {tac(native)}")
        if control:
            out.append(f"theorem gcd_{meth}_control : coprimeModP {P} {L1} {L1} R1 R1 = false := by {tac(native)}")
        out.append(f"#print axioms gcd_{meth}_pass")
        out.append("end M173\n")
        f = OUT / f"GCD_{meth}{'_c' if control else ''}.lean"
        f.write_text("\n\n".join(out))
        print(f)
    elif args[0] == "p3k":
        pair, K = args[1], int(args[2])
        p3(pair, [2 ** K], native, control, 1, hb, f"K{K}")
