"""Tests of qslib.weights (weights as written, guard rows, Kummer substitution, line restriction), of write_input's
guard_weight, of the F4 profile parser qslib.msolve.f4_profile and of the command lines weights / reweight / profile.
No msolve binary is needed.  The independent references: sympy (substitution and expansion), plain evaluation mod p,
a regex parser of the written files, brute force for lambda*, and swarm/M104/prof104.py where it exists."""
import os
import random
import re
import subprocess
import sys
from fractions import Fraction

import pytest

from qslib import msolve as M
from qslib import weights as W

P = 65521
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def parsed_of(text):
    p = M.parse_input(text)
    assert p.report.ok, p.report.summary()
    return p


def regex_parse(text):
    """An independent reader of a strict file: [{exponent tuple: coefficient mod p}] (as swarm/M104/review/kcheck.py)."""
    lines = text.split("\n")
    names = lines[0].split(",")
    p = int(lines[1])
    out = []
    for piece in "".join(lines[2:]).split(","):
        f = {}
        for sign, term in re.findall(r"([+-]?)([^+-]+)", piece):
            c, e = 1, [0] * len(names)
            for fac in term.split("*"):
                if fac.isdigit():
                    c *= int(fac)
                else:
                    v, _, k = fac.partition("^")
                    e[names.index(v)] += int(k or 1)
            f[tuple(e)] = (f.get(tuple(e), 0) + (-c if sign == "-" else c)) % p
        out.append({k: c for k, c in f.items() if c})
    return names, p, out


def sympy_dicts(exprs, gens, p):
    import sympy
    out = []
    for ex in exprs:
        d = sympy.Poly(sympy.expand(ex), *gens).as_dict()
        out.append({k: int(c) % p for k, c in d.items() if int(c) % p})
    return out


def evaluate(f, point, p):
    s = 0
    for e, c in f.items():
        t = c
        for x, k in zip(point, e):
            if k:
                t = t * pow(x, k, p) % p
        s += t
    return s % p


# ---------------------------------------------------------------------------------------------------------------------
# weights as written, guard rows, median, lambda*
# ---------------------------------------------------------------------------------------------------------------------

def test_read_weights():
    p = parsed_of("x,y,z,w\n65521\nx^6*y^2+x^3*z^4-1,\ny^4-x^9,\nw*x^3-2\n")
    assert W.read_weights(p) == {"x": 3, "y": 2, "z": 4, "w": 1}
    unused = parsed_of("x,y\n65521\nx^2-1\n")              # y occurs nowhere (a warning, not an error)
    assert W.read_weights(unused) == {"x": 2, "y": 1}


# synthetic copies of the guard rows of today's inputs (variables in their order)
SHAPES = {
    # M93's gate edge (unitedge.py): zg t v - 1, guard of parameters only, in the middle of the variables
    "m93_edge": ("s1v,nr2,t,v,zg,u\n65521\ns1v^3*t+nr2^2*v-u,\nnr2^2*u^2-t*v,\nzg*t*v-1\n", [("zg", 2, 1)]),
    # M93's chart unit (unit3.py): zg (h0) g0 s0 - 1 with tau
    "m93_chart": ("s1v,t,u,v,zg,tau\n65521\ns1v^3*tau-t*u*v,\ns1v^6-tau^4,\nzg*t*u*v-1\n", [("zg", 2, 1)]),
    # X43's PLANEBOUND units: zg h0 g0 (8 h0 + g0) - 1, three terms, guard variable before the parameters
    "x43": ("a2,a3,zg,n,h0,g0\n65521\na2*a3-h0*n,\na3^2-g0,\n8*zg*h0^2*g0+zg*h0*g0^2-1\n", [("zg", 2, 1)]),
    # Z_0 (M97): two guards, a parameter-only one and one with unknowns; and a target row
    "z0": ("zg0,zg1,zt,x,y,h\n65521\nx^2-h,\nzg0*h-1,\nzg1*x*y+zg1*h-1,\nzt*x-zt*y-1\n",
           [("zg0", 1, 1), ("zg1", 2, 1), ("zt", 3, 1)]),
    # an already weighted guard (M104's P3 form zt^4), and a negative constant
    "weighted": ("x,zt,t\n65521\nx^2-t,\n3*zt^4*x*t-5\n", [("zt", 1, 4)]),
    # not guards: z in two rows; two exponents; a second z-free term; a non-constant z-free term
    "none": ("z,x,y,u,v,w,a\n65521\nz*x-1,\nz*y-x,\nu^2*x+u*y-1,\nv*x-1+y,\nw*x-y,\na-x\n", []),
}


