"""M167 pilot generator: writes self-contained Lean files (core checker + data + one check each).

Run from the repository root:  swarm/sw run M167 swarm/M167/pilot/gen.py
Inputs: swarm/M146/attach/rows (rows_chart.txt sha256 481d57c7...), swarm/M152/cert/static_M148_prop2.json.
Outputs: scratch/M167/gen_out/*.lean (regenerable; not in git).
"""
import hashlib
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROWS = ROOT / "swarm/M146/attach/rows"
OUT = ROOT / "scratch/M167/gen_out"   # regenerable, not in git (COMMON.md)
CORE = (Path(__file__).resolve().parent / "core_src.lean").read_text()
CORE_REC = (Path(__file__).resolve().parent / "core_rec2.lean").read_text()  # core_rec.lean: v1, 25% slower
sys.path.insert(0, str(ROWS))
import laurent  # noqa: E402

NAMES = laurent.ALL          # t c d a u v e + 14 constants
NV = len(NAMES)
LAUR = 3                     # t, c, d have Laurent exponents
CHUNK = 256
GUARD = sum(0xE0 << (8 * i) for i in range(NV))      # field >= 32 is invalid for an input
ONE = sum(16 << (8 * i) for i in range(LAUR))        # the monomial 1 at depth 1

assert hashlib.sha256((ROWS / "rows_chart.txt").read_bytes()).hexdigest() == \
    "481d57c755ffbd508d0554a00a93cf348301452b2a494715463c305a978a723d"


def code(ex, depth):
    m = 0
    for i, e in enumerate(ex):
        f = e + 16 * depth if i < LAUR else e
        assert 0 <= f < 256 and (i >= LAUR or f >= 1), (ex, depth)
        m |= f << (8 * i)
    return m


def encode(p, depth=1, check_input=True):
    """Laurent dict with Fraction coefficients -> (scale, sorted [(int, code)]), p = list/scale."""
    if not p:
        return 1, []
    s = math.lcm(*(c.denominator for c in p.values()))
    terms = sorted((int(c * s), code(ex, depth)) for ex, c in p.items())
    terms = sorted(((c, m) for c, m in terms), key=lambda t: t[1])
    if check_input and depth == 1:
        for _, m in terms:
            assert m & GUARD == 0
    return s, terms


def lit(terms):
    """Raw literals: no OfNat instance problems for the elaborator (11 s of typeclass inference at 2.6k terms)."""
    def coef(c):
        return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"
    return "[" + ", ".join(f"({coef(c)}, nat_lit {m})" for c, m in terms) + "]"


class LeanFile:
    def __init__(self, name, noncomp=False, core=None):
        self.name, self.noncomp, self.parts, self.data_terms = name, noncomp, [], 0
        self.core = core or CORE

    def data(self, name, terms):
        self.data_terms += len(terms)
        kw = "noncomputable def" if self.noncomp else "def"
        chunks = []
        for i in range(0, max(len(terms), 1), CHUNK):
            cn = f"{name}_{i // CHUNK}"
            chunks.append(cn)
            self.parts.append(f"{kw} {cn} : Poly :=\n  {lit(terms[i:i + CHUNK])}")
        self.parts.append(f"{kw} {name} : Poly := List.flatten [{', '.join(chunks)}]")

    def raw(self, s):
        self.parts.append(s)

    def write(self):
        OUT.mkdir(exist_ok=True)
        hb = ""
        if getattr(self, "heartbeats", None):
            hb = ("-- maxHeartbeats: the kernel check of a 10^6-product identity exceeds 200000 and 4000000\n"
                  "-- (cluster runs kernel_big, kernel_big2: timeouts after 157 s, 420 s); a finite cap, never 0.\n"
                  f"set_option maxHeartbeats {self.heartbeats}\n")
        body = self.core + "\nnamespace M167\n\nset_option profiler true\nset_option Elab.async false\n" + hb + "\n" + "\n\n".join(self.parts) + "\n\nend M167\n"
        (OUT / f"{self.name}.lean").write_text(body)
        return OUT / f"{self.name}.lean"


def P(*items):
    out = {}
    for it in items:
        out = laurent.add(out, it)
    return out


def S(c, p):
    return {k: v * F(c) for k, v in p.items()}


def mono(c=1, **ex):
    e = [0] * NV
    for k, x in ex.items():
        e[NAMES.index(k)] = x
    return {tuple(e): F(c)}


V = laurent.var
mul = laurent.mul

L = laurent.load(ROWS)
R = L.chart
FIELD = {x: L.field[x] for x in laurent.CHART}
S_D = math.lcm(*(c.denominator for p in FIELD.values() for c in p.values()))


def field_lines(lf, depth):
    """Emit field data (once) and fld<depth> : List FieldComp."""
    if not getattr(lf, "_field_done", False):
        for x in laurent.CHART:
            s, terms = encode(S(S_D, FIELD[x]))
            assert s == 1
            lf.data(f"D_{x}", terms)
        lf._field_done = True
    comps = []
    for i, x in enumerate(laurent.CHART):
        bias = 16 * depth if i < LAUR else 0
        comps.append(f"({8 * i}, {1 << (8 * i)}, {bias}, D_{x})")
    kw = "noncomputable def" if lf.noncomp else "def"
    lf.raw(f"{kw} fld{depth} : List FieldComp := [{', '.join(comps)}]")


