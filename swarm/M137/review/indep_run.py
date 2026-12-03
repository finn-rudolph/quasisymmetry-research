"""Referee's driver: own faces (indep_faces.py, section K = 1) at sample points of every M137 family, compared with
M137's faces (its engine, imported only to read its faces at the same point) and decided by Singular.

    swarm/sw run M137 swarm/M137/review/indep_run.py [B|A|all] > swarm/M137/review/indep_run.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import indep_faces as IF  # noqa: E402

LANE = HERE.parent
sys.path.insert(0, str(LANE))
import engine as M_engine  # noqa: E402  (M137's engine: only to read its faces)
import bspec as M_bspec  # noqa: E402

t0 = time.time()
X, L, Z, V, hF = sp.symbols("X L Z V hF")
o = sp.Symbol("omF")
NC = 8

# M137's family builders, taken from its a_fam.py (definitions only)
_src = (LANE / "a_fam.py").read_text()
_defs = _src[_src.index("def build_U(G, eng)"):_src.index('if fam in ("B2b"')]
M_ns = {"sp": sp, "F": F}
exec(_defs, M_ns)
_M_cache = {}


def m137_groups(fam, zero=False, barred=None, stage2=False):
    key = (fam, zero, barred, stage2)
    if key in _M_cache:
        return _M_cache[key]
    E = M_engine.Engine
    if fam == "Bh0":
        M_bspec.KEEP.clear()
        M_bspec.KEEP.add("mFFG")
        eng = M_bspec.make(zero_z=zero, stage2=stage2)
        monos = ["-r", "q"]
    elif fam == "U":
        eng = E([("mu", "m"), ("Lam", "d")], [("xi", NC), ("la", NC)], ["m", "d"], M_ns["build_U"])
    elif fam == "U1":
        eng = E([("mu", "m"), ("Ze", "q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["m", "q"],
                lambda G, e: M_ns["build_U1"](G, e, zero))
    elif fam == "U2":
        eng = E([("mu", "m"), ("Th", "t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["m", "t"],
                lambda G, e: M_ns["build_U2"](G, e, barred, zero))
    elif fam == "B":
        eng = E([("Lam", "d"), ("Ze", "q")], [("xi", 0), ("la", NC)] + ([] if zero else [("ze", NC)]), ["d", "q"],
                lambda G, e: M_ns["build_B"](G, e, zero))
    elif fam == "B2":
        eng = E([("Lam", "d"), ("Th", "t")], [("xi", 0), ("la", NC)] + ([] if zero else [("nu", NC)]), ["d", "t"],
                lambda G, e: M_ns["build_B2"](G, e, barred, zero))
    S = eng.all_rows(want=IF.WANT, contractions=False)
    G = {n: eng.groups(S[n]) for n in IF.ROWS}
    _M_cache[key] = (eng, G)
    return eng, G


def m137_faces(fam, ev, zero=False, barred=None, stage2=False):
    """M137's faces at the exponent values ev (list matching its monomial exponents; for Bh0: [r, q])."""
    eng, G = m137_groups(fam, zero, barred, stage2)
    syms = {n: sp.Symbol(n) for n in eng.names}
    syms.update(xi=X, la=L, ze=Z, nu=V)
    out = {}
    for n in IF.ROWS:
        if fam == "Bh0":
            orders = {k: F(k[0], 2) - k[1] * F(ev[0]) + (k[2] * F(ev[1]) if len(k) > 2 else 0) for k in G[n]}
        else:
            orders = {k: M_engine.order(k, ev) for k in G[n]}
        mx = max(orders.values())
        tops = [k for k, v in orders.items() if v == mx]
        f = sum((eng.to_sympy(G[n][k], drop_corr=True, syms=syms) for k in tops), sp.Integer(0))
        sub = {}
        for nm in ("r", "q", "m", "d", "t"):
            if nm in syms:
                sub[syms[nm]] = None
        if fam == "Bh0":
            sub = {sp.Symbol("r"): sp.Rational(ev[0].numerator, ev[0].denominator),
                   sp.Symbol("q"): sp.Rational(F(ev[1]).numerator, F(ev[1]).denominator)}
        else:
            pn = {"U": ("m", "d"), "U1": ("m", "q"), "U2": ("m", "t"), "B": ("d", "q"), "B2": ("d", "t")}[fam]
            sub = {sp.Symbol(pn[i]): sp.Rational(F(ev[i]).numerator, F(ev[i]).denominator) for i in range(2)}
        out[n] = (mx, sp.expand(f.subs(sub)))
    return out