@pytest.mark.parametrize("shape", sorted(SHAPES))
def test_guard_detection_on_the_shapes_of_today(shape):
    text, want = SHAPES[shape]
    got = [(g.name, g.row, g.weight) for g in W.guard_variables(parsed_of(text))]
    assert got == want


def test_unknowns_median_and_parameters_checked():
    p = parsed_of(SHAPES["m93_edge"][0])
    assert W.unknown_variables(p, ["t", "v"]) == ["s1v", "nr2", "u"]
    assert W.median_unknown_weight(p, ["t", "v"]) == 2          # weights s1v 3, nr2 2, u 1: the low median of 1, 2, 3
    with pytest.raises(ValueError):
        W.unknown_variables(p, ["t", "nope"])
    q = parsed_of("x,y,z,t,zg\n65521\nx^3-y^2*t,\nz^4-x^6,\nzg*t-1\n")
    # weights x 3, y 2, z 4 -> sorted 2, 3, 4 -> low median 3; at scale 2: 6
    assert W.median_unknown_weight(q, ["t"]) == 3 and W.median_unknown_weight(q, ["t"], scale=2) == 6


def brute_lambda(rows):
    """lambda* by brute force on a grid of 1/24 steps in [0, 20]: per row the largest grid value at which the top
    form of lambda U + P has a term below U_max (0 if none), maximised over the rows (independent of _lam_c)."""
    best = Fraction(0)
    for pts in rows:
        um = max(u for u, _ in pts)
        bad = [Fraction(0)]
        for k in range(0, 24 * 20):
            x = Fraction(k, 24)
            top = max(x * u + p for u, p in pts)
            if any(u != um for u, p in pts if x * u + p == top):
                bad.append(x)
        best = max(best, max(bad))
    return best


def test_lambda_star_against_brute_force():
    text = "x,y,t,u,zg\n65521\nx^2+t^3,\nx*t+t^2+y,\ny^3*u+x*t^4+u^8,\nzg*t*u^9-1,\nt^2-u\n"
    p = parsed_of(text)
    lam = W.lambda_star(p, ["t", "u"])
    # rows 0-2 and 4 without guard; row 4 has no unknown (skipped); row 3 is the guard
    assert lam.value == Fraction(7, 3) and lam.rows == (2,) and lam.K == 3
    assert lam.per_row == {0: Fraction(3, 2), 1: Fraction(1), 2: Fraction(7, 3)}
    names = list(p.variables)
    rows = []
    for i in (0, 1, 2):
        rows.append({(sum(e[names.index(v)] for v in "xy"), sum(e[names.index(v)] for v in "tu")) for e in p.polys[i]})
    assert brute_lambda(rows) == lam.value


# ---------------------------------------------------------------------------------------------------------------------
# the Kummer substitution, reweight, guard weights in the writer
# ---------------------------------------------------------------------------------------------------------------------

def random_family(rng, gens, nterms=6, maxdeg=4, p=P):
    import sympy
    out = []
    for _ in range(3):
        ex = 0
        for _ in range(nterms):
            mon = 1
            for g in gens:
                mon *= g ** rng.randrange(0, maxdeg)
            ex += rng.randrange(1, p) * mon
        out.append(ex)
    return out


