"""Referee checks for X118 (light re-review of X106's revised stored certificates).

Run from the worktree:  SW_CORES=8-11 swarm/sw run X118 swarm/X118/review/checks.py
Reads the Lean sources at HEAD and at X118's start c617ed7 (git show). Independent of lean/gen/.

1. Statement diff audit: every changed QS/Statements file is classified as docstring-only or not, and the
   classification is compared with statement_changes.tsv.
2. Weighted export fix: in each changed M152Static*Weights*Part* module only the second component (the stored
   top band) of a `bandN` pair changed, the old band was empty, the new one is not; all other text equal.
   Unchanged Part modules of the same eight charts keep empty bands; the row modules are unchanged.
3. Prop 3 reductions: old and new data share every definition except replay/cert/rootTarget; independently
   (sympy) rootTarget is weighted-homogeneous for the normalize weights, rootTarget(a=1) = target, and target is
   a nonzero multiple of the printed JSON target.
4. M164 (E3, E4, E5): the Lean polynomials, decoded, are positive multiples of the census rows, of w, z-Z, u-rv,
   of the step-3 norms N30/N41, of A30, of q30/q41 = n30/w, n41/w and of rem(A30(rv,v), w), all recomputed here
   from census8.txt with flint, following G_cert.py; each identity is also re-evaluated in flint.
5. Vacuity scan (stronger than X106's): an identity is vacuous if fewer than two products have two nonempty
   factors, or if its products cancel symbolically (equal non-constant factor multisets, scalars summing to 0).
"""
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import flint
import sympy

ROOT = Path(__file__).resolve().parents[3]
LEAN = ROOT / "lean"
BASE = "c617ed7"
TERM = re.compile(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""), flush=True)
    if not ok:
        fails.append(name)


def show(rev, rel):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{rel}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def head(rel):
    return (ROOT / rel).read_text()


def terms(text):
    return [((int(n) if k == "Int.ofNat" else -int(n) - 1), int(m)) for k, n, m in TERM.findall(text)]


def defs(text):
    """name -> (type, body) for every top-level def."""
    out = {}
    for m in re.finditer(r"^def (\S+) : (.*?) :=(.*?)(?=^def |^end|\Z)", text, re.S | re.M):
        body = "\n".join(l for l in m[3].strip().splitlines() if not l.startswith("--")).strip()
        out[m[1]] = (m[2].strip(), body)
    return out


# ---------------------------------------------------------------- CPoly modules
_mods = {}


def module(name):
    if name not in _mods:
        _mods[name] = defs(head(f"lean/QS/Data/{name}.lean"))
    return _mods[name]


def cpoly(mod, ref):
    """Resolve a CPoly name (local or QS.Cert.Data.M.x) to a list of (coef, code)."""
    m = re.fullmatch(r"(?:QS\.)?Cert\.Data\.(\w+)\.(\w+)", ref)
    if m:
        mod, ref = m[1], m[2]
    d = module(mod)
    typ, body = d[ref]
    assert typ == "CPoly", (mod, ref, typ)
    f = re.fullmatch(r"List\.flatten \[(.*)\]", body, re.S)
    if f:
        return [t for part in f[1].split(",") for t in cpoly(mod, part.strip())]
    if re.fullmatch(r"\w+", body):
        return cpoly(mod, body)
    return terms(body)


def sums(mod):
    """[(label, name, [(a, b)])] in file order."""
    text = head(f"lean/QS/Data/{mod}.lean")
    out = []
    for m in re.finditer(r"-- (.*)\ndef (sum\d+) : List \(CPoly × CPoly\) := \[(.*?)\]\n", text):
        pairs = re.findall(r"\(([\w.]+), ([\w.]+)\)", m[3])
        out.append((m[1], m[2], pairs))
    return out


def to_flint(ts, ctx):
    n = len(ctx.names())
    d = defaultdict(int)
    for c, code in ts:
        e = []
        for _ in range(n):
            e.append(code % 256)
            code //= 256
        assert code == 0
        d[tuple(e)] += c
    return ctx.from_dict({k: v for k, v in d.items() if v})


def ratio(p, q):
    """p = lam * q with lam a nonzero rational: return lam, else None."""
    if p == 0 or q == 0:
        return None
    (e, c), = list(q.terms())[:1]
    lam = dict(p.terms()).get(e, 0) / c
    return lam if lam != 0 and p == q * lam else None


