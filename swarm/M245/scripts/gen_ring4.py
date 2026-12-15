"""M245 degree four (b = 0, tilt law): the atoms w4, n4, l4 and the curl coefficients of R30, R42, R43 as polynomials
in the generators of RankRowsRing3 plus the jets g_n = D^n f3, WITHOUT the relation w·iw = 1; the comparison of
R42, R43 with M232's Data.r42, Data.r43 modulo R20 = 0 (f_n = D^(n-1) fd2) and R30 = 0 (g1 = -iw init30 / 3,
g_n = D^(n-1) g1) and w·iw = 1. Stage 1 (this file, `check`): the sympy identities and the sizes."""
import json
import re
import sys
from pathlib import Path
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr

ROOT = Path(__file__).resolve().parents[3]
LP = ROOT / "lean-pressure"
SRC3 = ROOT / "swarm/M245/scripts/gen_ring3.py"
src = SRC3.read_text()
part1 = src.split("# --- independent check")[0]
part2 = src.split("# ---------------------------------------------------------------- Lean emission")[1].split(
    "\nelem = ")[0]
g = {"__file__": str(SRC3), "__name__": "gen_ring3_part"}
exec(part1, g)
exec(part2, g)
w, v, s, X, Y, F, Hs = g["w"], g["v"], g["s"], g["X"], g["Y"], g["F"], g["Hs"]
ch, ce, cj, cd3, ca3, cI, P, P1, A1 = (g[k] for k in "ch ce cj cd3 ca3 cI P P1 A1".split())
N = g["N"]
G = sp.symbols(f"g0:{N}")
GENS = g["GENS"] + list(G)
CONSTS, ATOM, ORDER3 = g["CONSTS"], g["ATOM"], list(g["ORDER"])
OK = set(GENS) | set(CONSTS)
D3 = g["D"]


def D(e):
    e = sp.expand(e)
    r = D3(e)
    for n in range(N - 1):
        r += sp.diff(e, G[n]) * G[n + 1]
    assert sp.diff(e, G[N - 1]) == 0
    return sp.expand(r)


g["NAME"].update({"w₄": "W4", "n₄": "N4", "l₄": "L4"})


def ev4(lean):
    t = lean.replace("deriv (d.f 3) l", "g1").replace("d.f 3 l", "g0")
    t = g["tr"](t)
    ns = {"w": w, "v": v, "s": s, "Ds_": g["Ds"], "f0": F[0], "f1": F[1], "x0": X[0], "y0": Y[0], "g0": G[0],
          "g1": G[1], "ch": ch, "ce": ce, "cj": cj, "cd3": cd3, "ca3": ca3, "cI": cI, "P": P, "P1": P1, "A1": A1}
    ns.update({f"H{a}{b}": Hs[a, b] for (a, b) in Hs})
    for k, e in ATOM.items():
        ns["A_" + k] = e
        ns["DA_" + k] = D(e)
    e = sp.expand(parse_expr(t, local_dict=ns))
    bad = e.free_symbols - OK
    assert not bad, bad
    return e


S4 = json.loads((ROOT / "swarm/M245/scripts/stage4.json").read_text())
ORDER4 = []
for k in ["W4_40", "W4_31", "W4_22", "W4_13", "W4_04"]:
    ATOM[k] = ev4(S4[k.replace("W4", "w₄")]); ORDER4.append(k)
for k in ["N4_40", "N4_31", "N4_22", "N4_13", "N4_04"]:
    ATOM[k] = ev4(S4[k.replace("N4", "n₄")]); ORDER4.append(k)
area = {ij: ev4(S4[f"A₄_{ij}"]) for ij in ("30", "21", "12", "03")}
ATOM["L4_31"] = area["30"]; ATOM["L4_22"] = sp.expand(area["21"] / 2)
ATOM["L4_13"] = sp.expand(area["12"] / 3); ATOM["L4_04"] = sp.expand(area["03"] / 4)
ORDER4 += ["L4_31", "L4_22", "L4_13", "L4_04"]
CURL = {"E2B3_30": "E₂B₃_30", "E1B3_21": "E₁B₃_21", "E2B4_22": "E₂B₄_22", "E1B4_13": "E₁B₄_13",
        "E2B4_13": "E₂B₄_13", "E1B4_04": "E₁B₄_04"}
