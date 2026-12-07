"""S3 (R18 strategy), own cheap test, unrefereed: the weight structure of D and the eight chart rows.

Reads swarm/M146/attach/rows/{field.txt,rows_chart.txt} (X88's chart; same files as statements/N_periodic.md).
1. Checks that every component of D and every row is homogeneous for the spatial dilation
   (t:-2, c,d,a,u,v:1, e:2, dl:3, hF..hFFFF:2, omF:0, omG:-1, lFF:0, lFG:-1, lGG:-2, mFFF:0, mFFG:-1, mFGG:-2, mGGG:-3;
   ti:+2, ci,di:-1).
2. For X89's grading (t,c,d,a,u,v:1, e:2, ti,ci,di:-1, dl and all constants: 0) lists, for each row and each depth
   j below the top weight, the set of constant monomials (profile part, dl excluded) that occur.
4. Whether the depth-3 layer factors as (omF - 4) * P3 and the depth-5 layer through k = 2 lFG + omF omG, per state
   monomial (answer: no, both fail in D_u, D_e and every row; omega_F - 4 and k are properties of the boundary points,
   not of the rows), and the minimal depth of each constant.
3. Same for the "t = 0" grading of the curvature-pole places (t:1, ti:-1, everything else 0) and for the velocity
   grading of X88's velocity boundary (a,u,v:1, e:2, positions 0), for comparison.
5. In the velocity grading: the only constant in the top forms is omF, and omF^j always carries a^(2j); D_u's
   velocity-top part, whose a^2 coefficient is X88's G = (omF - 4)/(16 t c d).
Usage: swarm/sw run S3 rounds/R18/strategy/weights.py > rounds/R18/strategy/weights.txt
"""
import re, sys, pathlib
from collections import defaultdict
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[3]
DIR = ROOT / "swarm" / "M146" / "attach" / "rows"
STATE = ["t", "c", "d", "a", "u", "v", "e", "ti", "ci", "di"]
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
DIL = dict(t=-2, c=1, d=1, a=1, u=1, v=1, e=2, ti=2, ci=-1, di=-1, dl=3, hF=2, hFF=2, hFFF=2, hFFFF=2,
           omF=0, omG=-1, lFF=0, lFG=-1, lGG=-2, mFFF=0, mFFG=-1, mFGG=-2, mGGG=-3)
X89 = dict(t=1, c=1, d=1, a=1, u=1, v=1, e=2, ti=-1, ci=-1, di=-1)