# ---------------------------------------------------------------- 1. statements
def statement_audit():
    print("== 1. statement diff audit")
    diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-status", BASE, "HEAD", "--", "lean/QS/Statements"],
                          capture_output=True, text=True, check=True).stdout.split("\n")
    rows = {}
    for line in (ROOT / "swarm/X118/statement_changes.tsv").read_text().splitlines()[1:]:
        name, kind, *_ = line.split("\t")
        rows[name] = kind
    seen = Counter()
    for line in filter(None, diff):
        st, rel = line.split("\t")
        name = Path(rel).stem
        new = head(rel)
        old = show(BASE, rel)
        if st == "A" or old is None:
            kind = "new"
        else:
            strip = lambda s: [l for l in s.splitlines() if not l.startswith("/--") and not l.startswith("-- sha256")]
            kind = "docstring" if strip(old) == strip(new) else "statement"
        seen[kind] += 1
        check(f"{name}: {kind} = tsv {rows.get(name)}", rows.get(name) == kind) if rows.get(name) != kind else None
    check("statement_changes.tsv covers every changed statement and nothing else",
          sum(seen.values()) == len(rows), f"{dict(seen)}; tsv rows {len(rows)}")
    # every changed docstring keeps its body: only the /-- line and sha lines differ (checked above)


# ---------------------------------------------------------------- 2. weighted export
def split_band(body):
    i = body.rfind("⟩, ⟨")
    return body[:i], body[i:]


def weighted_audit():
    print("== 2. weighted export fix")
    changed = [l.split("\t")[1] for l in (ROOT / "swarm/X118/data_changes.tsv").read_text().splitlines()[1:]
               if "Weights" in l]
    charts = sorted({re.sub(r"Weights.*", "Weights", m) for m in changed})
    check("eight charts", len(charts) == 8, ", ".join(charts))
    nb_changed = nb_filled = 0
    for mod in changed:
        rel = f"lean/QS/Data/{mod}.lean"
        old, new = show(BASE, rel), head(rel)
        do, dn = defs(old), defs(new)
        same_keys = do.keys() == dn.keys()
        other_same = all(do[k] == dn[k] for k in do if not k.startswith("band"))
        hdr = [l for l in old.splitlines() if l.startswith("-- ") or l.startswith("public import")] == \
              [l for l in new.splitlines() if l.startswith("-- ") or l.startswith("public import")]
        ok = same_keys and other_same and hdr
        for k in do:
            if not k.startswith("band"):
                continue
            so, bo = split_band(do[k][1])
            sn, bn = split_band(dn[k][1])
            ok &= so == sn
            if bo != bn:
                nb_changed += 1
                ok &= bool(re.fullmatch(r"⟩, ⟨\[\], \d+⟩\)", bo)) and bool(terms(bn))
                ok &= re.search(r"\d+⟩\)$", bo)[0] == re.search(r"\d+⟩\)$", bn)[0]   # same denominator
            else:
                ok &= bool(re.fullmatch(r"⟩, ⟨\[\], \d+⟩\)", bo))
            nb_filled += bool(terms(bn))
        check(f"{mod}: only empty bands filled; sources, headers, other defs equal", ok)
    print(f"   bands changed {nb_changed}, nonempty bands now {nb_filled}")
    # unchanged Part modules of these charts: bands empty before and now; row modules unchanged
    allparts = sorted(p.stem for c in charts for p in (LEAN / "QS/Data").glob(c + "*Part*.lean"))
    rest = [p for p in allparts if p not in changed]
    empty = all(all(re.fullmatch(r"⟩, ⟨\[\], \d+⟩\)", split_band(b)[1]) for k, (t, b) in
                    defs(head(f"lean/QS/Data/{p}.lean")).items() if k.startswith("band")) for p in rest)
    check(f"{len(rest)} unchanged Part modules keep empty bands (no top-weight terms in those blocks)", empty)
    rowmods = sorted(p.stem for c in charts for p in (LEAN / "QS/Data").glob(c + "*.lean") if "Part" not in p.stem)
    same = [show(BASE, f"lean/QS/Data/{m}.lean") == head(f"lean/QS/Data/{m}.lean") for m in rowmods]
    check(f"{len(rowmods)} row modules (weights, degree, inverses, form) byte-identical", all(same))
    # each row has at least one filled band
    per_row = Counter(re.sub(r"Part\d+$", "", m) for m in changed)
    check("every one of the rows gets a filled band", sorted(per_row) == rowmods, f"{len(rowmods)} rows")