def test_kummer_against_sympy_substitution():
    import sympy
    rng = random.Random(7)
    x, y, z, t = gens = sympy.symbols("x y z t")
    for p in (P, 0):
        fam = random_family(rng, gens, p=P if p else 50)
        text, _ = M.format_input(fam, p, ["x", "y", "z", "t"])
        parsed = parsed_of(text)
        got = W.kummer(parsed.polys, {"x": 3, "z": 2}, parsed.variables, p)
        want = sympy_dicts([f.subs({x: x**3, z: z**2}, simultaneous=True) for f in fam], gens, p or 10**30)
        if p:
            assert got == want
        else:      # char 0: the written file holds the primitive integer multiple; compare up to that factor
            for g, w in zip(got, want):
                assert set(g) == set(w)
                k = next(iter(g))
                assert all(Fraction(g[m], w[m]) == Fraction(g[k], w[k]) for m in g)
        # by index, and the inverse view: every exponent of x is a multiple of 3 afterwards
        assert W.kummer(parsed.polys, {0: 3, 2: 2}, None, p) == got
        assert all(e[0] % 3 == 0 and e[2] % 2 == 0 for f in got for e in f)


def test_kummer_refuses():
    p = parsed_of("x,y\n65521\nx^20000*y-1\n")
    with pytest.raises(ValueError):
        W.kummer(p.polys, {"x": 2}, p.variables, P)               # exponent 40000 > 32767
    for bad in ({"x": 0}, {"x": -1}, {"x": True}, {"q": 2}, {"x": 1.5}):
        with pytest.raises(ValueError):
            W.kummer(p.polys, bad, p.variables, P)
    with pytest.raises(ValueError):
        W.kummer(p.polys, {"x": 2}, None, P)                      # names need variables


def test_reweight_file_against_independent_substitution(tmp_path):
    import sympy
    rng = random.Random(11)
    x, y, h, g = gens = sympy.symbols("x y h g")
    fam = random_family(rng, gens)
    guard = h * g * (8 * h + g)
    info0 = M.write_input(tmp_path / "plain.ms", fam, P, ["x", "y", "h", "g"], guards=[guard])
    assert info0.variables == ("zg0", "x", "y", "h", "g")
    info = W.reweight(tmp_path / "plain.ms", tmp_path / "w.ms", {"x": 2}, guard_weight=4)
    text = open(tmp_path / "w.ms").read()
    assert info.sha256 == __import__("hashlib").sha256(text.encode()).hexdigest()
    assert M.lint_text(text).summary() == "OK"
    names, p, polys = regex_parse(text)
    zg = sympy.Symbol("zg0")
    want = sympy_dicts([f.subs(x, x**2) for f in fam] + [zg**4 * guard - 1], [zg] + list(gens), P)
    assert names == ["zg0", "x", "y", "h", "g"] and p == P and polys == want
    # fault injection: the comparison sees a wrong weight and a dropped term
    wrong = sympy_dicts([f.subs(x, x**3) for f in fam] + [zg**4 * guard - 1], [zg] + list(gens), P)
    assert polys != wrong
    dropped = [dict(f) for f in polys]
    dropped[0].pop(next(iter(dropped[0])))
    assert dropped != want
    # guard_weight writes the same file as reweight of the plain one
    text4, _ = M.format_input(fam, P, ["x", "y", "h", "g"], guards=[guard], guard_weight=4)
    info4 = W.reweight(tmp_path / "plain.ms", tmp_path / "g4.ms", guard_weight=4)
    assert open(tmp_path / "g4.ms").read() == text4 and info4.sha256 == M.format_input(
        fam, P, ["x", "y", "h", "g"], guards=[guard], guard_weight=4)[1].sha256
    # an already weighted guard is SET to the new weight (not multiplied); weights of guards may not be given twice
    W.reweight(tmp_path / "g4.ms", tmp_path / "g4b.ms", guard_weight=4)
    assert open(tmp_path / "g4b.ms").read() == text4
    W.reweight(tmp_path / "g4.ms", tmp_path / "g1.ms", guard_weight=1)
    assert open(tmp_path / "g1.ms").read() == open(tmp_path / "plain.ms").read()
    with pytest.raises(ValueError):
        W.reweight(tmp_path / "plain.ms", tmp_path / "x.ms", {"zg0": 2}, guard_weight=4)
    with pytest.raises(ValueError):                              # no guard row in the input
        M.write_input(tmp_path / "ng.ms", fam, P, ["x", "y", "h", "g"])
        W.reweight(tmp_path / "ng.ms", tmp_path / "x.ms", guard_weight=4)


