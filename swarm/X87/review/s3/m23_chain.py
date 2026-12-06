"""Referee check (X87 session 3): the lane's eliminated full-speed equations, recomputed in M23's engine lineage.

For one of the lane's elimination outputs (full_elim.py json: pivot list and remaining equations) and a random
rational point of its free variables, this script recomputes every remaining equation in M23's engine, independent
of X87's exporter, elimination code and presentation formulas:

* Pass A (symbolic): PoleEngine (review/s2/m23_pole.py) at r = -1, germ x = J(1 + sum X_j h^j),
  l = J sum P_j h^j - x, torsion from M23's Riccati, X1 and P1 the free values, X2..X_{D-1}, P2..P_{D-1} symbolic
  with the exact jet-weight cut 2D, all unknown lower profile constants symbolic.  The h^0..h^2 coefficients of every
  lower row are solved for b02, b20, c30, pp by our own unit pivots (no lane formula is used; the lane's presentation
  is compared afterwards).  Then the lane's lower pivot ROWS are solved for the same unknowns; the lane solves
  Ric_h(j-1) -> X_{j-1} and C32_h(j) -> T_{j-2}, whereas here torsion is Riccati's, so C32_h(j) is solved for X_{j-1}.
  The solution of the pivot equations is unique, so the remaining rows' values do not depend on the order.
* Pass B (numeric germ): all lower quantities numeric, the upper constants (B5, j4, I6) symbolic; the lane's
  level-6 pivot rows are solved for the lane's upper unknowns.
* Every remaining equation (value of the row at the solution) is compared with the lane's remaining polynomial at
  the same point, allowing a fixed phase 1 or J per row (the lane stores J-odd rows divided by J).

Usage: swarm/sw run X87 swarm/X87/review/s3/m23_chain.py <chain json tag> <depth> --seed s [--x1 0] [--complex]
"""
import argparse
import json
import os
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, "swarm/X87/review/s2")
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, Ordering  # noqa: E402
from m23_pole import PoleEngine, Solver, ROWS  # noqa: E402
from m23_laurent_compare import LOWER, UPPER  # noqa: E402

ODD_PHYS = {"b11", "c21", "c03", "e31", "e13", "g41", "g23", "g05"}


def build(E, top):
    E.setB()
    E.first_order()
    rows = {}
    for m in range(2, top + 1):
        c, ode = E.level(m)
        for j in range(2, m):
            rows["C%d%d" % (m, j)] = c[j]
        rows["Q%d" % m] = ode
    return rows


def coef(E, rows, label):
    nm, j = label.split("_h")
    m = int(nm[1])
    return E.power(rows[nm], 2 * m - 2 * int(j))


def pair(E, p):
    iJ = E.idx["J"]
    a = b = fmpq(0)
    for m, c in p.to_dict().items():
        assert all(d == 0 for i, d in enumerate(m) if i != iJ), "not a constant: %s" % str(p)[:200]
        if m[iJ] == 0:
            a = c
        else:
            b = c
    return a, b


class ForcedSolver(Solver):
    def force(self, label, p, var):
        """solve p = 0 for var; None if p is not linear in var with a constant unit coefficient (yet)."""
        E = self.E
        p = self.image(p)
        i = E.idx[var]
        if self.val[var] != E.g[var] or p.degrees()[i] != 1:
            return None
        a = p.derivative(i)
        inv = self.unit_inverse(a)
        if inv is None:
            return None
        v = E.red0(-(p - E.g[var] * a) * inv)
        sub = [v if n == var else E.g[n] for n in E.names]
        self.val = {n: (E.red0(w.compose(*sub)) if w.degrees()[i] > 0 else w) for n, w in self.val.items()}
        self.pivots.append((label, var))
        return v