# ---------------------------------------------------------------- linear identities
def linear_identity(name, items, method, spec=None, control=True, wmul=None, heartbeats=None):
    """items: list of (cofactor dict, operand), operand = ('row', key, poly) or ('D', key, poly).
    Checks Σ cofactor·operand = 0 after integerization. spec: dict var -> value applied to data
    (only for 'row' operands, a ring hom). wmul: extra factor multiplied into every cofactor."""
    lf = LeanFile(name, noncomp=(method != "native"), core=CORE_REC if method == "kernelrec" else CORE)
    lf.heartbeats = heartbeats
    ops = {}
    for q, (kind, key, poly) in items:
        if spec:
            poly = laurent.specialize(poly, spec)
            q = laurent.specialize(q, spec)
        ops.setdefault(key, poly)
    # verify the identity in Python first
    tot = {}
    for q, (kind, key, poly) in items:
        p = laurent.specialize(poly, spec) if spec else poly
        qq = laurent.specialize(q, spec) if spec else q
        if wmul:
            qq = mul(qq, wmul)
        tot = laurent.add(tot, mul(qq, L.D(p) if kind == "D" else p))
    assert tot == {}, f"{name}: identity fails in Python ({len(tot)} terms)"
    scales, names_in = {}, []
    for key, poly in ops.items():
        s, terms = encode(poly)
        scales[key] = s
        lf.data(key, terms)
        names_in.append(key)
    has_D = any(kind == "D" for _, (kind, _, _) in items)
    if has_D:
        field_lines(lf, 1)
        names_in += [f"D_{x}" for x in laurent.CHART]
    T = 3 if has_D else 2
    # integer cofactors: q·X = q·X'/den, X' the integer operand computed in Lean
    raw = []
    for q, (kind, key, poly) in items:
        qq = laurent.specialize(q, spec) if spec else q
        if wmul:
            qq = mul(qq, wmul)
        den = scales[key] * (S_D if kind == "D" else 1)
        raw.append(({k: v / den for k, v in qq.items()}, kind, key))
    N = math.lcm(*(c.denominator for qq, _, _ in raw for c in qq.values()))
    pairs, ctl_pairs, nprod = [], [], 0
    for j, (qq, kind, key) in enumerate(raw):
        depth = T - (2 if kind == "D" else 1)
        terms = sorted(((int(c * N), code(ex, depth)) for ex, c in qq.items()), key=lambda t: t[1])
        assert all(c * N == int(c * N) for c in qq.values())
        X = f"(derivD fld1 {key})" if kind == "D" else key
        Xc = f"(derivD fld1 (bump {key}))" if kind == "D" else f"(bump {key})"
        pairs.append(f"({lit(terms)}, {X})")
        ctl_pairs.append(f"({lit(terms)}, {Xc if j == 0 else X})")
        nprod += len(terms) * len(ops[key])
    tactic = "native_decide" if method == "native" else "decide +kernel"
    lf.raw("def bump : Poly → Poly\n  | [] => [(1, 0)]\n  | (c, m) :: ps => (c + 1, m) :: ps")
    plist = "[" + ", ".join(names_in) + "]"
    lf.raw(f"theorem {name}_pass : checkLin {GUARD} {plist}\n  [{', '.join(pairs)}] = true := by {tactic}")
    if control:
        lf.raw(f"theorem {name}_control : checkLin {GUARD} {plist}\n  [{', '.join(ctl_pairs)}] = false := by {tactic}")
    lf.raw(f"#print axioms {name}_pass")
    path = lf.write()
    return dict(file=path.name, data_terms=lf.data_terms, products=nprod,
                sizes={k: len(v) for k, v in ops.items()})


def theoremA():
    t, c, d, a, u, v = (V(x) for x in "tcdauv")
    ti = mono(1, t=-1)
    dlomG = mul(V("dl"), V("omG"))
    cd, cu, dv = mul(c, d), mul(c, u), mul(d, v)
    tau1 = P(S(-2, cd), cu, S(F(-1, 6), dlomG))
    tau2 = mul(ti, P(S(-4, cd), S(F(5, 2), cu), S(F(-1, 2), dv), S(F(-1, 2), dlomG)))
    tau3 = mul(mono(1, t=-2), P(S(-2, cd), S(2, cu), S(-1, dv), S(F(-1, 2), dlomG)))
    tau4 = mul(mono(1, t=-3), P(S(F(1, 2), cu), S(F(-1, 2), dv), S(F(-1, 6), dlomG)))
    one = mono(1)
    row = lambda k: ("row", k, R[k])  # noqa: E731
    Dr = lambda k: ("D", k, R[k])     # noqa: E731
    A1 = [(one, row("R4_H13")), (S(-4, ti), row("R3_H04")), (S(-1, mul(t, c)), row("R1_W12")),
          (tau1, row("R0_Xi"))]
    A2 = [(one, row("R5_H22")), (S(-6, mono(1, t=-2)), row("R3_H04")),
          (S(-1, P(c, S(F(1, 4), a))), row("R1_W12")), (S(-1, mul(t, c)), row("R2_W21")),
          (S(F(-1, 4), one), Dr("R1_W12")), (tau2, row("R0_Xi"))]
    A3 = [(one, row("R6_H31")), (S(-4, mono(1, t=-3)), row("R3_H04")),
          (S(-1, mul(ti, P(S(F(2, 3), c), S(F(2, 3), d), S(F(1, 6), a)))), row("R1_W12")),
          (S(-1, P(c, S(F(-1, 6), a))), row("R2_W21")),
          (S(F(-1, 6), ti), Dr("R1_W12")), (S(F(-1, 6), one), Dr("R2_W21")), (tau3, row("R0_Xi"))]
    A4 = [(one, row("R7_H40")), (S(-1, mono(1, t=-4)), row("R3_H04")),
          (S(-1, mul(mono(1, t=-2), P(S(F(1, 6), c), S(F(1, 6), d), S(F(1, 24), a)))), row("R1_W12")),
          (S(-1, mul(ti, P(S(F(1, 4), c), S(F(1, 4), d), S(F(-1, 24), a)))), row("R2_W21")),
          (S(F(-1, 24), mono(1, t=-2)), Dr("R1_W12")), (S(F(-1, 24), ti), Dr("R2_W21")), (tau4, row("R0_Xi"))]
    return A1, A2, A3, A4