def polys(path):
    out = {}
    for line in path.read_text().splitlines():
        m = re.match(r"poly (\w+) = (.*);\s*$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def terms(body):
    res = []
    for tm in re.findall(r"[+-]?[^+-]+", body.replace(" ", "")):
        sign = -1 if tm.startswith("-") else 1
        tm = tm.lstrip("+-")
        coef = Fraction(1)
        mon = defaultdict(int)
        for f in tm.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", f):
                coef *= Fraction(f)
            else:
                v, _, e = f.partition("^")
                mon[v] += int(e) if e else 1
        res.append((sign * coef, dict(mon)))
    return res


def wt(mon, W):
    return sum(W.get(v, 0) * e for v, e in mon.items())


def main():
    P = polys(DIR / "field.txt")
    P.update(polys(DIR / "rows_chart.txt"))
    names = [n for n in P if n.startswith("D_") or n.startswith("R")]
    print("== 1. dilation homogeneity (weights of all terms)")
    for n in names:
        ws = {wt(m, DIL) for _, m in terms(P[n])}
        print(f"{n}: dilation weights {sorted(ws)}")
    for label, W in (("X89 radial grading (t,c,d,a,u,v:1, e:2)", X89), ("t-grading (t:1)", dict(t=1, ti=-1)),
                     ("velocity grading (a,u,v:1, e:2; positions 0)", dict(a=1, u=1, v=1, e=2))):
        print(f"\n== {label}: constants (dl dropped) by depth below the top weight")
        for n in names:
            T = terms(P[n])
            ws = [wt(m, W) for _, m in T]
            top = max(ws)
            by = defaultdict(set)
            for (cf, m), w in zip(T, ws):
                cm = "*".join(f"{v}^{e}" if e > 1 else v for v, e in sorted(m.items()) if v in CONST and v != "dl") or "1"
                by[top - w].add(cm)
            print(f"{n}: top {top}")
            for j in sorted(by)[:6]:
                s = sorted(by[j], key=lambda x: (len(x), x))
                print(f"   depth {j}: {len(s)} const-monomials: {', '.join(s[:14])}{' ...' if len(s) > 14 else ''}")


def combos():
    """4. In the X89 grading: does every depth-3 coefficient factor through g = omF - 4, and every depth-5 one through
    k = 2 lFG + omF omG (plus the other depth-5 constants)? Per row and state monomial (dl kept in the monomial)."""
    P = polys(DIR / "field.txt")
    P.update(polys(DIR / "rows_chart.txt"))
    names = [n for n in P if n.startswith("D_") or n.startswith("R")]
    print("\n== 4. depth-3 and depth-5 coefficient relations (X89 grading)")
    allmin = defaultdict(lambda: 99)
    for n in names:
        T = terms(P[n])
        ws = [wt(m, X89) for _, m in T]
        top = max(ws)
        d3 = defaultdict(lambda: defaultdict(Fraction))
        d5 = defaultdict(lambda: defaultdict(Fraction))
        for (cf, m), w in zip(T, ws):
            cm = tuple(sorted((v, e) for v, e in m.items() if v in CONST and v != "dl"))
            sm = tuple(sorted((v, e) for v, e in m.items() if v not in CONST or v == "dl"))
            for v, e in cm:
                allmin[v] = min(allmin[v], top - w)
            if top - w == 3:
                d3[sm][cm] += cf
            if top - w == 5:
                d5[sm][cm] += cf
        ok3 = all(c.get((), 0) == -4 * c.get((("omF", 1),), 0) and set(c) <= {(), (("omF", 1),)} for c in d3.values())
        lfg, omfg = (("lFG", 1),), (("omF", 1), ("omG", 1))
        ok5 = all(c.get(lfg, 0) == 2 * c.get(omfg, 0) for c in d5.values())
        bad5 = sum(1 for c in d5.values() if c.get(lfg, 0) != 2 * c.get(omfg, 0))
        print(f"{n}: depth 3 = (omF-4)*P3: {ok3} ({len(d3)} state monomials); depth 5: lFG : omF*omG = 2 : 1 in every"
              f" monomial: {ok5} ({bad5} of {len(d5)} monomials violate)")
    print("minimal depth of each constant over all rows and D:", dict(sorted(allmin.items(), key=lambda x: x[1])))


def velocity_top():
    """5. Velocity grading (a,u,v:1, e:2): in the top forms, the minimal power of a carried by omF^j, and the
    velocity-top part of D_u (expected: e - u^2 - uv - a(u+v)/4 + (omF - 4) a^2/(16 t c d))."""
    P = polys(DIR / "field.txt")
    P.update(polys(DIR / "rows_chart.txt"))
    V = dict(a=1, u=1, v=1, e=2)
    print("\n== 5. velocity-top forms: min power of a carried by omF^j (j: min a-power); other constants present?")
    for n in [k for k in P if k.startswith("D_") or k.startswith("R")]:
        T = terms(P[n])
        top = max(wt(m, V) for _, m in T)
        res, other = {}, set()
        for cf, m in T:
            if wt(m, V) == top:
                j = m.get("omF", 0)
                res[j] = min(res.get(j, 99), m.get("a", 0))
                other |= {v for v in m if v in CONST and v not in ("dl", "omF")}
        print(f"{n}: {dict(sorted(res.items()))}; other constants at the top: {sorted(other) or 'none'}")
    T = terms(P["D_u"])
    top = max(wt(m, V) for _, m in T)
    print("D_u velocity-top terms:", [(str(cf), m) for cf, m in T if wt(m, V) == top])


if __name__ == "__main__":
    main()
    combos()
    velocity_top()