for k, key in CURL.items():
    ATOM[k] = ev4(S4[key]); ORDER4.append(k)
for k in ORDER4:
    print(k, len(sp.Add.make_args(ATOM[k])), file=sys.stderr)

INIT30 = sp.expand(3 * ATOM["E2B3_30"] - ATOM["E1B3_21"])
R30 = sp.expand(INIT30 + 3 * w * G[1])
R42 = sp.expand(2 * ATOM["E2B4_22"] - 3 * ATOM["E1B4_13"])
R43 = sp.expand(ATOM["E2B4_13"] - 4 * ATOM["E1B4_04"])

# --- M232's data
data = (LP / "QS/Data/RankMixedRowData.lean").read_text()


def body(name):
    m = re.search(rf"^def {name} \(c : [^\n]*:=\n(.*?)\n\n", data, re.S | re.M)
    return m.group(1)


def parse_data(t):
    t = " ".join(t.split()).replace("algebraMap ℝ R ", "")
    t = re.sub(r"\((-?\d+(?: / \d+)?) : ℝ\)", r"(\1)", t)
    t = re.sub(r"\(c\.higher (\d) (\d)\)", r"H\1\2", t)
    t = re.sub(r"c\.higher (\d) (\d)", r"H\1\2", t)
    for a, b in (("c.P₁", "P1"), ("c.A₁", "A1"), ("c.d₃", "cd3"), ("c.a₃", "ca3"), ("c.e", "ce"),
                 ("c.h", "ch"), ("c.j", "cj"), ("c.I", "cI"), ("c.P", "P")):
        t = t.replace(a, b)
    t = re.sub(r"\(x (\d)\)", r"X\1", t)
    t = re.sub(r"\(y (\d)\)", r"Y\1", t)
    t = re.sub(r"\biw\b", "v", t)
    t = re.sub(r"\bm\b", "(-s)", t)
    t = re.sub(r"\bf\b", "f0", t)
    t = t.replace("^", "**")
    assert "c." not in t and "ℝ" not in t, t
    ns = {"w": w, "v": v, "s": s, "f0": F[0], "ch": ch, "ce": ce, "cj": cj, "cd3": cd3, "ca3": ca3, "cI": cI,
          "P": P, "P1": P1, "A1": A1}
    ns.update({f"X{n}": X[n] for n in range(N)})
    ns.update({f"Y{n}": Y[n] for n in range(N)})
    ns.update({f"H{a}{b}": Hs[a, b] for (a, b) in Hs})
    e = sp.expand(parse_expr(t, local_dict=ns))
    assert e.free_symbols <= OK, e.free_symbols - OK
    return e


def chunked(name):
    names = re.findall(rf"^def ({name}_\d+) ", data, re.M)
    return sp.expand(sum(parse_data(body(n)) for n in names)), names


FD2 = parse_data(body("fd2"))
r42, R42N = chunked("r42")
r43, R43N = chunked("r43")
L_ = {ch: 1, cj: 0, cd3: 0}
FD = {1: FD2}
GD = {1: sp.expand((-v * INIT30 / 3).subs(L_))}
for tab in (FD, GD):
    for n in range(2, N):
        try:
            tab[n] = sp.expand(D(tab[n - 1]).subs(L_))
        except AssertionError:
            break


def modwv(e):
    q, r = sp.div(sp.Poly(sp.expand(e), *GENS), sp.Poly(w * v - 1, *GENS))
    return q.as_expr(), r.as_expr()