def own(exps_funcs_build_lim, fix=None):
    exps, funcs, build, lim = exps_funcs_build_lim
    P = IF.Point(exps, funcs, build, fix=fix)
    R = P.rows()
    limits = {k: sp.Symbol(v) for k, v in lim.items()}
    return P, {n: P.top(R[n], limits) for n in IF.ROWS}


STAGE2_FIX = {"hFF": 0, "hFFF": 0, "hFFFF": 0, "lFF": "-omF**2 + 6*omF - 12",
              "mFFF": "2*omF**3 - 18*omF**2 + 54*omF - 48"}
EXPECT = {"C3": -sp.Symbol("hFF"), "L4_W11": 4 * (sp.Symbol("lFF") + o ** 2 - 6 * o + 12),
          "P": sp.sympify("12*lFF*omF + 3*lFF + 4*mFFF + 4*omF**3 + 3*omF**2 - 90*omF + 228"),
          "L4_H03": sp.sympify("-(9*hFF + 2*hFFF)/12"), "L5_H04": sp.sympify("-(75*hFF + 36*hFFF + 4*hFFFF)/96")}
EXPECT_N = sp.sympify("4*(lFF*omG + 4*lFG*omF - 10*lFG + mFFG + 3*omF**2*omG - 14*omF*omG + 18*omG)")


def stage2_fix(P):
    out = {}
    for k, v in STAGE2_FIX.items():
        if v == 0:
            out[k] = P.R.constant(0)
        else:
            out[k] = eval(v.replace("omF", "G['omF']"), {"G": P.G})
    return out


def report(label, mine, theirs, branches, expect, extra_keep=None):
    """compare faces, decide each branch with all six rows (and with the first four of M137's subsets)."""
    agree = True
    lines = []
    for n in IF.ROWS:
        om, of, _ = mine[n]
        tm, tf = theirs[n]
        same = sp.expand(of - tf) == 0 and om == tm
        agree &= same
        if not same:
            lines.append(f"   FACE DIFFERS {n}: own order {om} {sp.factor(of)} | M137 order {tm} {sp.factor(tf)}")
    verdicts = []
    for bname, bsub, guards in branches:
        eqs = [sp.expand(mine[n][1].subs(bsub)) for n in IF.ROWS]
        gs = [sp.expand(sp.sympify(g)) for g in guards]
        unit, info = IF.unit_ideal(eqs, gs, f"{label} {bname}")
        v = f"{bname}: {'EXCLUDED' if unit else 'survives'} ({info})"
        if not unit and extra_keep:
            # elimination from the faces that involve only the kept variables and the limits (necessary conditions;
            # the free profile constants of the other faces are not eliminated, which is slow and not needed)
            allowed = set(sp.symbols(extra_keep)) | {X, L, Z, V}
            sel = [e for e in eqs if e != 0 and e.free_symbols <= allowed]
            el = IF.basis(sel, gs, extra_keep, label)
            v += f" elim{tuple(extra_keep)}: {el}"
        verdicts.append(v)
    print(f"== {label}: faces {'AGREE' if agree else 'DIFFER'} with M137 (6 rows); M137 verdict: {expect}")
    for ln in lines:
        print(ln)
    for n in IF.ROWS:
        print(f"   {n}: order {mine[n][0]}: {sp.factor(mine[n][1])}")
    for v in verdicts:
        print("   own verdict " + v)
    print(f"   [{time.time() - t0:.0f}s]", flush=True)
    return agree


def Q_(x):
    x = F(x)
    return sp.Rational(x.numerator, x.denominator)