def test_writer_guard_weight_default_is_byte_identical_and_pinned():
    text, info = M.format_input(["x^2-y"], P, ["x", "y"], guards=["x+y"])
    assert text == "zg0,x,y\n65521\n1*x^2+65520*y,\n1*zg0*x+1*zg0*y+65520\n"
    assert M.format_input(["x^2-y"], P, ["x", "y"], guards=["x+y"], guard_weight=1) == (text, info)
    t4, i4 = M.format_input(["x^2-y"], P, ["x", "y"], guards=["x+y"], target="x", guard_weight=4, target_weight=2)
    assert t4 == "zg0,zt,x,y\n65521\n1*x^2+65520*y,\n1*zg0^4*x+1*zg0^4*y+65520,\n1*zt^2*x+65520\n"
    for bad in (0, -1, 40000, True, 2.0):
        with pytest.raises(ValueError):
            M.format_input(["x"], P, ["x"], guards=["x"], guard_weight=bad)
        with pytest.raises(ValueError):
            M.format_input(["x"], P, ["x"], target="x", target_weight=bad)


@pytest.mark.skipif(not os.path.isfile(os.path.join(ROOT, "swarm", "M104", "prof104.py")),
                    reason="swarm/M104/prof104.py (the tool this replaces) is not in this checkout")
def test_reweight_bytes_equal_prof104_rekummer(tmp_path):
    import sympy
    rng = random.Random(5)
    gens = sympy.symbols("x y h g")
    M.write_input(tmp_path / "in.ms", random_family(rng, gens), P, ["x", "y", "h", "g"], guards=[gens[2] * gens[3]])
    W.reweight(tmp_path / "in.ms", tmp_path / "new.ms", {"zg0": 4, "y": 3})
    subprocess.run([sys.executable, os.path.join(ROOT, "swarm", "M104", "prof104.py"), str(tmp_path / "in.ms"),
                    "--par", "h,g", "--rekummer", str(tmp_path / "old.ms"), "--w", "zg0=4,y=3"], check=True,
                   capture_output=True, cwd=ROOT)
    assert open(tmp_path / "new.ms", "rb").read() == open(tmp_path / "old.ms", "rb").read()


# ---------------------------------------------------------------------------------------------------------------------
# restriction to a line
# ---------------------------------------------------------------------------------------------------------------------

def test_random_lines_reproduce_cal104():
    assert W.random_lines(2, P, 104) == [((62912, 57139), (1281, 12968))]       # M105 PRIOR_ART Sec. 4, cal104
    two = W.random_lines(3, P, 1, count=2)
    assert len(two) == 2 and all(len(a) == len(b) == 3 for a, b in two) and two[0] != two[1]
    assert all(1 <= x < 1000 for a, b in W.random_lines(2, 0, 3) for x in a + b)


@pytest.mark.parametrize("nparams", [1, 2, 3])
def test_restriction_agrees_with_evaluation_on_the_line(nparams):
    import sympy
    rng = random.Random(100 + nparams)
    pn = ["t", "u", "v"][:nparams]
    gens = sympy.symbols(["x", "y"] + pn)
    fam = random_family(rng, gens, nterms=8, maxdeg=5)
    text, _ = M.format_input(fam, P, [str(s) for s in gens], guards=[gens[2] + 1])
    parsed = parsed_of(text)
    (a, b), = W.random_lines(nparams, P, 9)
    line = W.restrict_to_line(parsed, pn, a, b)
    names = list(parsed.variables)
    assert list(line.variables) == [v for v in names if v not in pn[1:]] and line.char == P
    for _ in range(20):
        t0 = rng.randrange(P)
        vals = {v: rng.randrange(P) for v in names}
        for i, v in enumerate(pn):
            vals[v] = (a[i] + b[i] * t0) % P
        full = [vals[v] for v in names]
        lp = [t0 if v == pn[0] else vals[v] for v in line.variables]
        assert [evaluate(f, full, P) for f in parsed.polys] == [evaluate(g, lp, P) for g in line.polys]
    # fault injection: a dropped term or a wrong coefficient in the restriction is seen at random points of the line
    for fault in ("drop", "coef"):
        bad = [dict(g) for g in line.polys]
        k = next(iter(bad[0]))
        if fault == "drop":
            bad[0].pop(k)
        else:
            bad[0][k] = (bad[0][k] + 1) % P
        seen = False
        for _ in range(5):
            t0 = rng.randrange(P)
            vals = {v: rng.randrange(P) for v in names}
            for i, v in enumerate(pn):
                vals[v] = (a[i] + b[i] * t0) % P
            lp = [t0 if v == pn[0] else vals[v] for v in line.variables]
            seen |= evaluate(parsed.polys[0], [vals[v] for v in names], P) != evaluate(bad[0], lp, P)
        assert seen
    # and against sympy's substitution
    tt = sympy.Symbol(pn[0])
    sub = {gens[2 + i]: a[i] + b[i] * tt for i in range(nparams)}
    zg = sympy.Symbol("zg0")
    want = sympy_dicts([f.subs(sub, simultaneous=True) for f in fam] + [zg * (a[0] + b[0] * tt + 1) - 1],
                       [zg] + list(gens[:2]) + [tt], P)
    assert line.polys == want