RESULT = {}
for nm, lhs, rhs in (("r42", R42, r42), ("r43", R43, r43)):
    diff = sp.expand((lhs - rhs).subs(L_))
    GS = [n for n in range(1, N) if diff.has(G[n])]
    print(nm, "g-jets:", GS, "g0:", diff.has(G[0]), file=sys.stderr)
    # peel the g-jets (their substitutes contain f-jets), then the f-jets
    Sg = sp.symbols(f"sg1:{N}")
    Tf = sp.symbols(f"tf1:{N}")
    Pt = diff
    for n in sorted(GS, reverse=True):
        Pt = sp.expand(Pt.subs(G[n], GD[n] + Sg[n - 1]))
    FS = [n for n in range(1, N) if Pt.has(F[n])]
    print(nm, "f-jets after g substitution:", FS, file=sys.stderr)
    for n in sorted(FS, reverse=True):
        Pt = sp.expand(Pt.subs(F[n], FD[n] + Tf[n - 1]))
    C = {}
    rest = Pt
    for z in [Sg[n - 1] for n in sorted(GS)] + [Tf[n - 1] for n in sorted(FS)]:
        lower = sp.expand(rest.subs(z, 0))
        C[z] = sp.expand(sp.cancel((rest - lower) / z))
        rest = lower
    P0 = rest
    print(nm, "P0 has g0:", P0.has(G[0]), file=sys.stderr)
    q, r = modwv(P0)
    print(nm, "= r mod (R20, R30, w·iw = 1):", r == 0, "cofactor terms:", len(sp.Add.make_args(q)),
          {str(z): len(sp.Add.make_args(c)) for z, c in C.items()}, file=sys.stderr)
    assert r == 0
    back = {Sg[n - 1]: G[n] - GD[n] for n in GS}
    back.update({Tf[n - 1]: F[n] - FD[n] for n in FS})
    Cb = {}
    for n in GS:
        Cb[f"hG{n}"] = sp.expand(C[Sg[n - 1]].subs(back, simultaneous=True))
    for n in FS:
        Cb[f"hF{n}"] = sp.expand(C[Tf[n - 1]].subs(back, simultaneous=True))
    RESULT[nm] = (q, Cb, GS, FS)

# =============================================================== Lean emission (stage 2)
EMIT = "emit" in sys.argv
if not EMIT and "final" not in sys.argv and "emit2" not in sys.argv:
    sys.exit(0)
lean_const = g["lean_const"]


def gen_ring4(x):
    if x == w: return "gw d J"
    if x == v: return "gv d J"
    if x == s: return "gs d J"
    for n in range(N):
        if x == X[n]: return f"gx d hJ {n}"
        if x == Y[n]: return f"gy d hJ {n}"
        if x == F[n]: return f"gF d hJ {n}"
        if x == G[n]: return f"gG d hJ {n}"
    raise ValueError(x)


def gen_real4(x):
    if x == w: return "d.K ↑p"
    if x == v: return "(d.K ↑p)⁻¹"
    if x == s: return "d.s ↑p"
    if x == X[0]: return "d.L₀ ↑p"
    if x == Y[0]: return "(d.τ ↑p - d.c.I)"
    if x == F[0]: return "d.f 2 ↑p"
    if x == G[0]: return "d.f 3 ↑p"
    for n in range(1, N):
        if x == X[n]: return f"ev p (gx d hreg.isOpen {n})"
        if x == Y[n]: return f"ev p (gy d hreg.isOpen {n})"
        if x == F[n]: return f"ev p (gF d hreg.isOpen {n})"
        if x == G[n]: return f"ev p (gG d hreg.isOpen {n})"
    raise ValueError(x)


def lean_poly4(e, ctx, sep="\n    + "):
    e = sp.expand(e)
    if e == 0:
        return "0"
    out = []
    for mon, c in sp.Poly(e, *GENS).terms():
        fac = []
        for x, k in zip(GENS, mon):
            if k:
                base = gen_ring4(x) if ctx == "ring" else gen_real4(x)
                fac.append(f"{base} ^ {k}" if k > 1 else base)
        cst = lean_const(c)
        out.append(" * ".join(([f"cst J ({cst})"] if ctx == "ring" else [f"({cst})"]) + fac))
    return sep.join(out)


def summands(st):
    out, cur, depth, i = [], "", 0, 0
    st = st.strip()
    while i < len(st):
        ch_ = st[i]
        if ch_ in "([":
            depth += 1
        elif ch_ in ")]":
            depth -= 1
        if depth == 0 and (st.startswith(" + ", i) or st.startswith(" - ", i)):
            out.append(cur)
            cur = "-" if st[i + 1] == "-" else ""
            i += 3
            continue
        cur += ch_
        i += 1
    out.append(cur)
    return out


NAME = g["NAME"]
SIZE = {k: len(sp.Add.make_args(e)) for k, e in ATOM.items()}


def cost(term):
    c = 1
    for m in re.finditer(r"(deriv \()?coeff \((\w+) d\) (\d) (\d)", term):
        k = f"{NAME[m.group(2)]}_{m.group(3)}{m.group(4)}"
        c *= SIZE.get(k, 1) * (3 if m.group(1) else 1)
    return c