# ------------------------------------------------------------------ (B) samples
def run_B():
    ok = True
    pts = [  # (r, q, M137 verdict)
        ("1/5", "0", "excluded by N"), ("1/5", "9/20", "excluded by N"), ("1/8", "9/16", "excluded by W11+P"),
        ("1/20", "4/5", "excluded by C3+H03"), ("1/10", "4/5", "line: excluded by C3+H03"),
        ("1/5", "3/5", "line: excluded by W11+P"), ("1/5", "2/5", "edge q=2r: excluded by N"),
        ("1/8", "1/2", "edge q=1/2: excluded by W11+P"), ("3/10", "0", "excluded by N"),
        ("1/10", "3/5", "vertex: excluded by N"), ("1/6", "2/3", "vertex (line): excluded by C3+H03+H04"),
        ("3/20", "1/2", "edge q=1/2 (r<1/4): excluded"), ("1/4", "0", "interior r=1/4: excluded by N"),
        ("1/4", "1/2", "corner: faces only (C3=-hFF, H03, H04 fix hFF=hFFF=hFFFF=0)"),
    ]
    for rs, qs, exp in pts:
        r, q = F(rs), F(qs)
        line = (q == 1 - 2 * r)
        P, mine = own(IF.fam_B_hzero(r, q))
        theirs = m137_faces("Bh0", [r, q])
        rr = Q_(r)
        if line:
            br = [("Z=V", {Z: X * (X - rr * L)}, [X, X - rr * L])]
        else:
            br = [("X=0", {X: 0}, [L, Z]), ("X=rL", {X: rr * L}, [L, Z])]
        if (r, q) == (F(1, 4), F(1, 2)):
            br = []
        ok &= report(f"(B) r={r}, q={q}{' [line]' if line else ''}", mine, theirs, br, exp)
    # stage 2 points: check the stage-1 tops at the point, then fix the constants
    pts2 = [("1/2", "-1", "X=0 excluded, X=rL survives (o = 4)"), ("1/2", "0", "line: excluded"),
            ("3/4", "-1/2", "line: excluded"), ("2/5", "-1", "excluded"), ("2/5", "1/5", "line: excluded"),
            ("1", "-2", "interior r=1: excluded (C3+H03+H04)"), ("1", "-1", "line vertex: survives"),
            ("2", "-5", "excluded (C3+H03)"), ("2", "-3", "line vertex: excluded"), ("3/2", "-2", "line: excluded"),
            ("3/2", "-7/2", "excluded"), ("1/3", "1/3", "vertex: excluded"), ("1/3", "-1", "edge r=1/3: excluded"),
            ("3/10", "-1", "1/4<r<1/3: excluded by N")]
    for rs, qs, exp in pts2:
        r, q = F(rs), F(qs)
        line = (q == 1 - 2 * r)
        P, mine1 = own(IF.fam_B_hzero(r, q))
        # stage-1 tops: single constant groups, corrections included
        chk = []
        for n, f in EXPECT.items():
            chk.append(sp.expand(mine1[n][2] - f) == 0)
        if r > F(1, 3):
            chk.append(sp.expand(mine1["N"][2] - EXPECT_N) == 0)
        if r > F(1, 3) or r <= F(1, 3):
            pass
        stage1_ok = all(chk)
        # stage 2
        P0 = IF.Point(*IF.fam_B_hzero(r, q)[:3])
        fix = stage2_fix(P0)
        P2, mine = own(IF.fam_B_hzero(r, q), fix=fix)
        theirs = m137_faces("Bh0", [r, q], stage2=True)
        rr = Q_(r)
        if line:
            br = [("Z=V", {Z: X * (X - rr * L)}, [X, X - rr * L])]
        else:
            br = [("X=0", {X: 0}, [L, Z]), ("X=rL", {X: rr * L}, [L, Z])]
        print(f"-- stage-1 tops at r={r}, q={q} equal the constant forms (corrections included): {stage1_ok} {chk}")
        ok &= report(f"(B) stage 2 r={r}, q={q}{' [line]' if line else ''}", mine, theirs, br, exp,
                     extra_keep=["omF"] if exp.find("surviv") >= 0 else None)
    # z == 0
    for rs, exp in [("1/5", "excluded by N"), ("1/3", "stage 2: excluded"), ("1/2", "X=rL survives"),
                    ("1", "excluded"), ("3/2", "excluded"), ("1/4", "excluded by N")]:
        r = F(rs)
        rr = Q_(r)
        br = [("X=0", {X: 0}, [L]), ("X=rL", {X: rr * L}, [L])]
        if r > F(1, 4):
            P0 = IF.Point(*IF.fam_B_hzero(r, None)[:3])
            _, mine1 = own(IF.fam_B_hzero(r, None))
            chk = [sp.expand(mine1[n][2] - f) == 0 for n, f in EXPECT.items()]
            print(f"-- z==0 stage-1 tops at r={r} equal the constant forms: {all(chk)} {chk}")
            P2, mine = own(IF.fam_B_hzero(r, None), fix=stage2_fix(P0))
            theirs = m137_faces("Bh0", [r, 0], zero=True, stage2=True)
            ok &= report(f"(B) z==0 stage 2 r={r}", mine, theirs, br, exp,
                         extra_keep=["omF", "omG"] if "surviv" in exp else None)
        else:
            P, mine = own(IF.fam_B_hzero(r, None))
            theirs = m137_faces("Bh0", [r, 0], zero=True)
            ok &= report(f"(B) z==0 r={r}", mine, theirs, br, exp)
    return ok