# ---------------------------------------------------------------- 3. Prop 3 reductions
def sym_poly(ts, names):
    xs = sympy.symbols(names)
    out = 0
    for c, code in ts:
        m = c
        for x in xs:
            m *= x ** (code % 256)
            code //= 256
        assert code == 0
        out += m
    return sympy.expand(out), xs


def prop3_audit():
    print("== 3. M148 Prop 3 static reductions")
    for side in ("1", "2"):
        for w in ("1", "2", "3"):
            mod = f"M152StaticM148Prop3Side{side}W{w}Reduction"
            rel = f"lean/QS/Data/{mod}.lean"
            do, dn = defs(show(BASE, rel)), defs(head(rel))
            kept = set(do) - {"replay"}
            check(f"{mod}: all old definitions except replay unchanged; added cert, rootTarget",
                  all(do[k] == dn[k] for k in kept) and set(dn) - set(do) == {"cert", "rootTarget", "rootTarget_0"}
                  and "replay" not in dn)
            src = json.loads(head(f"swarm/M152/cert/static_M148_prop3_side{side}_w{w}.json"))
            names = src["ring"]["vars"]
            norm = [s for s in src["steps"] if s["op"] == "normalize"][0]
            tgt = [s for s in src["steps"] if s["op"] == "identity"][0]["target"]
            j = names.index(norm["var"])
            rt, xs = sym_poly(cpoly(mod, "rootTarget"), names)
            t, _ = sym_poly(cpoly(mod, "target"), names)
            printed = sympy.expand(sympy.sympify(tgt.replace("^", "**"), locals={n: x for n, x in zip(names, xs)}))
            wts = [norm["weights"].get(n, 0) for n in names]
            degs = {sum(e * wt for e, wt in zip(mon, wts)) for mon in sympy.Poly(rt, *xs).monoms()}
            lam = sympy.simplify(t / printed)
            st = dn["cert"][1]
            check(f"  {mod}: a is var {j}, statement uses atOne {j}",
                  f"Cert.Branch.atOne {j} " in head(f"lean/QS/Statements/{mod}Accept.lean") and f".normalize {j} " in st)
            check(f"  {mod}: rootTarget weighted-homogeneous {norm['weights']}", len(degs) == 1, f"degree {degs}")
            check(f"  {mod}: rootTarget at {norm['var']}=1 equals target", sympy.expand(rt.subs(xs[j], 1) - t) == 0)
            check(f"  {mod}: target = {lam} * printed JSON target", lam.is_Rational and lam != 0)
            # rootTarget is the target's homogenization: a-free part equals target's top-weight part
            check(f"  {mod}: cert arity {len(names)}, roots, nonzero, some rootTarget",
                  st.startswith(f"⟨{len(names)}, roots, nonzero, some rootTarget,"))