def groups(form, limit=2500):
    gs, cur, cc = [], [], 0
    for tm in summands(form):
        ct = cost(tm)
        if cur and cc + ct > limit:
            gs.append(cur)
            cur, cc = [], 0
        cur.append(tm)
        cc += ct
    if cur:
        gs.append(cur)
    res = []
    for grp in gs:
        sstr = grp[0]
        for tm in grp[1:]:
            sstr += (" - " + tm[1:]) if tm.startswith("-") else (" + " + tm)
        res.append(sstr)
    return res


# definitions of the degree <= 3 atoms (from RankRowsRing3Elem)
E3 = (LP / "QS/Lib/RankRowsRing3Elem.lean").read_text()
BASE = [k for k in ORDER3 if k not in ("E2B3", "E1B3")]
DEFS = {k: re.findall(rf"^def (e{k}(?:_\d+)?) ", E3, re.M) for k in BASE}
PUSH4 = (g["PUSH"] + ", δ_gG, ev_gG0 hreg hb p, map_zero")
TGT4 = {}
FIRST4 = {}
for i, j in [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)]:
    TGT4[f"W4_{i}{j}"] = f"coeff (w₄ d) {i} {j}"; FIRST4[f"W4_{i}{j}"] = f"rw [cf_w₄_{i}{j} hb p]"
    TGT4[f"N4_{i}{j}"] = f"coeff (n₄ d) {i} {j}"; FIRST4[f"N4_{i}{j}"] = f"rw [cf_n₄_{i}{j} hb p]"
for (i, j), (a, b), dv in (((3, 1), (3, 0), 1), ((2, 2), (2, 1), 2), ((1, 3), (1, 2), 3), ((0, 4), (0, 3), 4)):
    TGT4[f"L4_{i}{j}"] = f"coeff (l₄ d) {i} {j}"
    FIRST4[f"L4_{i}{j}"] = f"simp only [cf_l₄_{i}{j}, cf_A₄_{a}{b} hb]"
for k, key in CURL.items():
    ij = key[-2:]
    TGT4[k] = f"coeff (d.E{key[1]} (d.before {dict(zip('₃₄', '34'))[key[3]]})) {ij[0]} {ij[1]}"
    FIRST4[k] = f"rw [cf_{key} hb p]"
FORM4 = {}
for k in ORDER4:
    if k.startswith("L4"):
        a, b = {"31": "30", "22": "21", "13": "12", "04": "03"}[k[3:]].__iter__()
        FORM4[k] = S4[f"A₄_{a}{b}"]
    else:
        FORM4[k] = S4[{"W4": "w₄", "N4": "n₄"}.get(k[:2], "") + k[2:] if k[:2] in ("W4", "N4") else CURL[k]]
SCALE = {"L4_31": 1, "L4_22": 2, "L4_13": 3, "L4_04": 4}

HEAD = """module

{imports}
import Mathlib.Tactic.Ring

/-! M245. {doc} Generated by `swarm/M245/scripts/gen_ring4.py` (sympy normal forms in the generators of
`RankRowsRing3`/`RankRowsRing4`, without the relation `w · iw = 1`; each printed coefficient of `RankRowsCoeff4` is
split into sums of bounded size, each with its own `Rep` lemma closed by `ring`); every lemma is proved here. -/

@[expose] public section

namespace QS.RankRows

open QS.Pressure QS.RankOne QS.PressureRowModel QS.RankDisk

noncomputable section

set_option linter.unusedSimpArgs false
set_option linter.unusedVariables false
set_option linter.unusedTactic false

variable {{d : Data}} {{J : Set ℝ}}

"""