def test_restriction_char0_and_name():
    p = parsed_of("x,t,u\n0\nx^2-t*u,\nx*t-3*u+1\n")
    line = W.restrict_to_line(p, ["t", "u"], (Fraction(1, 2), 2), (3, -1), name="s")
    assert line.variables == ("x", "s")
    # x^2 - (1/2 + 3s)(2 - s) = x^2 + 3 s^2 - 11/2 s - 1;  x(1/2 + 3s) - 3(2 - s) + 1 = 3xs + x/2 + 3s - 5
    assert line.polys[0] == {(2, 0): 1, (0, 2): 3, (0, 1): Fraction(-11, 2), (0, 0): -1}
    assert line.polys[1] == {(1, 1): 3, (1, 0): Fraction(1, 2), (0, 1): 3, (0, 0): -5}
    with pytest.raises(ValueError):
        W.restrict_to_line(p, ["t", "u"], (1, 2), (3, 4), name="x")        # the name clashes with a variable


def test_restriction_refuses_non_generic_lines():
    guard = parsed_of("x,zg,t,u\n65521\nx^2-t,\nzg*t*u-1\n")
    with pytest.raises(ValueError, match="non-zero constants"):
        W.restrict_to_line(guard, ["t", "u"], (0, 3), (0, 5))               # t = 0: the guard locus
    vanish = parsed_of("x,t,u\n65521\nx^2-t,\nt-u\n")
    with pytest.raises(ValueError, match="vanish"):
        W.restrict_to_line(vanish, ["t", "u"], (2, 2), (3, 3))               # the line lies in t = u
    with pytest.raises(ValueError, match="a point"):
        W.restrict_to_line(vanish, ["t", "u"], (2, 2), (0, P))               # no direction mod p
    with pytest.raises(ValueError):
        W.restrict_to_line(vanish, ["t", "u"], (2,), (3,))                   # one coefficient per parameter
    ok = W.restrict_to_line(vanish, ["t", "u"], (2, 5), (3, 0))              # b_2 = 0 is a line in u = 5
    assert ok.polys[1] == {(0, 1): 3, (0, 0): P - 3}


# ---------------------------------------------------------------------------------------------------------------------
# the F4 profile of -v 2 logs (both forms of the checkpointing driver's segment marker)
# ---------------------------------------------------------------------------------------------------------------------

HEAD = ("Legend for f4 information\n\ndeg     sel   pairs        mat          density            new data         "
        "time(rd) in sec (real|cpu)\n" + "-" * 102 + "\n")