# ---------------------------------------------------------------- 4. M164
def m164_audit():
    print("== 4. M164 E3, E4, E5 against census8.txt and G_cert.py")
    sys.path.insert(0, str(ROOT / "swarm/M164/cert"))
    from polyparse import CTX, parse
    raw = (ROOT / "swarm/M164/brief/census8.txt").read_bytes()
    check("census8.txt sha256 pinned", hashlib.sha256(raw).hexdigest().startswith("1564fa6902d7"))
    P = {k: parse(s) for k, s in (l.split(" ", 1) for l in raw.decode().splitlines())}
    u, v, z, r = CTX.gens()
    ZERO = CTX.from_dict({})
    w = v**2 - 4*r*v + 2*(r**2 + 1)
    Z = (4*r**2 + 2)*v - 2*r*(r**2 + 1)
    L = lambda mod, ref: to_flint(cpoly(mod, ref), CTX)

    def pos(p, q):
        lam = ratio(p, q)
        return lam is not None and lam > 0

    def holds(mod, pairs):
        return sum((L(mod, a) * L(mod, b) for a, b in pairs), ZERO) == 0

    # E3
    for label, name, pairs in sums("M164ConicRows"):
        bs = [L("M164ConicRows", b) for a, b in pairs]
        ok = len(pairs) == 4 and pos(bs[0], P[label]) and ratio(bs[1], w) and ratio(bs[2], z - Z) \
            and ratio(bs[3], u - r*v) and holds("M164ConicRows", pairs)
        check(f"E3 M164ConicRows {name} ({label}): c*{label} - q w - cz (z-Z) - cu (u-rv) = 0, "
              f"census row the subject", bool(ok))
    # G_cert steps 2-4
    def zc(p):
        d = {}
        for e, c in p.terms():
            d.setdefault(e[2], {})[(e[0], e[1], 0, e[3])] = c
        return {k: CTX.from_dict(t) for k, t in d.items()}
    H = zc(P["H30"]); alpha, beta, gamma = H[2], H.get(1, ZERO), H.get(0, ZERO)

    def zdiv(p):
        co = zc(p); cs = [co.get(j, ZERO) for j in range(max(co) + 1)]
        while len(cs) > 2:
            top = cs.pop(); m = len(cs); cs = [x * alpha for x in cs]
            cs[m - 1] -= top * beta; cs[m - 2] -= top * gamma
        return (cs + [ZERO, ZERO])[1], cs[0]
    A30, B30 = zdiv(P["W30"]); A41, B41 = zdiv(P["H41"])
    N = lambda A, B: alpha*B*B - beta*A*B + gamma*A*A
    N30, N41 = N(A30, B30), N(A41, B41)
    on1 = lambda p: p.compose(r*v, v, z, r)
    q30, r30 = divmod(on1(N30), w); q41, r41 = divmod(on1(N41), w)
    a30q, a30r = divmod(on1(A30), w)
    check("G_cert: w | n30, w | n41, w does not divide A30(rv,v)", r30 == 0 and r41 == 0 and a30r != 0)
    check("G_cert: v-degrees q30 = 6, q41 = 8", q30.degrees()[1] == 6 and q41.degrees()[1] == 8)
    # E4
    ld = sums("M164LineDivision")
    for (label, name, pairs), Nk, qk, qname in zip(ld, (N30, N41), (q30, q41), ("q30", "q41")):
        bs = [L("M164LineDivision", b) for a, b in pairs]
        as_ = [L("M164LineDivision", a) for a, b in pairs]
        # pairs: (c, N_k), (-w, q_k), (cofactor, u - rv)
        ok = pairs[0][1].startswith("QS.Cert.Data.M164Norms.") and pos(bs[0], Nk) and ratio(as_[1], w) \
            and ratio(bs[2], u - r*v) and holds("M164LineDivision", pairs)
        check(f"E4 M164LineDivision {name} ({label}): imported step-3 norm {pairs[0][1].split('.')[-1]}", bool(ok))
        alias = defs(head("lean/QS/Data/M164LineDivision.lean"))[qname][1]
        check(f"E4 alias {qname} := {alias} is a positive multiple of n{qname[1:]}/w",
              pos(L("M164LineDivision", qname), qk) and any(b == alias for a, b in pairs))
    # the borrowed norms are the ones M164NormsAccept checks
    nsum = {lab: pr for lab, _, pr in sums("M164Norms")}
    check("E4 M164Norms.p1 / p7 are the subjects of its N30 / N41 identities",
          nsum["N30"][0][1] == "p1" and nsum["N41"][0][1] == "p7")
    # E5
    label, name, pairs = sums("M164A30Remainder")[0]
    bs = [L("M164A30Remainder", b) for a, b in pairs]
    rem = L("M164A30Remainder", "remainder")
    ok = pairs[0][1] == "QS.Cert.Data.M164RowDivision.p5" and pos(bs[0], A30) and ratio(bs[1], w) \
        and ratio(bs[2], u - r*v) and pos(rem, a30r) and holds("M164A30Remainder", pairs)
    check("E5 M164A30Remainder: imported RowDivision.p5 = c*A30; remainder = c'*rem(A30(rv,v), w)", bool(ok))
    rd = {lab: pr for lab, _, pr in sums("M164RowDivision")}
    check("E5 RowDivision.p5 is the A30 factor of the W30 pseudo-division", ("p4", "p5") in rd["W30"]
          and pos(L("M164RowDivision", "p5"), A30) and pos(L("M164RowDivision", "p1"), P["W30"]))
    for nm, q in (("Q30", q30), ("Q41", q41)):
        s = head(f"lean/QS/Statements/M164{nm}AtFiveAccept.lean")
        content = int(re.search(rf"M164LineDivision\.{nm.lower()} (\d+) (\d+)", s)[2])
        deg = int(re.search(rf"M164LineDivision\.{nm.lower()} (\d+)", s)[1])
        check(f"E5 {nm}AtFive: degree {deg} = generic v-degree, content {content} > 0",
              deg == q.degrees()[1] and content > 0)