def emit_atoms(keys, done):
    txt = ""
    for k in keys:
        parts = groups(FORM4[k])
        pnames = []
        allnames = []
        for pi_, gstr in enumerate(parts):
            e = ev4(gstr)
            pt = sp.Poly(e, *GENS).terms() if e != 0 else []
            base = f"e{k}_p{pi_}"
            chunks = []
            for c0 in range(0, len(pt), 30):
                part = sum(sp.Mul(cf, *[gg**ee for gg, ee in zip(GENS, mon)]) for mon, cf in pt[c0:c0 + 30])
                nm = f"{base}_{c0 // 30}"
                chunks.append(nm)
                txt += f"def {nm} (d : Data) (hJ : IsOpen J) : smooth J :=\n    {lean_poly4(part, 'ring')}\n\n"
            txt += (f"def {base} (d : Data) (hJ : IsOpen J) : smooth J :=\n    " +
                    (" + ".join(f"{n} d hJ" for n in chunks) if chunks else "0") + "\n\n")
            rev = []
            for b in BASE + done:
                rev.append(f"← rep_e{b} hreg hric hb p")
                rev.append(f"← RankDisk.Rep.deriv hreg.isOpen (rep_e{b} hreg hric hb) p")
            rev += ["← ev_gF1 hreg hb p", "← ev_gG1 hreg hb p", "hric p p.2", "hb", "Pi.add_apply", "Pi.mul_apply",
                    "Pi.one_apply", "Pi.ofNat_apply", "zero_mul", "sub_zero"]
            unfold = [n for b in BASE for n in DEFS[b]] + [n for b in done for n in DEFS[b]] + [base] + chunks
            txt += ("set_option maxHeartbeats 8000000 in -- one `ring` over a substituted part of a degree-four "
                    "coefficient (about 10^3 monomials)\n")
            txt += f"""theorem rep_{base} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep ({base} d hreg.isOpen) (fun l => {gstr}) := fun p => by
  try simp only [{", ".join(rev)}]
  simp only [{", ".join(unfold)}, {PUSH4}]
  ring

"""
            pnames.append(base)
            allnames += [base] + chunks
        sc = SCALE.get(k)
        body = " + ".join(f"{n} d hJ" for n in pnames)
        if sc and sc != 1:
            body = f"cst J (1 / {sc}) * ({body})"
        txt += f"def e{k} (d : Data) (hJ : IsOpen J) : smooth J :=\n    {body}\n\n"
        reps = ", ".join(f"rep_{n} hreg hric hb p" for n in pnames)
        txt += f"""theorem rep_e{k} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (e{k} d hreg.isOpen) ({TGT4[k]}) := fun p => by
  {FIRST4[k]}
  simp only [e{k}, map_add, map_mul, ev_cst, {reps}]
  try ring

"""
        DEFS[k] = [f"e{k}"] + allnames
        done.append(k)
    return txt


if EMIT:
    done = []
    A_KEYS = [k for k in ORDER4 if k[:2] in ("W4", "N4", "L4")] + ["E2B3_30", "E1B3_21"]
    txtA = HEAD.format(imports="public import QS.Lib.RankRowsRing4\npublic import QS.Lib.RankRowsRing3Elem",
                       doc="**The degree-four solves `w₄, n₄, ℓ₄` and the row `R₃₀`** (`b = 0`) as differential "
                           "polynomials; `eR30` represents `R₃₀`.")
    txtA += emit_atoms(A_KEYS, done)
    txtA += """/-- `R₃₀ = 3 E₂(before 3)₃₀ - E₁(before 3)₂₁ + 3K Df₃`. -/
def eR30 (d : Data) (hJ : IsOpen J) : smooth J :=
  cst J 3 * eE2B3_30 d hJ - eE1B3_21 d hJ + cst J 3 * gw d J * gG d hJ 1

theorem rep_eR30 (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep (eR30 d hreg.isOpen) (d.row 3 0) := fun p => by
  rw [row_three_zero hb p]
  simp only [eR30, map_add, map_sub, map_mul, ev_cst, ev_gw hreg p, ev_gG1 hreg hb p,
    rep_eE2B3_30 hreg hric hb p, rep_eE1B3_21 hreg hric hb p]

end

end QS.RankRows
"""
    (LP / "QS/Lib/RankRowsRing4Elem.lean").write_text(txtA)
    doneA = list(done)
    for mod, keys, row, rdef, rlemma in (
            ("RankRowsRing42Elem", ["E2B4_22", "E1B4_13"], "R₄₂",
             "cst J 2 * eE2B4_22 d hJ - cst J 3 * eE1B4_13 d hJ", "row_four_two p"),
            ("RankRowsRing43Elem", ["E2B4_13", "E1B4_04"], "R₄₃",
             "eE2B4_13 d hJ - cst J 4 * eE1B4_04 d hJ", "row_four_three p")):
        done = list(doneA)
        txt = HEAD.format(imports="public import QS.Lib.RankRowsRing4Elem",
                          doc=f"**The curl coefficients of `{row}`** (`b = 0`) as differential polynomials.")
        txt += emit_atoms(keys, done)
        nm = "eR42" if "42" in mod else "eR43"
        rr = "d.row 4 2" if "42" in mod else "d.row 4 3"
        txt += f"""def {nm} (d : Data) (hJ : IsOpen J) : smooth J := {rdef}

theorem rep_{nm} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep ({nm} d hreg.isOpen) ({rr}) := fun p => by
  rw [{rlemma}]
  simp only [{nm}, map_sub, map_mul, ev_cst, {", ".join(f"rep_e{k} hreg hric hb p" for k in keys)}]

end

end QS.RankRows
"""
        (LP / f"QS/Lib/{mod}.lean").write_text(txt)
    json.dump({k: v for k, v in DEFS.items()}, open(ROOT / "swarm/M245/scripts/defs4.json", "w"), ensure_ascii=False)
    print("emitted elements", file=sys.stderr)