def run_pivots(sol, E, rows, todo):
    """todo: list of (label, myvar).  Process in the lane's order, deferring a pivot whose coefficient still
    contains unknowns; fail if stuck."""
    pending = list(todo)
    while pending:
        progress = False
        rest = []
        for lab, var in pending:
            if sol.force(lab, coef(E, rows, lab), var) is None:
                rest.append((lab, var))
            else:
                progress = True
        if not progress:
            raise RuntimeError("stuck at pivots %s" % rest)
        pending = rest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chain")
    ap.add_argument("depth", type=int)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--x1", default=None, help="fix X1 (e.g. 0, 1, -1); default random")
    ap.add_argument("--complex", action="store_true", help="b11, c03 free (stored /J), c21 = g23 = 0 (fullg chain)")
    ap.add_argument("--same", default=None, help="nu,X1 to reuse (ratio tests)")
    o = ap.parse_args()
    t0 = time.time()
    D = o.depth
    rnd = random.Random(o.seed)
    rat = lambda: fmpq(rnd.choice([-1, 1]) * rnd.randint(1, 40), rnd.randint(1, 11))
    nu, X1, I2, d, P1 = rat(), rat(), rat(), rat(), rat()
    while X1 * (1 - X1 * X1) == 0:      # random X1 off the exceptional slopes 0, +-1 (charts --ix --disc)
        X1 = rat()
    if o.x1 is not None:
        X1 = fmpq(int(o.x1))
    if o.same:
        a, b = o.same.split(",")
        nu, X1 = fmpq(*map(int, a.split("/"))) if "/" in a else fmpq(int(a)), \
            fmpq(*map(int, b.split("/"))) if "/" in b else fmpq(int(b))
    b11s = c03s = fmpq(0)
    zeros = {"c21", "g23"} if o.complex else {"b11", "c21", "c03", "e13", "e31", "g41", "g05", "g23"}
    if o.complex:
        b11s, c03s = rat(), rat()
    free = {"nu": nu, "X1": X1, "I2": I2, "d": d, "P1": P1, "b11": b11s, "c03": c03s}
    print("chain %s depth %d seed %d free point %s, zero %s" % (o.chain, D, o.seed,
          {k: str(v) for k, v in free.items()}, sorted(zeros)), flush=True)
    src = Path(os.environ.get("X87_POLE_SCRATCH", "swarm/X87/scratch")) / (o.chain + ".json")
    lane = json.loads(src.read_text())
    lctx = fmpq_mpoly_ctx.get(lane["names"], Ordering.lex)

    def phys(name, stored):
        return (fmpq(0), stored) if name in ODD_PHYS else stored

    fixedA = {"I2": I2, "j2": nu * d / 2}
    for z in zeros:
        fixedA[z] = fmpq(0)
    if o.complex:
        fixedA["b11"], fixedA["c03"] = phys("b11", b11s), phys("c03", c03s)
    # profile constants the lane never pivots (within depth D) are free variables of its remaining equations:
    # give them random values here and in the lane's polynomials
    pivoted = {var for lab, var in lane["pivots"] if int(lab.split("_h")[1]) <= D}
    extra = {}
    for c in LOWER + UPPER:
        if c not in fixedA and c not in pivoted and c not in ("b02", "b20", "c30", "pp"):
            extra[c] = rat()
    if extra:
        print("lane-free profile constants set to random values:", {k: str(v) for k, v in extra.items()}, flush=True)
    for c, v in extra.items():
        if c in LOWER:
            fixedA[c] = phys(c, v)
    lower_unknown = [c for c in LOWER if c not in fixedA]
    # ---------------- pass A
    jv = {"x2": (fmpq(0), X1), "l2": (fmpq(0), P1 - X1)}
    EA = PoleEngine(fmpq(-1), nu, 2 * (D - 1), 2 * (D - 1), None, 2 * D, even=True, upper=False, fixed=fixedA,
                    jetvals=jv)
    rowsA = build(EA, 4)
    print("pass A built %.0fs, symbols %s" % (time.time() - t0, [n for n in EA.names if n not in "TkJuv"]),
          flush=True)
    sol = ForcedSolver(EA, ["b02", "b20", "c30", "pp"])
    z = EA.red((EA.tau - EA.g["I2"]) * EA.nui)
    assert all(EA.power(z, e).is_zero() for e in (0, 1, 2)), "spin not O(h)"
    lowrows = [s for m in (2, 3, 4) for s in ROWS[m]]
    for j in range(3):
        for s in lowrows:
            r = sol.impose("%s_h%d" % (s, j), coef(EA, rowsA, "%s_h%d" % (s, j)))
    print("presentation pivots", sol.pivots, "left", [(l, str(p)[:80]) for l, p in sol.left], flush=True)
    assert not sol.left, "h^0..h^2 rows not solved by the presentation"
    # compare with the lane's presentation (stored b11, c21, c03 = physical / J)
    g = EA.g
    pp = sol.val["pp"]
    i = nu * I2
    c21s = fmpq(0)
    lane_pp = nu ** 2 * (P1 + d * X1 - I2 ** 2) + 2 * nu * I2
    checks = {"pp": EA.red0(pp - lane_pp),
              "b20": EA.red0(sol.val["b20"] - (d - lane_pp + b11s + 1) / 2),
              "b02": EA.red0(sol.val["b02"] - ((d - lane_pp + b11s + 1) / 2 - b11s - fmpq(1, 2))),
              "c30": EA.red0(sol.val["c30"] - ((sol.val["c12"] if "c12" in EA.idx else EA.ctx.constant(extra["c12"])) + c21s - c03s
                                         + fmpq(1, 6)))}
    print("lane presentation formulas reproduced:", {k: v.is_zero() for k, v in checks.items()}, flush=True)
    assert all(v.is_zero() for v in checks.values())
    # lane's lower pivots, translated
    todo = []
    for lab, var in lane["pivots"]:
        nm = lab.split("_h")[0]
        j = int(lab.split("_h")[1])
        if nm == "Ric" or (nm[1] == "5") or j > D:
            continue
        if var[0] == "P" and var[1:].isdigit():
            todo.append((lab, "l%d" % (2 * int(var[1:]))))
        elif var[0] == "T" and var[1:].isdigit():
            assert int(var[1:]) == j - 2
            todo.append((lab, "x%d" % (2 * (j - 1))))
        else:
            todo.append((lab, var))
    run_pivots(sol, EA, rowsA, todo)
    print("pass A pivots", sol.pivots[4:], flush=True)
    unsolved = [n for n in EA.xj + EA.lj + lower_unknown if not sol.val[n].is_constant()]
    known = {}
    for n in EA.xj + EA.lj + lower_unknown:
        v = sol.val[n]
        if all(dd == 0 for k, dd in enumerate(v.degrees()) if EA.names[k] != "J"):
            known[n] = pair(EA, v)
    print("lower quantities not solved (stay symbolic):", [n for n in EA.xj + EA.lj + lower_unknown if n not in known],
          flush=True)
    # the I4 identity
    if "I4" in known:
        I4v = EA.ctx.constant(known["I4"][0]) + EA.ctx.constant(known["I4"][1]) * g["J"]
        p_ = EA.ctx.constant(lane_pp)
        idt = EA.red0(4 * nu * I4v + i * p_ + 2 * d * p_ - 6 * d * i - p_ + d * nu ** 2 * X1)
        print("4 nu I4 = -i p - 2 d p + 6 d i + p - d nu^2 X:", idt.is_zero(), flush=True)
    remA = {}
    for lab, poly in lane["remaining"].items():
        nm = lab.split("_h")[0]
        if nm[1] != "5" and int(lab.split("_h")[1]) <= D:
            remA[lab] = sol.image(coef(EA, rowsA, lab))
    # ---------------- pass B
    fixedB = dict(fixedA)
    for c, v in extra.items():
        fixedB[c] = phys(c, v)
    for n in lower_unknown:
        if n in known:
            fixedB[n] = known[n]
    jvB = dict(jv)
    for n in EA.xj + EA.lj:
        jvB[n] = known[n]
    EB = PoleEngine(fmpq(-1), nu, 2 * (D - 1), 2 * (D - 1), None, None, even=True, upper=True, fixed=fixedB,
                    jetvals=jvB)
    rowsB = build(EB, 5)
    print("pass B built %.0fs, symbols %s" % (time.time() - t0, [n for n in EB.names if n not in "TkJuv"]),
          flush=True)
    solB = ForcedSolver(EB, [])
    ok = True
    # consistency: lane's lower pivot rows vanish, lower remaining equal pass A, level-6 rows vanish at h^0..h^3
    for lab, var in lane["pivots"]:
        nm = lab.split("_h")[0]
        if nm == "Ric" or nm[1] == "5" or int(lab.split("_h")[1]) > D:
            continue
        if not coef(EB, rowsB, lab).is_zero():
            ok = False
            print("  pass B: lower pivot row %s not zero" % lab, flush=True)
    for s in lowrows + ROWS[5]:
        for j in range(3 if s in lowrows else 4):
            if not coef(EB, rowsB, "%s_h%d" % (s, j)).is_zero():
                ok = False
                print("  pass B: %s_h%d not zero" % (s, j), flush=True)
    print("pass B: lane's lower pivot rows and all rows at h^0..h^2 (level 6: h^0..h^3) vanish:", ok, flush=True)
    todoB = [(lab, var) for lab, var in lane["pivots"] if lab.split("_h")[0][1:2] == "5" and int(lab.split("_h")[1]) <= D]
    run_pivots(solB, EB, rowsB, todoB)
    print("pass B pivots", solB.pivots, flush=True)
    # ---------------- compare
    env = {"nu": nu, "ni": 1 / nu, "I2": I2, "d": d, "X1": X1, "P1": P1, "b11": b11s, "c03": c03s, "h": fmpq(0),
           "J": fmpq(0)}
    if X1 != 0:
        env["ix"] = 1 / X1
    if X1 * X1 != 1:
        env["idisc"] = 1 / (1 - X1 * X1)
    if not o.complex:
        for zname in zeros:
            env[zname] = fmpq(0)
    env.update(extra)
    allmatch = True

    def mine_dict(E, p, syms):
        """my value as {exponents over syms (stored, odd ones /J): (a, b)}; physical odd symbol s = J * stored."""
        sub = [(E.g["J"] * E.g[n] if (n in syms and n in ODD_PHYS) else E.g[n]) for n in E.names]
        p = E.red0(p.compose(*sub))
        iJ = E.idx["J"]
        out = {}
        for m, c in p.to_dict().items():
            assert all(e == 0 for k, e in enumerate(m) if E.names[k] not in syms and k != iJ), \
                "unexpected symbol in %s" % str(p)[:200]
            key = tuple(int(m[E.idx[s]]) if s in E.idx else 0 for s in syms)
            a, b = out.get(key, (fmpq(0), fmpq(0)))
            out[key] = (a + c, b) if m[iJ] == 0 else (a, b + c)
        return {k: v for k, v in out.items() if v != (0, 0)}

    for lab in sorted(lane["remaining"], key=lambda k: (int(k.split("_h")[1]), k)):
        if int(lab.split("_h")[1]) > D:
            continue
        nm = lab.split("_h")[0]
        lp = fmpq_mpoly(lane["remaining"][lab], lctx)
        img = [lctx.constant(env[s]) if s in env else lctx.gen(k) for k, s in enumerate(lane["names"])]
        lv = lp.compose(*img)
        syms = [s for k, s in enumerate(lane["names"]) if lv.degrees()[k] > 0]
        E = EA if nm[1] != "5" else EB
        mine = remA[lab] if nm[1] != "5" else solB.image(coef(EB, rowsB, lab))
        if nm[1] != "5":
            vb = coef(EB, rowsB, lab)
            if not EB.red0(vb - mine.compose(*[EB.g[n] if n in EB.idx else EB.zero for n in EA.names],
                                             ctx=EB.ctx)).is_zero():
                print("  %s: pass A and pass B values differ" % lab, flush=True)
                ok = False
        msyms = [n for k, n in enumerate(E.names) if mine.degrees()[k] > 0 and n not in ("J",)]
        allsyms = sorted(set(syms) | set(msyms))
        try:
            md = mine_dict(E, mine, allsyms)
        except AssertionError as err:
            print("  %s: %s" % (lab, err), flush=True)
            allmatch = False
            continue
        ld = {}
        for m, c in lv.to_dict().items():
            key = tuple(int(m[lane["names"].index(s)]) if s in lane["names"] else 0 for s in allsyms)
            ld[key] = c
        phase = None
        for ph in ("1", "J"):
            want = {k: ((c, fmpq(0)) if ph == "1" else (fmpq(0), c)) for k, c in ld.items()}
            if want == md:
                phase = ph
        if phase is None:
            allmatch = False
        print("  %-7s symbols %s, %d coefficient(s); lane %s | M23 %s | %s" % (lab, allsyms, len(ld),
              str(next(iter(ld.values()), 0))[:30], str(next(iter(md.values()), 0))[:60],
              "MATCH phase " + phase if phase else "DIFFER"), flush=True)
    print("CHAIN_MATCH" if (allmatch and ok) else "CHAIN_MISMATCH", "%.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