# ------------------------------------------------------------------ (A) samples
def run_A():
    ok = True
    for ms, ds, exp in [("1", "1/2", "excluded"), ("1", "2", "excluded"), ("1", "1", "d=m: X+mL!=0 excluded"),
                        ("1/3", "-1", "excluded"), ("2", "0", "excluded"), ("1/2", "1/2", "d=m")]:
        m, d = F(ms), F(ds)
        P, mine = own(IF.fam_U(m, d))
        theirs = m137_faces("U", [m, d])
        br = [("XL", {}, [X, L])]
        if m == d:
            br.append(("X+mL!=0", {}, [X, L, X + Q_(m) * L]))
        ok &= report(f"(A) U m={m}, d={d}", mine, theirs, br, exp)
    for ms, qs, exp in [("1/2", "-1", "survives T in {-9, 583/5}"), ("1/2", "0", "survives T in {-9, 583/5}"),
                        ("1/2", "1/4", "excluded (new: 0<q<1/2)"), ("1/2", "1/2", "survives T=-57904/3711"),
                        ("1/2", "3/4", "excluded"), ("1/3", "0", "excluded"), ("1/3", "1/2", "excluded"),
                        ("1", "1", "q=m: Z=+-3X -> U2"), ("1", "1/2", "excluded"), ("1", "0", "excluded"),
                        ("2/3", "2/3", "vertex q=m -> U2"), ("3/4", "1/2", "excluded"), ("2", "3", "excluded"),
                        ("1/4", "1/4", "excluded")]:
        m, q = F(ms), F(qs)
        P, mine = own(IF.fam_U1(m, q))
        theirs = m137_faces("U1", [m, q])
        br = [("L=-X/m", {L: -X / Q_(m)}, [X, Z])]
        keep = ["X", "omF"] if "surviv" in exp else (["X", "Z"] if "U2" in exp else None)
        ok &= report(f"(A) U1 m={m}, q={q}", mine, theirs, br, exp, extra_keep=keep)
    for ms, exp in [("1/2", "survives"), ("1", "excluded"), ("1/3", "excluded")]:
        m = F(ms)
        P, mine = own(IF.fam_U1(m, None))
        theirs = m137_faces("U1", [m, 0], zero=True)
        ok &= report(f"(A) U10 m={m}", mine, theirs, [("L=-X/m", {L: -X / Q_(m)}, [X])], exp,
                     extra_keep=["X"] if "surv" in exp else None)
    for barred in (True, False):
        for ms, ts in [("1", "0"), ("1", "1/2"), ("1", "-1"), ("3/4", "0"), ("2", "-3"), ("3/4", "-1/4"),
                       ("1", None), ("3/4", None)]:
            m = F(ms)
            t = None if ts is None else F(ts)
            P, mine = own(IF.fam_U1(m, None, t=t, barred=barred, zero=(t is None)))
            theirs = m137_faces("U2", [m, t if t is not None else 0], zero=(t is None), barred=barred)
            ok &= report(f"(A) U2{'b' if barred else 'u'}{'0' if t is None else ''} m={m}, t={t}", mine, theirs,
                         [("L=-X/m", {L: -X / Q_(m)}, [X] + ([V] if t is not None else []))], "excluded")
    for ds, qs, exp in [("-1", "0", "X=0 survives"), ("0", "-1", "R in {1,2}"), ("0", "0", "R in {1,2}"),
                        ("0", "1/4", "excluded"), ("0", "1/2", "R=2 or (R=4/3, Z^2=4)"), ("0", "3/4", "excluded"),
                        ("0", "1", "excluded"), ("1/2", "-1", "L^2=-1"), ("1/2", "-1/2", "excluded"),
                        ("1/2", "0", "L^2=-1"), ("1/2", "1/4", "excluded"), ("1/2", "-3/4", "L^2=-1"),
                        ("1/4", "0", "excluded"), ("1", "1", "q=d: L^2=Z^2 -> B2"), ("1", "0", "excluded"),
                        ("2/3", "-1", "excluded"), ("-1/2", "1/2", "X=0 survives"), ("-1", "1", "excluded"),
                        ("1/2", "1", "excluded"), ("1/2", "1/2", "excluded"), ("3", "-2", "excluded")]:
        d, q = F(ds), F(qs)
        P, mine = own(IF.fam_B(d, q))
        theirs = m137_faces("B", [d, q])
        if d <= 0 and q < 1:
            br = [("hF=X^2", {hF: X ** 2}, [L, Z])]
        elif d <= 0:
            br = [("hF=X^2-Z", {hF: X ** 2 - Z}, [L, Z])]
        else:
            br = [("free", {}, [L, Z])]
        keep = {"R in {1,2}": ["X", "L"], "R=2 or (R=4/3, Z^2=4)": ["X", "L", "Z"], "L^2=-1": ["L"],
                "X=0 survives": ["X"], "q=d: L^2=Z^2 -> B2": ["L", "Z"]}.get(exp)
        ok &= report(f"(A) B d={d}, q={q}", mine, theirs, br, exp, extra_keep=keep)
    for ds, exp in [("-1", "X=0 survives"), ("0", "R in {1,2}"), ("1/2", "L^2=-1"), ("1", "excluded"),
                    ("1/4", "excluded")]:
        d = F(ds)
        P, mine = own(IF.fam_B(d, None))
        theirs = m137_faces("B", [d, 0], zero=True)
        br = [("hF=X^2", {hF: X ** 2}, [L])] if d <= 0 else [("free", {}, [L])]
        keep = {"R in {1,2}": ["X", "L"], "L^2=-1": ["L"], "X=0 survives": ["X"]}.get(exp)
        ok &= report(f"(A) B0 d={d}", mine, theirs, br, exp, extra_keep=keep)
    for barred in (True, False):
        for ds, ts in [("1", "0"), ("1", "1/2"), ("1", "-2"), ("2", "1"), ("3/4", "-7/4"), ("1", "-1"),
                       ("1", None), ("3/4", None)]:
            d = F(ds)
            t = None if ts is None else F(ts)
            P, mine = own(IF.fam_B(d, None, t=t, barred=barred, zero=(t is None)))
            theirs = m137_faces("B2", [d, t if t is not None else 0], zero=(t is None), barred=barred)
            ok &= report(f"(A) B2{'b' if barred else 'u'}{'0' if t is None else ''} d={d}, t={t}", mine, theirs,
                         [("x bdd", {}, [L] + ([V] if t is not None else []))], "excluded")
    return ok


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    res = True
    if which in ("B", "all"):
        res &= run_B()
    if which in ("A", "all"):
        res &= run_A()
    print(f"\nALL FACES AGREE: {res}   total {time.time() - t0:.0f}s")