# =============================================================== final module (stage 3)
if "final" in sys.argv:
    DEFS.update(json.load(open(ROOT / "swarm/M245/scripts/defs4.json")))
    PUSHF = ("map_zero, " + g["PUSH"] + ", δ_gG, ev_gG0 hreg hb p, δ_ofNat, Derivation.map_one_eq_zero, δ_alg, "
             "AlgHom.commutes, map_one, Algebra.algebraMap_self_apply")
    U30 = ", ".join(DEFS["E2B3_30"] + DEFS["E1B3_21"])

    def point(nm, row, rdata, rnames, ukeys):
        q, Cb, GS, FS = RESULT[nm]
        hs = ""
        for n in FS:
            hs += f"""  have hF{n} := congrArg (ev p) (gF_eq_iter hreg hric hb hL he h20 {n - 1})
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, efd2, Data.fd2,
    {PUSHF}] at hF{n}
"""
        for n in GS:
            hs += f"""  have hG{n} := congrArg (ev p) (gG_eq_iter hreg hric hb h30 {n - 1})
  simp only [Function.iterate_succ_apply', Function.iterate_zero_apply, eGD1, eI30, {U30},
    {PUSHF}] at hG{n}
"""
        locs = " ".join([f"hF{n}" for n in FS] + [f"hG{n}" for n in GS]) + " ⊢"
        unfold = ", ".join(n for k in ukeys for n in DEFS[k])
        lc = [f"({lean_poly4(q, 'real')}) * hK"] + [f"({lean_poly4(c, 'real')}) * {h}" for h, c in Cb.items()]
        return f"""set_option maxHeartbeats 100000000 in -- one `linear_combination` over about 10^4 monomials
/-- `{row}` after `R₂₀ = R₃₀ = 0`, at a point of the open set. -/
theorem {nm}_point (hL : d.c.InL) (he : d.c.e ≠ 0) (hreg : d.RegularOn J) (hric : d.RiccatiOn J)
    (h20 : ∀ l ∈ J, d.row 2 0 l = 0) (h30 : ∀ l ∈ J, d.row 3 0 l = 0) (p : J) :
    d.row 4 {nm[2]} p = Data.{nm} d.c (w d p) (w d p)⁻¹ (m d p) (d.f 2 p) (xj d p) (yj d p) := by
  have hL' := hL
  obtain ⟨hh, hb, hj, _, hd⟩ := hL'
  have hd3 := hd he
  have hK : d.K p * (d.K p)⁻¹ = 1 := mul_inv_cancel₀ (K_ne hreg p)
{hs}  rw [← rep_e{rdata} hreg hric hb p]
  simp only [Data.{nm}, {", ".join("Data." + r for r in rnames)}, Algebra.algebraMap_self_apply, w, m,
    xj_ev hreg p, yj_ev hreg p, ev_gx0 hreg p, ev_gy0 hreg p]
  simp only [e{rdata}, {unfold}, {PUSHF}]
  simp only [hh, hj, hd3] at {locs}
  linear_combination {(chr(10) + "    + ").join(lc)}
"""

    final = f"""module

public import QS.Proofs.RankMixedJets
public import QS.Lib.RankRowsRing42Elem
public import QS.Lib.RankRowsRing43Elem
public import QS.Proofs.RankMixedLowThreeOne
import QS.Proofs.RankMixedLowThree
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! M245. **`RankMixed.Row4Reduced`** (degree four of 14).

`R₄₂`, `R₄₃` (`RankRowsRing42Elem.rep_eR42`, `RankRowsRing43Elem.rep_eR43`, curl coefficients of `before 4` for
`b = 0`) are compared with M232's `Data.r42`, `Data.r43` at each point of the open set, modulo the prescriptions
`Df₂ = fd₂` (from `R₂₀ = 0`, `gF_eq_iter`) and `Df₃ = -init₃₀ / (3K)` (from `R₃₀ = 0`, `gG_eq_iter`) with their
derivatives, and `K K⁻¹ = 1`; `f₃` cancels. The multipliers come from sympy (`swarm/M245/scripts/gen_ring4.py`,
which writes this file). -/

@[expose] public section

namespace QS.RankMixed

open QS.Pressure QS.RankOne QS.PressureRowModel QS.RankDisk QS.RankRows

noncomputable section

set_option linter.unusedSimpArgs false

variable {{d : RankOne.Data}} {{J : Set ℝ}}

/-- The part of `R₃₀` without `Df₃`. -/
def eI30 (d : RankOne.Data) (hJ : IsOpen J) : smooth J := cst J 3 * eE2B3_30 d hJ - eE1B3_21 d hJ

/-- `Df₃` prescribed by `R₃₀ = 0` (pivot `3K`). -/
def eGD1 (d : RankOne.Data) (hJ : IsOpen J) : smooth J := cst J (-1 / 3) * gv d J * eI30 d hJ

theorem gG_eq_iter (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0)
    (h30 : ∀ l ∈ J, d.row 3 0 l = 0) (n : ℕ) :
    gG d hreg.isOpen (n + 1) = (δ hreg.isOpen)^[n] (eGD1 d hreg.isOpen) := by
  have h1 : gG d hreg.isOpen 1 = eGD1 d hreg.isOpen := by
    refine smooth_ext fun p => ?_
    have e := rep_eR30 hreg hric hb p
    rw [h30 p p.2] at e
    have hK : d.K p * (d.K p)⁻¹ = 1 := mul_inv_cancel₀ (K_ne hreg p)
    simp only [eR30, map_add, map_sub, map_mul, ev_cst, ev_gw hreg p] at e
    simp only [eGD1, eI30, map_mul, map_sub, ev_cst, ev_gv hreg p]
    linear_combination ((d.K p)⁻¹ / 3) * e - ev p (gG d hreg.isOpen 1) * hK
  induction n with
  | zero => simpa using h1
  | succ n ih => rw [← δ_gG, ih, Function.iterate_succ_apply']

{point("r42", "R₄₂", "R42", R42N, ["E2B4_22", "E1B4_13"])}
{point("r43", "R₄₃", "R43", R43N, ["E2B4_13", "E1B4_04"])}
theorem row4_reduced_proof : Row4Reduced := by
  intro d J hL he hreg hric h20 h30 l hl
  exact ⟨r42_point hL he hreg hric h20 h30 ⟨l, hl⟩, r43_point hL he hreg hric h20 h30 ⟨l, hl⟩⟩

end

end QS.RankMixed
"""
    (LP / "QS/Proofs/RankMixedLowFour.lean").write_text(final)
    print("emitted final", file=sys.stderr)