# ---------------------------------------------------------------- 5. vacuity
def canon(ts):
    """(scalar, key): a constant polynomial c gives (c, ()); any other gives (+-1, its term list with a positive
    leading coefficient). Stored polynomials that are only proportional keep distinct keys (a real relation)."""
    if not ts:
        return 0, None
    items = sorted((m, c) for c, m in ts if c)
    if not items:
        raise ValueError(f"explicit zero coefficients only: {ts[:3]}")
    if len(items) == 1 and items[0][0] == 0:
        return items[0][1], ()
    s = 1 if items[0][1] > 0 else -1
    return s, tuple((m, c * s) for m, c in items)


def vacuity(mod):
    out = []
    for label, name, pairs in sums(mod):
        live = []
        for a, b in pairs:
            sa, ka = canon(cpoly(mod, a)); sb, kb = canon(cpoly(mod, b))
            if sa and sb:
                live.append((sa * sb, tuple(sorted(k for k in (ka, kb) if k))))
        bal = Counter()
        for s, k in live:
            bal[k] += s
        if len(live) < 2:
            out.append(f"{name} ({label}): fewer than two live products")
        elif not any(bal.values()):
            out.append(f"{name} ({label}): products cancel symbolically")
    return out


def vacuity_audit():
    print("== 5. vacuity scan")
    for mod in ("NZeroC2Lifts", "NZeroC7Axis", "NZeroVertex135", "NZeroVertex123", "M164ConicRows",
                "M164RowDivision", "M164Norms", "M164LineDivision", "M164A30Remainder"):
        n = len(sums(mod))
        bad = vacuity(mod)
        check(f"{mod}: {n} identities, none holds for any data", not bad, "; ".join(bad))
    for pos in ("123", "135"):
        text = head(f"lean/QS/Data/NZeroC2Corrections{pos}.lean")
        ok = True
        for m in re.finditer(r"def (sum\d+) : List \(CPoly × CPoly\) :=\n  \[(.*?)\]\n\n", text, re.S):
            items = [re.fullmatch(r"\((full\w+P\d+), (.*)\)", it).groups() for it in re.split(r",\n\s*", m[2].strip())]
            h = [i for i in items if re.fullmatch(r"\[\(\d+, 256\^4\)\]", i[1])]
            rest = [i for i in items if i not in h]
            ok &= len(h) == 1 and int(re.search(r"P(\d+)", h[0][0])[1]) >= 9
            ok &= all(re.fullmatch(r"shiftP \(-\d+\) 0 \(atGZero QS\.Cert\.Data\.NZeroC2Lifts\.p\d+\)", b) for a, b in rest)
            ok &= all(int(re.search(r"P(\d+)", a)[1]) < 9 for a, b in rest) and len(rest) >= 2
            # lift factors at g=0: count the live ones (a factor may vanish at g=0)
            live = [a for a, b in rest
                    if any(c for c, code in cpoly("NZeroC2Lifts", re.search(r"(p\d+)\)$", b)[1]) if code < 256**4)]
            dead = [a for a, b in rest if a not in live]
            ok &= len(live) >= 2
            print(f"   {pos} {m[1]}: h*{h[0][0]} against {len(live)} live lift terms"
                  + (f"; zero at g=0: {dead}" if dead else ""))
        check(f"NZeroC2Corrections{pos}: each sum is c*h*P(9+r) against live C2 lift terms on P0..P8", ok)


if __name__ == "__main__":
    statement_audit()
    weighted_audit()
    prop3_audit()
    m164_audit()
    vacuity_audit()
    print(f"\n{len(fails)} failures" + (": " + ", ".join(fails) if fails else ""))