def stored_D(items):
    """Replace ('D', k, p) operands by stored rows ('row', 'D'+k, D p)."""
    out = []
    for q, (kind, key, poly) in items:
        out.append((q, ("row", "D" + key, L.D(poly)) if kind == "D" else (kind, key, poly)))
    return out


LADDER = {  # specializations of identity A1 (ring homs: variables set to 0)
    "L2": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a", "v",
           "u", "dl"],
    "L25": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a", "v", "u"],
    "L3": ["hFFFF", "mFFF", "mFFG", "mFGG", "mGGG", "lFF", "lFG", "lGG", "omF", "hFF", "hF", "e", "a"],
    "L4": [],
}


def d_products(poly):
    """Number of term products in D(poly) = Σ_x ∂_x poly · D_x, as computed in Lean."""
    n = 0
    for i, x in enumerate(laurent.CHART):
        n += sum(1 for ex in poly if ex[i] != 0) * len(FIELD[x])
    return n


def d_ladder(method, sizes=(30, 100, 300, 1000, 2902)):
    """D(truncation of R1 to its first n terms in code order) against the stored D, computed in Python."""
    out = {}
    r1 = sorted(R["R1_W12"].items(), key=lambda kv: code(kv[0], 1))
    for n in sizes:
        tr = dict(r1[:n])
        nm = f"Dlad{n}_{method}"
        items = [(mono(1), ("D", "T", tr)), (mono(-1), ("row", "DT", L.D(tr)))]
        info = linear_identity(nm, items, method)
        info["D_products"] = d_products(tr)
        info["D_output_terms"] = len(L.D(tr))
        out[nm] = info
    return out