def f4rows(n, seed, big=None):
    rng = random.Random(seed)
    rows, tot = [], dict(rounds=0, sel=0, new=0, zero=0, real=0.0, cpu=0.0, deg=0, big=(0, 0, 0))
    for i in range(n):
        d, sel, pairs = rng.randrange(10, 30), rng.randrange(1, 90), rng.randrange(1, 300)
        r, c = (big if big and i == n // 2 else (rng.randrange(2, 9000), rng.randrange(100, 9000)))
        new, zero, tr, tc = rng.randrange(0, 30), rng.randrange(0, 60), rng.randrange(0, 300) / 100, rng.randrange(
            0, 900) / 100
        rows.append("%3d %7d %7d %8d x %-8d %8.2f%% %8d new %7d zero %12.2f | %.2f         " % (
            d, sel, pairs, r, c, 3.5, new, zero, tr, tc))
        tot["rounds"] += 1
        tot["sel"] += sel
        tot["new"] += new
        tot["zero"] += zero
        tot["real"] += tr
        tot["cpu"] += tc
        tot["deg"] = max(tot["deg"], d)
        if r * c > tot["big"][0] * tot["big"][1]:
            tot["big"] = (r, c, d)
    return rows, tot


END = ("-" * 102 + "\nreduce final basis     3251 x 5097        7.61%      278 new       0 zero         0.02 | 0.05\n"
       "\n---------------- TIMINGS ----------------\noverall(elapsed)       19.12 sec\noverall(cpu)           62.53 sec\n"
       "-----------------------------------------\n\nmsolve overall time          19.23 sec (elapsed) / 62.64 sec (cpu)\n")


def check_totals(t, tot):
    assert (t.rounds, t.pairs_selected, t.new, t.zero, t.max_degree) == (tot["rounds"], tot["sel"], tot["new"],
                                                                        tot["zero"], tot["deg"])
    assert abs(t.f4_real - tot["real"]) < 1e-6 and abs(t.f4_cpu - tot["cpu"]) < 1e-6
    assert t.largest[:3] == tot["big"]


def test_f4_profile_single_log(tmp_path):
    rows, tot = f4rows(40, 1, big=(90000, 95000))
    path = tmp_path / "a.log"
    path.write_text("Initial seed 1\n" + HEAD + "\n".join(rows) + "\n" + END)
    prof = M.f4_profile(path)
    assert len(prof.segments) == 1 and prof.segments[0].marker == "" and prof.finished
    t = prof.totals()
    check_totals(t, tot)
    assert (t.elapsed, t.cpu) == (19.23, 62.64)
    assert M.f4_profile(open(path).read().split("\n")).totals() == t               # lines instead of a path
    txt = prof.text()
    assert ("totals: %d rounds, %d pairs selected" % (tot["rounds"], tot["sel"])) in txt
    assert "largest matrix: 90000 x 95000 at degree %d" % tot["big"][2] in txt and "reduce final basis" in txt
    m = re.search(r"totals: (\d+) rounds, (\d+) pairs selected, (\d+) new, (\d+) zero reductions, F4 real (\S+) s, "
                  r"cpu (\S+) s, max degree (\d+)", txt)                         # cal104's reader still reads it
    assert m and int(m.group(1)) == tot["rounds"] and float(m.group(6)) == pytest.approx(tot["cpu"], abs=0.06)
    unfinished = tmp_path / "u.log"
    unfinished.write_text(HEAD + "\n".join(rows[:10]) + "\n")
    assert not M.f4_profile(unfinished).finished and M.f4_profile(unfinished).totals().rounds == 10


@pytest.mark.parametrize("form", ["old", "new"])
def test_f4_profile_fresh_start_after_a_kill_in_both_driver_forms(tmp_path, form):
    """Segment 0 killed inside a line (msolve's log is block-buffered), then segment 1 from scratch: the old driver
    appended its marker to the cut line, the new one (26 Nov) writes a newline first.  The current computation is
    segment 1 alone; segment 0 keeps its own totals."""
    r0, t0 = f4rows(30, 2)
    r1, t1 = f4rows(50, 3, big=(70000, 80000))
    cut = r0[-1][:40]                                      # the killed segment's last line, cut inside a number
    glue = "" if form == "old" else "\n"
    text = ("== segment 0: launch on nodeA 2026-11-26T00:00:00\n" + HEAD + "\n".join(r0[:-1]) + "\n" + cut + glue
            + "== segment 1: launch on nodeB 2026-11-26T01:00:00\n" + HEAD + "\n".join(r1) + "\n" + END)
    prof = M.f4_profile(text.split("\n"))
    s0, s1 = prof.segments
    assert (s0.index, s0.kind, s1.index, s1.kind) == (0, "launch", 1, "launch")
    assert s1.glued is (form == "old") and not s0.finished and s1.finished
    assert s0.rounds == 29 + (form == "new" and M._F4ROW.match(cut) is not None)
    assert prof.current == [s1]
    check_totals(prof.totals(), t1)
    txt = prof.text()
    assert "# == segment 1: launch on nodeB" in txt and "totals: %d rounds" % t1["rounds"] in txt
    assert ("segment 1 (launch%s)" % (", after a cut line" if form == "old" else "")) in txt


def test_f4_profile_complete_row_before_a_glued_marker_and_restores(tmp_path):
    r0, t0 = f4rows(20, 4)
    r1, t1 = f4rows(25, 5)
    r2, t2 = f4rows(15, 6)
    # a restore continues the computation: its rows add to the launch's (upper bounds: repeated rounds)
    text = ("== segment 0: launch on a 1\n" + "\n".join(r0) + "== segment 1: restore on b 2\n" + "\n".join(r1) + "\n"
            + END)
    prof = M.f4_profile(text.split("\n"))
    assert [s.rounds for s in prof.segments] == [20, 25]           # the complete row before the glued marker counts
    assert prof.segments[1].glued and len(prof.current) == 2
    t = prof.totals()
    assert t.rounds == 45 and t.zero == t0["zero"] + t1["zero"] and t.max_degree == max(t0["deg"], t1["deg"])
    assert abs(t.f4_cpu - t0["cpu"] - t1["cpu"]) < 1e-6 and t.finished
    # launch, restore, then a fresh launch: only the last launch counts
    text2 = text.replace(END, "") + "== segment 2: launch on c 3\n" + "\n".join(r2) + "\n" + END
    prof2 = M.f4_profile(text2.split("\n"))
    assert [s.index for s in prof2.current] == [2]
    check_totals(prof2.totals(), t2)


def test_f4_profile_on_a_real_log_if_present():
    log = os.path.join(ROOT, "swarm", "M105", "scratch", "cal", "Bs", "Bs_L0_k1_g4.log")
    if not os.path.isfile(log):
        pytest.skip("no local msolve log of M105's check (regenerable scratch)")
    t = M.f4_profile(log).totals()
    assert (t.rounds, t.zero, t.max_degree, t.largest[:2]) == (282, 18112, 24, (78372, 81156))


# ---------------------------------------------------------------------------------------------------------------------
# command lines
# ---------------------------------------------------------------------------------------------------------------------

def test_cli_weights_reweight_profile(tmp_path, capsys):
    src = tmp_path / "in.ms"
    src.write_text(SHAPES["x43"][0])
    assert M._main(["weights", str(src), "--par", "h0,g0"]) == 0
    out = capsys.readouterr().out
    assert "guard detected: zg, row 2 (0-based), weight 1" in out and "unknowns: a2:1 a3:1 n:1" in out
    assert "lambda* =" in out
    assert M._main(["reweight", str(src), str(tmp_path / "o.ms"), "--guards", "4", "--w", "a2=2"]) == 0
    out = capsys.readouterr().out
    import hashlib
    assert "sha256 %s" % hashlib.sha256(src.read_bytes()).hexdigest() in out
    assert "sha256 %s" % hashlib.sha256((tmp_path / "o.ms").read_bytes()).hexdigest() in out
    assert "zg^1 -> zg^4 (guard, row 2)" in out and "a2 -> a2^2" in out and "lint OK" in out
    assert M._main(["reweight", str(src), str(tmp_path / "o2.ms")]) == 3                    # nothing to do
    assert M._main(["reweight", str(src), str(tmp_path / "o2.ms"), "--w", "a2=x"]) == 3
    assert M._main(["weights", str(src), "--par", "h0,nope"]) == 3
    rows, tot = f4rows(12, 8)
    (tmp_path / "x.log").write_text(HEAD + "\n".join(rows) + "\n" + END)
    assert M._main(["profile", str(tmp_path / "x.log"), "--bin", "60"]) == 0
    assert "totals: %d rounds" % tot["rounds"] in capsys.readouterr().out