# =============================================================== split emission (stage 2b, "emit2")
if "emit2" in sys.argv:
    LIB = LP / "QS/Lib"
    TAIL = "end\n\nend QS.RankRows\n"

    def defs_from(text, keys):
        for k in keys:
            DEFS[k] = re.findall(rf"^def (e{k}(?:_p\d+(?:_\d+)?)?) ", text, re.M)

    # 1. split the (already generated) degree-four solves and R30 into four modules
    srcA = (LIB / "RankRowsRing4Elem.lean").read_text()
    if "def eW4_40_p0_0 " in srcA:
        body0 = srcA[srcA.index("def eW4_40_p0_0 "):srcA.index("/-- `R₃₀ = ")]
        tail30 = srcA[srcA.index("/-- `R₃₀ = "):]
        cuts = [body0.index("def eN4_40_p0_0 "), body0.index("def eL4_31_p0_0 "),
                body0.index("def eE2B3_30_p0_0 ")]
        pieces = [body0[:cuts[0]], body0[cuts[0]:cuts[1]], body0[cuts[1]:cuts[2]], body0[cuts[2]:]]
        mods = [("RankRowsRing4ElemW", "public import QS.Lib.RankRowsRing4\npublic import QS.Lib.RankRowsRing3Elem",
                 "**The degree-four tangent solve `w₄`** (`b = 0`) as differential polynomials.", pieces[0], ""),
                ("RankRowsRing4ElemN", "public import QS.Lib.RankRowsRing4ElemW",
                 "**The degree-four normal solve `n₄`** (`b = 0`) as differential polynomials.", pieces[1], ""),
                ("RankRowsRing4ElemL", "public import QS.Lib.RankRowsRing4ElemN",
                 "**The degree-four binormal solve `ℓ₄`** (`b = 0`) as differential polynomials.", pieces[2], ""),
                ("RankRowsRing4Elem", "public import QS.Lib.RankRowsRing4ElemL",
                 "**The row `R₃₀`** (`b = 0`) as a differential polynomial; `eR30` represents `R₃₀`.", pieces[3],
                 None)]
        for mod, imp, doc, body, _ in mods:
            txt = HEAD.format(imports=imp, doc=doc) + body
            txt += tail30 if mod == "RankRowsRing4Elem" else TAIL
            (LIB / f"{mod}.lean").write_text(txt)
        print("split module A", file=sys.stderr)
    defs_from("".join((LIB / f"{m}.lean").read_text() for m in
                      ("RankRowsRing4ElemW", "RankRowsRing4ElemN", "RankRowsRing4ElemL", "RankRowsRing4Elem")),
              [k for k in ORDER4 if k[:2] in ("W4", "N4", "L4")] + ["E2B3_30", "E1B3_21"])
    done = [k for k in ORDER4 if k[:2] in ("W4", "N4", "L4")] + ["E2B3_30", "E1B3_21"]
    # 2. the curl coefficients of R42, R43, one module each
    plan = [("RankRowsRing42a", "QS.Lib.RankRowsRing4Elem", "E2B4_22", None),
            ("RankRowsRing42Elem", "QS.Lib.RankRowsRing42a", "E1B4_13",
             ("eR42", "d.row 4 2", "cst J 2 * eE2B4_22 d hJ - cst J 3 * eE1B4_13 d hJ", "row_four_two p",
              ["E2B4_22", "E1B4_13"])),
            ("RankRowsRing43a", "QS.Lib.RankRowsRing4Elem", "E2B4_13", None),
            ("RankRowsRing43Elem", "QS.Lib.RankRowsRing43a", "E1B4_04",
             ("eR43", "d.row 4 3", "eE2B4_13 d hJ - cst J 4 * eE1B4_04 d hJ", "row_four_three p",
              ["E2B4_13", "E1B4_04"]))]
    for mod, imp, key, row in plan:
        path = LIB / f"{mod}.lean"
        if path.exists() and "force" not in sys.argv:
            defs_from(path.read_text(), [key])
            continue
        dn = list(done) + (["E2B4_22"] if key == "E1B4_13" else []) + (["E2B4_13"] if key == "E1B4_04" else [])
        txt = HEAD.format(imports=f"public import {imp}",
                          doc=f"**The curl coefficient `{CURL[key]}`** (`b = 0`) as a differential polynomial.")
        txt += emit_atoms([key], dn)
        if row:
            nm, rr, rdef, rlemma, keys = row
            txt += f"""def {nm} (d : Data) (hJ : IsOpen J) : smooth J := {rdef}

theorem rep_{nm} (hreg : d.RegularOn J) (hric : d.RiccatiOn J) (hb : d.c.b = 0) :
    RankDisk.Rep ({nm} d hreg.isOpen) ({rr}) := fun p => by
  rw [{rlemma}]
  simp only [{nm}, map_sub, map_mul, ev_cst, {", ".join(f"rep_e{k} hreg hric hb p" for k in keys)}]

"""
        txt += TAIL
        path.write_text(txt)
        print("wrote", mod, file=sys.stderr)
        json.dump({k: v for k, v in DEFS.items()}, open(ROOT / "swarm/M245/scripts/defs4.json", "w"),
                  ensure_ascii=False)
    json.dump({k: v for k, v in DEFS.items()}, open(ROOT / "swarm/M245/scripts/defs4.json", "w"), ensure_ascii=False)
    print("emitted elements (split)", file=sys.stderr)