def d_chunked(k=3, method="kernelrec"):
    """D(R1) checked in k chunks with stored intermediates S_i = D(chunk_i), then Σ S_i = D(R1) stored:
    k + 1 theorems in one file; memory per theorem bounded by the chunk."""
    lf = LeanFile(f"Dchunk{k}_{method}", noncomp=True, core=CORE_REC)
    r1 = sorted(R["R1_W12"].items(), key=lambda kv: code(kv[0], 1))
    n = len(r1)
    parts = [dict(r1[i * n // k:(i + 1) * n // k]) for i in range(k)]
    field_lines(lf, 1)
    s1, t1 = encode(R["R1_W12"])
    lf.data("R1", t1)
    dr1 = L.D(R["R1_W12"])
    sd, td = encode(dr1)
    lf.data("DR1", td)
    lf.raw("def bump : Poly → Poly\n  | [] => [(1, 0)]\n  | (c, m) :: ps => (c + 1, m) :: ps")
    fl = "[" + ", ".join(f"D_{x}" for x in laurent.CHART) + "]"
    sums = []
    for i, part in enumerate(parts):
        sp, tp = encode(part)
        lf.data(f"T{i}", tp)
        si, ti = encode(L.D(part), depth=2, check_input=False)
        lf.data(f"S{i}", ti)
        # D'(T_i) = S_D sp D(part); S_i = si D(part)  =>  si·D'(T_i) − S_D·sp·S_i = 0
        g = math.gcd(si, S_D * sp)
        c1, c2 = si // g, (S_D * sp) // g
        lf.raw(f"theorem chunk{i}_pass : (allValid {GUARD} ({fl} ++ [T{i}]) && isNil (addP "
               f"(shiftP {c1} 0 (derivD fld1 T{i})) (shiftP ({-c2}) 0 S{i}))) = true := by decide +kernel")
        sums.append((si, f"S{i}"))
    # the split: Σ T_i / sp_i = R1 / s1
    sps = [encode(p)[0] for p in parts]
    M = math.lcm(*sps, s1)
    sterms = [f"shiftP {M // x} 0 T{i}" for i, x in enumerate(sps)] + [f"shiftP ({-(M // s1)}) 0 R1"]
    lf.raw(f"theorem split_pass : (allValid {GUARD} [R1] && isNil (sumAll [{', '.join(sterms)}])) = true := by decide +kernel")
    # Σ S_i / si = D(R1) = DR1 / sd ; DR1 at depth 1 is padded to depth 2 by ONE
    N = math.lcm(*(x for x, _ in sums), sd)
    terms = [f"shiftP {N // si} 0 {nm}" for si, nm in sums] + [f"shiftP ({-(N // sd)}) {ONE} DR1"]
    lf.raw(f"theorem sum_pass : (allValid {GUARD} [DR1] && isNil (sumAll [{', '.join(terms)}])) = true := by decide +kernel")
    ctl = [t.replace("DR1", "(bump DR1)") for t in terms]
    lf.raw(f"theorem sum_control : (isNil (sumAll [{', '.join(ctl)}])) = false := by decide +kernel")
    lf.write()
    return {f"Dchunk{k}_{method}": dict(chunks=[len(p) for p in parts], D_products=[d_products(p) for p in parts])}


def jets_chunked(limit=60000, ngroups=3):
    """R7jet with stored intermediates: every jet stored; each D-step checked in chunks of at most `limit`
    D products (stored partial results P); the jet-form assembly split into `ngroups` theorems with stored
    partial sums. One file, many theorems; the peak memory is the largest theorem's."""
    lf = LeanFile("R7jetC_kernelrec", noncomp=True, core=CORE_REC)
    JN = laurent.JETS
    jet = L.jet["R7_H40"]
    groups = {}
    for ex, c in jet.items():
        groups.setdefault(ex[NV:], {})[ex[:NV]] = c
    A, e, u, v = L.A, V("e"), V("u"), V("v")
    sig = {2: F(32)}
    val = {"r2": S(32, P(A, e)), "s2": S(32, P(A, S(-1, e)))}
    for j in range(2, 6):
        sig[j + 1] = sig[j] * S_D
        for h, w in (("r", u), ("s", v)):
            pp = val[f"{h}{j}"]
            val[f"{h}{j + 1}"] = P(S(S_D, L.D(pp)), S(S_D, mul(w, pp)))
    used = sorted({JN[i] for jm in groups for i, x in enumerate(jm) if x}, key=lambda n: (int(n[1]), n[0]))
    maxj = max(int(n[1]) for n in used)
    needed = [(h, j) for j in range(2, maxj) for h in "rs"
              if f"{h}{j + 1}" in used or any(f"{h}{k}" in used for k in range(j + 2, maxj + 1))]
    stored = sorted({f"{h}{j}" for h, j in needed} | {f"{h}{j + 1}" for h, j in needed} | set(used),
                    key=lambda n: (int(n[1]), n[0]))
    FS = {x: S(S_D, FIELD[x]) for x in laurent.CHART}
    for x in laurent.CHART:
        lf.data(f"D_{x}", encode(FS[x])[1])
    comps = [f"({8 * i}, {1 << (8 * i)}, {16 if i < LAUR else 0}, D_{x})" for i, x in enumerate(laurent.CHART)]
    lf.raw(f"noncomputable def fld1 : List FieldComp := [{', '.join(comps)}]")
    lf.raw("def bump : Poly → Poly\n  | [] => [(1, 0)]\n  | (c, m) :: ps => (c + 1, m) :: ps")
    G = GUARD
    ucode = {"r": code(tuple(1 if n == "u" else 0 for n in NAMES), 1),
             "s": code(tuple(1 if n == "v" else 0 for n in NAMES), 1)}
    info = {"steps": {}}

    def Dint(pp):  # D'(pp) with the integer field, as the kernel computes it
        out = {}
        for i, x in enumerate(laurent.CHART):
            dp = {}
            for ex, c in pp.items():
                if ex[i]:
                    k = list(ex); k[i] -= 1
                    dp[tuple(k)] = dp.get(tuple(k), 0) + c * ex[i]
            if dp:
                out = laurent.add(out, mul(dp, FS[x]))
        return out
    # stored jets, split into chunks where they enter a D step
    for nm in stored:
        sc, terms = encode(val[nm])
        assert sc == 1
        h, j = nm[0], int(nm[1])
        if (h, j) in needed:
            cuts, cur, acc = [], [], 0
            for t in terms:
                ex = None
                cur.append(t)
            # chunk by D products, in code order
            items = sorted(val[nm].items(), key=lambda kv: code(kv[0], 1))
            chunks, cur, acc = [], {}, 0
            for ex, c in items:
                w = sum(len(FIELD[x]) for i, x in enumerate(laurent.CHART) if ex[i])
                if acc + w > limit and cur:
                    chunks.append(cur); cur, acc = {}, 0
                cur[ex] = c; acc += w
            chunks.append(cur)
            names = []
            for ci, ch in enumerate(chunks):
                cn = f"{nm}c{ci}"
                lf.data(cn, encode(ch)[1])
                names.append(cn)
                pd = Dint(ch)
                lf.data(f"P{cn}", encode(pd, depth=2, check_input=False)[1])
            lf.raw(f"noncomputable def {nm} : Poly := List.flatten [{', '.join(names)}]")
            info["steps"][nm] = [d_products(ch) for ch in chunks]
            for cn in names:
                lf.raw(f"theorem d_{cn} : (allValid {G} [{cn}] && isNil (addP (derivD fld1 {cn}) "
                       f"(shiftP (-1) 0 P{cn}))) = true := by decide +kernel")
        else:
            lf.data(nm, terms)
    for h, j in needed:
        nm, nx = f"{h}{j}", f"{h}{j + 1}"
        ps = ", ".join(f"shiftP (-1) 0 P{nm}c{ci}" for ci in range(len(info["steps"][nm])))
        lf.raw(f"theorem step_{nx} : (allValid {G} [{nx}, {nm}] && isNil (sumAll [shiftP 1 {ONE} {nx}, {ps}, "
               f"shiftP (-{S_D}) {ucode[h]} {nm}])) = true := by decide +kernel")
    # assembly in groups with stored partial sums; everything at depth T = 1 + max #factors
    s_R, r7 = encode(R["R7_H40"])
    lf.data("R7", r7)
    keys = sorted(groups)
    T = 1 + max(sum(jm) for jm in keys)
    dens = []
    for k, jm in enumerate(keys):
        s_mu, terms = encode(groups[jm])
        lf.data(f"C{k}", terms)
        factors = [JN[i] for i, x in enumerate(jm) for _ in range(x)]
        dens.append((k, jm, s_mu, factors))
    N = math.lcm(*(int(s_mu * math.prod(int(sig[int(f[1])]) for f in fs)) for _, _, s_mu, fs in dens), s_R)
    entries, pyterms, cost = [], [], []
    for k, jm, s_mu, fs in dens:
        den = int(s_mu * math.prod(int(sig[int(f[1])]) for f in fs))
        kk = N // den
        expr, size = f"C{k}", len(groups[jm])
        term = S(kk * s_mu, groups[jm])
        c = 0
        for f in fs:
            fsz = len(val[f])
            expr = f"(mulP {f} {expr})" if fsz <= size else f"(mulP {expr} {f})"
            c += fsz * size
            size = fsz * size
            term = mul(term, val[f])
        entries.append(f"shiftP {kk} {(T - 1 - len(fs)) * ONE} {expr}")
        pyterms.append(term)
        cost.append(c + len(groups[jm]))
    # greedy split into ngroups by cost
    order = list(range(len(entries)))
    target = sum(cost) / ngroups
    grp, cur, acc = [], [], 0
    for i in order:
        if acc + cost[i] > target and cur and len(grp) < ngroups - 1:
            grp.append(cur); cur, acc = [], 0
        cur.append(i); acc += cost[i]
    grp.append(cur)
    partial = {}
    prev = None
    for gi, g in enumerate(grp):
        for i in g:
            partial = laurent.add(partial, pyterms[i])
        last = gi == len(grp) - 1
        body = [entries[i] for i in g]
        if prev:
            body.append(f"shiftP 1 0 {prev}")
        if last:
            body.append(f"shiftP ({-(N // s_R)}) {(T - 1) * ONE} R7")
            tot = laurent.add(partial, S(-(N // s_R) * s_R, R["R7_H40"]))
            assert tot == {}, f"assembly fails in Python: {len(tot)}"
            lf.raw(f"theorem assemble{gi} : (allValid {G} [R7] && isNil (sumAll [{', '.join(body)}])) = true := by decide +kernel")
            ctl = [b.replace(" R7", " (bump R7)") for b in body]
            lf.raw(f"theorem assemble_control : (isNil (sumAll [{', '.join(ctl)}])) = false := by decide +kernel")
        else:
            nm = f"A{gi}"
            lf.data(nm, encode(partial, depth=T, check_input=False)[1])
            body.append(f"shiftP (-1) 0 {nm}")
            lf.raw(f"theorem assemble{gi} : isNil (sumAll [{', '.join(body)}]) = true := by decide +kernel")
            prev = nm
    info["groups"] = [[cost[i] for i in g] for g in grp]
    lf.write()
    return {"R7jetC_kernelrec": info}


def jets_R7(method):
    """R7 in chart form = R7 in jet form with r2..r6, s2..s6 recomputed by r_{j+1} = D r_j + u r_j."""
    lf = LeanFile(f"R7jet_{method}", noncomp=(method != "native"),
                  core=CORE_REC if method == "kernelrec" else CORE)
    JN = laurent.JETS                       # r2 s2 r3 s3 ... r6 s6
    jet = L.jet["R7_H40"]
    groups = {}
    for ex, c in jet.items():
        groups.setdefault(ex[NV:], {})[ex[:NV]] = c
    # integer jets in Python, mirroring Lean: r2' = 32 (A + e), r_{j+1}' = D'(r_j') + 512 u r_j'
    A, e, u, v = L.A, V("e"), V("u"), V("v")
    sig = {2: F(32)}
    val = {"r2": S(32, P(A, e)), "s2": S(32, P(A, S(-1, e)))}
    for j in range(2, 6):
        sig[j + 1] = sig[j] * S_D
        for h, w in (("r", u), ("s", v)):
            p = val[f"{h}{j}"]
            val[f"{h}{j + 1}"] = P(S(S_D, L.D(p)), S(S_D, mul(w, p)))
    used = sorted({JN[i] for jm in groups for i, x in enumerate(jm) if x},
                  key=lambda n: (int(n[1]), n[0]))
    maxj = max(int(n[1]) for n in used)
    # data
    for x in laurent.CHART:
        s, terms = encode(S(S_D, FIELD[x]))
        assert s == 1
        lf.data(f"D_{x}", terms)
    for d in range(1, 6):
        comps = [f"({8 * i}, {1 << (8 * i)}, {16 * d if i < LAUR else 0}, D_{x})"
                 for i, x in enumerate(laurent.CHART)]
        lf.raw(f"{'noncomputable def' if lf.noncomp else 'def'} fld{d} : List FieldComp := [{', '.join(comps)}]")
    for h in "rs":
        s, terms = encode(val[f"{h}2"])
        assert s == 1
        lf.data(f"{h}2", terms)
    ucode = {"r": code(tuple(1 if n == "u" else 0 for n in NAMES), 1),
             "s": code(tuple(1 if n == "v" else 0 for n in NAMES), 1)}
    kw = "noncomputable def" if method != "native" else "def"
    for j in range(2, maxj):
        for h in "rs":
            if f"{h}{j + 1}" in used or any(f"{h}{k}" in used for k in range(j + 2, maxj + 1)):
                lf.raw(f"{kw} {h}{j + 1} : Poly := addP (derivD fld{j - 1} {h}{j}) "
                       f"(shiftP {S_D} {ucode[h]} {h}{j})")
    T = 1 + max(sum(x * (int(JN[i][1]) - 1) for i, x in enumerate(jm)) for jm in groups)
    s_R, r7 = encode(R["R7_H40"])
    lf.data("R7", r7)
    entries, py_total, datanames = [], {}, ["R7", "r2", "s2"] + [f"D_{x}" for x in laurent.CHART]
    dens = {}
    for k, (jm, cp) in enumerate(sorted(groups.items())):
        s_mu, terms = encode(cp)
        lf.data(f"C{k}", terms)
        datanames.append(f"C{k}")
        factors = [JN[i] for i, x in enumerate(jm) for _ in range(x)]
        den = s_mu
        for f in factors:
            den *= sig[int(f[1])]
        dens[k] = (den, factors, sum(int(f[1]) - 1 for f in factors) + 1, len(cp), s_mu)
    N = math.lcm(*(int(dd[0]) for dd in dens.values()), s_R)
    nprod = 0
    for k, (den, factors, depth, nterms, s_mu) in dens.items():
        kk = N // int(den)
        pad = (T - depth) * ONE
        expr = f"C{k}"
        size = nterms
        for f in factors:
            fs = len(val[f])
            expr = f"(mulP {f} {expr})" if fs <= size else f"(mulP {expr} {f})"
            nprod += fs * size
            size = fs * size
        entries.append(f"shiftP {kk} {pad} {expr}")
        # Python mirror of the same integer identity
        term = S(kk * s_mu, groups[sorted(groups)[k]])
        for f in factors:
            term = mul(term, val[f])
        py_total = laurent.add(py_total, term)
    entries.append(f"shiftP ({-(N // s_R)}) {(T - 1) * ONE} R7")
    py_total = laurent.add(py_total, S(-(N // s_R) * s_R, R["R7_H40"]))
    assert py_total == {}, f"jets identity fails in Python: {len(py_total)} terms"
    tactic = "native_decide" if method == "native" else "decide +kernel"
    lf.raw("def bump : Poly → Poly\n  | [] => [(1, 0)]\n  | (c, m) :: ps => (c + 1, m) :: ps")
    plist = "[" + ", ".join(datanames) + "]"
    body = ",\n    ".join(entries)
    lf.raw(f"theorem R7jet_{method}_pass : (allValid {GUARD} {plist} && isNil (sumAll [\n    {body}])) = true := by {tactic}")
    ctl = body.replace(" R7", " (bump R7)")
    lf.raw(f"theorem R7jet_{method}_control : (allValid {GUARD} {plist} && isNil (sumAll [\n    {ctl}])) = false := by {tactic}")
    lf.raw(f"#print axioms R7jet_{method}_pass")
    lf.write()
    dprod = sum(d_products({k: 1 for k in val[f"{h}{j}"]}) for h in "rs" for j in range(2, maxj)
                if f"{h}{j + 1}" in used or any(f"{h}{k}" in used for k in range(j + 2, maxj + 1)))
    return {f"R7jet_{method}": dict(data_terms=lf.data_terms, final_products=nprod, D_products=dprod,
                                    jets={n: len(val[n]) for n in used}, depth=T)}


def m152(method):
    cert = json.loads((ROOT / "swarm/M152/cert/static_M148_prop2.json").read_text())
    names = ("t", "c", "d", "a", "s", "m", "e") + laurent.CONST   # s, m take the slots of u, v
    st = {x["eq"]: x["value"] for x in cert["steps"] if x["op"] == "expect"}
    ident = [x for x in cert["steps"] if x["op"] == "identity"][0]
    par = lambda s: laurent._parse(s, names)  # noqa: E731
    tgt = laurent.add(par("-8*m^5*t^3*c^2*d"), par("-8*m^5*t^3*c*d^2"))   # -8 m^5 t^3 c d (c+d)
    assert ident["target"] == "-8*m^5*t^3*c*d*(c+d)"
    items = [(par(ident["cofactors"]["T5"]), ("row", "T5", par(st["T5"]))),
             (par(ident["cofactors"]["T3"]), ("row", "T3", par(st["T3"]))),
             (mono(-1), ("row", "TGT", tgt))]
    if method == "ring":
        return ring_file("M152_ring", items)
    return {f"M152_{method}": linear_identity(f"M152_{method}", items, method)}


def _tree(xs, op):
    """Balanced prefix tree `op (..) (..)`: avoids the infix `binop%` elaborator on long sums."""
    if len(xs) == 1:
        return xs[0]
    h = len(xs) // 2
    return f"({op} {_tree(xs[:h], op)} {_tree(xs[h:], op)})"


def ring_prefix_file(name, items, spec=None):
    """As ring_file, but the statement is written in prefix form (HAdd.hAdd / HMul.hMul / HPow.hPow),
    to separate the cost of `ring` from the cost of elaborating a long infix sum."""
    polys = []
    for q, (kind, key, poly) in items:
        p = laurent.specialize(poly, spec) if spec else poly
        qq = laurent.specialize(q, spec) if spec else q
        polys.append((qq, p))
    shifts, K = [], [0] * LAUR
    for qq, p in polys:
        a = [max(0, -min((ex[i] for ex in p), default=0)) for i in range(LAUR)]
        b = [max(0, -min((ex[i] for ex in qq), default=0)) for i in range(LAUR)]
        shifts.append(a)
        K = [max(K[i], a[i] + b[i]) for i in range(LAUR)]
    scale = math.lcm(*(c.denominator for qq, p in polys for c in list(qq.values()) + list(p.values())))

    def fmt(p, sh):
        out = []
        for ex, c in sorted(p.items()):
            ex = list(ex)
            for i in range(LAUR):
                ex[i] += sh[i]
            fs = [f"(HPow.hPow {NAMES[i]} ({x} : ℕ))" if x > 1 else NAMES[i] for i, x in enumerate(ex) if x]
            co = int(c)
            cs = f"({co} : R)" if co >= 0 else f"(-{-co} : R)"
            out.append(_tree([cs] + fs, "HMul.hMul"))
        return _tree(out, "HAdd.hAdd")
    lhs = []
    for (qq, p), a in zip(polys, shifts):
        sp = math.lcm(*(c.denominator for c in p.values()))
        lhs.append(f"(HMul.hMul {fmt(S(F(scale, sp), qq), [K[i] - a[i] for i in range(LAUR)])} {fmt(S(sp, p), a)})")
    src = ("import Mathlib.Tactic.Ring\n\nset_option autoImplicit false\nset_option profiler true\n"
           "set_option Elab.async false\nset_option maxRecDepth 100000\n"
           "-- maxHeartbeats: the pilot measures how far `ring` goes; 0 is not used, a large finite cap is.\n"
           "set_option maxHeartbeats 100000000\n\n"
           f"theorem {name}_stmt {{R : Type}} [CommRing R] ({' '.join(NAMES)} : R) :\n    "
           + _tree(lhs, "HAdd.hAdd") + " = 0 := by sorry\n\n"
           f"theorem {name}_pass {{R : Type}} [CommRing R] ({' '.join(NAMES)} : R) :\n    "
           + _tree(lhs, "HAdd.hAdd") + " = 0 := by ring\n")
    (OUT / f"{name}.lean").write_text(src)
    return {name: dict(file=f"{name}.lean")}


def ring_file(name, items, spec=None, wmul=None):
    """`ring` on Σ q_i · P_i = 0 over a commutative ring, made polynomial by monomial shifts."""
    polys = []
    for q, (kind, key, poly) in items:
        assert kind == "row"
        p = laurent.specialize(poly, spec) if spec else poly
        qq = laurent.specialize(q, spec) if spec else q
        if wmul:
            qq = mul(qq, wmul)
        polys.append((qq, p))
    # shifts: P_i * x^{a_i}, q_i * x^{K - a_i}
    shifts = []
    K = [0] * LAUR
    for qq, p in polys:
        a = [max(0, -min((ex[i] for ex in p), default=0)) for i in range(LAUR)]
        b = [max(0, -min((ex[i] for ex in qq), default=0)) for i in range(LAUR)]
        shifts.append(a)
        K = [max(K[i], a[i] + b[i]) for i in range(LAUR)]

    def fmt(p, sh):
        out = []
        for ex, c in sorted(p.items()):
            ex = list(ex)
            for i in range(LAUR):
                ex[i] += sh[i]
            assert c.denominator == 1 and min(ex) >= 0
            mon = "*".join(f"{NAMES[i]}^{x}" if x > 1 else NAMES[i] for i, x in enumerate(ex) if x)
            out.append(f"({int(c)})" + (f"*{mon}" if mon else ""))
        return " + ".join(out) if out else "0"
    scale = math.lcm(*(c.denominator for qq, p in polys for c in list(qq.values()) + list(p.values())))
    lhs = []
    nterms = 0
    for (qq, p), a in zip(polys, shifts):
        sp = math.lcm(*(c.denominator for c in p.values()))
        lhs.append(f"({fmt(S(F(scale, sp), qq), [K[i] - a[i] for i in range(LAUR)])}) * "
                   f"({fmt(S(sp, p), a)})")
        nterms += len(p)
    used = [n for n in NAMES]
    src = ("import Mathlib.Tactic.Ring\n\nset_option autoImplicit false\nset_option profiler true\n"
           "set_option Elab.async false\nset_option maxRecDepth 100000\n"
           "-- maxHeartbeats: the pilot measures how far `ring` goes; 0 is not used, a large finite cap is.\n"
           "set_option maxHeartbeats 100000000\n\n"
           f"theorem {name}_pass {{R : Type}} [CommRing R] ({' '.join(used)} : R) :\n    "
           + " +\n    ".join(lhs) + " = 0 := by ring\n")
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.lean").write_text(src)
    return {name: dict(file=f"{name}.lean", data_terms=nterms)}


def comppoly_file(name, items, spec=None):
    """The same polynomial identity in CompPoly's CMvPolynomial 21 ℤ (Std.ExtTreeMap of exponent vectors),
    decided by `decide +kernel`. Laurent exponents removed by monomial shifts as in ring_file."""
    polys = []
    for q, (kind, key, poly) in items:
        p = laurent.specialize(poly, spec) if spec else poly
        qq = laurent.specialize(q, spec) if spec else q
        polys.append((qq, p))
    shifts, K = [], [0] * LAUR
    for qq, p in polys:
        a = [max(0, -min((ex[i] for ex in p), default=0)) for i in range(LAUR)]
        b = [max(0, -min((ex[i] for ex in qq), default=0)) for i in range(LAUR)]
        shifts.append(a)
        K = [max(K[i], a[i] + b[i]) for i in range(LAUR)]
    scale = math.lcm(*(c.denominator for qq, p in polys for c in list(qq.values()) + list(p.values())))

    def fmt(p, sh):
        out = []
        for ex, c in sorted(p.items()):
            ex = list(ex)
            for i in range(LAUR):
                ex[i] += sh[i]
            assert c.denominator == 1 and min(ex) >= 0
            out.append(f"(#m[{', '.join(map(str, ex))}], {int(c)})")
        return "mk [" + ", ".join(out) + "]"
    defs, lhs, ctl, nterms = [], [], [], 0
    for j, ((qq, p), a) in enumerate(zip(polys, shifts)):
        sp = math.lcm(*(c.denominator for c in p.values()))
        defs.append(f"def q{j} : P := {fmt(S(F(scale, sp), qq), [K[i] - a[i] for i in range(LAUR)])}")
        pp = S(sp, p)
        defs.append(f"def p{j} : P := {fmt(pp, a)}")
        if j == 0:
            k0 = sorted(pp)[0]
            pp2 = dict(pp)
            pp2[k0] += 1
            defs.append(f"def p{j}bad : P := {fmt(pp2, a)}")
        lhs.append(f"q{j} * p{j}")
        ctl.append(f"q{j} * p{j}bad" if j == 0 else f"q{j} * p{j}")
        nterms += len(p)
    src = ("import CompPoly.Multivariate.Operations\nimport CompPoly.Multivariate.MvPolyEquiv\n\n"
           "set_option autoImplicit false\nset_option profiler true\nset_option Elab.async false\n"
           "-- maxHeartbeats: at 2.6k terms the data literals exceed the default 200000 (measured); a finite cap.\n"
           "set_option maxHeartbeats 4000000\n\n"
           "open CPoly\n\nabbrev P := CMvPolynomial 21 ℤ\n"
           "def mk (l : List (CMvMonomial 21 × ℤ)) : P := Lawful.fromUnlawful (Unlawful.ofList l)\n\n"
           + "\n".join(defs) +
           f"\n\ntheorem {name}_pass : {' + '.join(lhs)} = 0 := by decide +kernel\n"
           f"theorem {name}_control : ¬ ({' + '.join(ctl)} = 0) := by decide +kernel\n"
           f"#print axioms {name}_pass\n")
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.lean").write_text(src)
    return {name: dict(file=f"{name}.lean", data_terms=nterms)}


def main(which):
    log = {}
    A1, A2, A3, A4 = theoremA()
    if "comppoly" in which:
        for lvl in ("L2", "L3"):
            log.update(comppoly_file(f"CP_A1{lvl}", A1, spec={z: 0 for z in LADDER[lvl]}))
        log.update(comppoly_file("CP_A1L4", A1))
    if "dladder" in which:
        for method in ("kernelrec", "native"):
            log.update(d_ladder(method))
    if "dchunk" in which:
        log.update(d_chunked(3))
    if "jetsC" in which:
        log.update(jets_chunked())
    if "jets" in which:
        for method in ("kernelrec", "native"):
            log.update(jets_R7(method))
    if "m152" in which:
        for method in ("kernel", "kernelrec", "native", "ring"):
            log.update(m152(method))
    if "ring" in which:
        for lvl in ("L2", "L25", "L3"):
            log.update(ring_file(f"A1{lvl}_ring", A1, spec={z: 0 for z in LADDER[lvl]}))
        log.update(ring_file("A1L4_ring", A1))
    if "ringp" in which:
        for lvl in ("L2", "L25", "L3"):
            log.update(ring_prefix_file(f"A1{lvl}_ringp", A1, spec={z: 0 for z in LADDER[lvl]}))
        log.update(ring_prefix_file("A1L4_ringp", A1))
    if "ladder" in which:
        for lvl, zeros in LADDER.items():
            for method in ("kernel", "kernelrec", "native"):
                log[f"A1{lvl}_{method}"] = linear_identity(f"A1{lvl}_{method}", A1, method,
                                                           spec={z: 0 for z in zeros} or None)
    if "w5" in which:  # 10^5: identity A1 times w = 1 + a + u + v + e
        w = P(mono(1), V("a"), V("u"), V("v"), V("e"))
        for method in ("kernel", "kernelrec", "native"):
            log[f"A1w5_{method}"] = linear_identity(f"A1w5_{method}", A1, method, wmul=w)
    if "w50" in which:  # 10^6: identity A1 times w = (1 + a + u + v + e)(1 + dl + hF + hFF + omF + omG + lFF + lFG + lGG)
        w = mul(P(mono(1), V("a"), V("u"), V("v"), V("e")),
                P(mono(1), *(V(x) for x in ("dl", "hF", "hFF", "omF", "omG", "lFF", "lFG", "lGG"))))
        for method in ("kernelrec", "native"):
            log[f"A1w50_{method}"] = linear_identity(f"A1w50_{method}", A1, method, wmul=w, heartbeats=100000000)
    if "A234" in which:
        for nm, items in (("A2", A2), ("A3", A3), ("A4", A4)):
            for method in ("kernel", "kernelrec", "native"):
                log[f"{nm}D_{method}"] = linear_identity(f"{nm}D_{method}", items, method)
                log[f"{nm}S_{method}"] = linear_identity(f"{nm}S_{method}", stored_D(items), method)
    print(json.dumps(log, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:] or ["ladder"])
