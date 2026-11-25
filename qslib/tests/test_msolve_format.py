"""Tests of qslib.msolve that need no msolve binary: strict parser, linter, writer, answer parser, vdim, CLI.
The behaviour of msolve itself on these inputs is pinned in test_msolve_live.py."""
import random
import re
from fractions import Fraction

import pytest

from qslib import msolve as M
from msolve_cases import ERRORS, TOLERATED

P = 65521

# ---------------------------------------------------------------------------------------------------------------------
# parser / linter
# ---------------------------------------------------------------------------------------------------------------------


def test_parse_canonical_input():
    r = M.parse_input("x,y,z\n65521\n3*x^2*y+65520*z+1,\n1*x*z^3+2\n")
    assert r.report.ok and not r.report.counts
    assert r.variables == ("x", "y", "z") and r.char == P
    assert r.polys == [{(2, 1, 0): 3, (0, 0, 1): 65520, (0, 0, 0): 1}, {(1, 0, 3): 1, (0, 0, 0): 2}]
    assert r.report.n_polys == 2 and r.report.summary() == "OK"


def test_parse_char0_signs_and_rationals():
    r = M.parse_input("x,y\n0\n-3*x^2+2/3*x*y-y+18446744073709551625,\nx-1/2\n")
    assert r.report.ok and not r.report.counts
    assert r.polys[0] == {(2, 0): -3, (1, 1): Fraction(2, 3), (0, 1): -1, (0, 0): 2**64 + 9}
    assert r.polys[1] == {(1, 0): 1, (0, 0): Fraction(-1, 2)}


@pytest.mark.parametrize("name,text,code", ERRORS, ids=[e[0] for e in ERRORS])
def test_linter_flags(name, text, code):
    rep = M.lint_text(text)
    assert not rep.ok
    assert code in rep.errors, rep.summary()
    assert rep.summary().startswith("ERROR")
    assert all(i.code in M.CODES for i in rep.issues)


@pytest.mark.parametrize("name,text,warn", TOLERATED, ids=[e[0] for e in TOLERATED])
def test_linter_tolerates(name, text, warn):
    rep = M.lint_text(text)
    assert rep.ok, rep.summary()
    assert set(rep.warnings) == warn
    assert rep.summary().startswith("WARN" if warn else "OK")


def test_lint_counts_and_keeps_few_examples():
    text = "x,y\n65521\n" + ",\n".join("%d*x+y" % (P + 1 + i) for i in range(50)) + "\n"
    rep = M.lint_text(text)
    assert rep.ok and rep.counts == {"unreduced-coefficient": 50}
    assert len(rep.issues) == M.LintReport.KEEP and rep.issues[0].poly == 1 and rep.issues[0].level == "warning"


def test_lint_file_missing(tmp_path):
    rep = M.lint_file(tmp_path / "nope.ms")
    assert not rep.ok and "header" in rep.errors


def test_parse_polynomial():
    assert M.parse_polynomial("1*y^2+65519*z^1+65520", ["x", "y", "z"]) == {(0, 2, 0): 1, (0, 0, 1): 65519, (0, 0, 0): 65520}
    assert M.parse_polynomial("y^2+y*z-y+z", ["y", "z"]) == {(2, 0): 1, (1, 1): 1, (1, 0): -1, (0, 1): 1}
    for bad in ("x-1,y", "", "(x-1)", "x*w", "x+x"):
        with pytest.raises(ValueError):
            M.parse_polynomial(bad, ["x", "y"])


# ---------------------------------------------------------------------------------------------------------------------
# writer
# ---------------------------------------------------------------------------------------------------------------------

STRICT_TERM_P = re.compile(r"[1-9][0-9]*(\*[A-Za-z_][A-Za-z_0-9]*(\^[1-9][0-9]*)?)*\Z")


def assert_canonical(text, char):
    """Every term starts with its coefficient, no parentheses, no spaces, no rationals; in char p no signs at all."""
    lines = text.split("\n")
    assert text.endswith("\n") and lines[-1] == ""
    body = "\n".join(lines[2:-1])
    for k, poly in enumerate(body.split(",\n")):
        assert poly and not re.search(r"[() /]|\*\*", poly)
        terms = re.findall(r"[+-]?[^+-]+", poly)
        for t in terms:
            core = t.lstrip("+-")
            assert STRICT_TERM_P.match(core), t
            if char:
                assert not t.startswith("-") and 0 < int(core.split("*")[0]) < char


def test_writer_flint_rationals_char_p_and_0(tmp_path):
    import flint
    ctx = flint.fmpq_mpoly_ctx.get(["x", "y", "z"], flint.Ordering.degrevlex)
    x, y, z = ctx.gens()
    polys = [flint.fmpq(2, 3) * x**2 * y - z + 5, x * z - flint.fmpq(1, 2), (2**64 + 9) * y - 2**31 * x]
    info = M.write_input(tmp_path / "a.ms", polys, P)
    text = (tmp_path / "a.ms").read_text()
    assert_canonical(text, P)
    assert info.variables == ("x", "y", "z") and info.char == P and info.n_polys == 3 and info.path.endswith("a.ms")
    back = M.parse_input(text)
    assert not back.report.counts
    inv3, inv2 = pow(3, -1, P), pow(2, -1, P)
    assert back.polys == [{(2, 1, 0): 2 * inv3 % P, (0, 0, 1): P - 1, (0, 0, 0): 5},
                          {(1, 0, 1): 1, (0, 0, 0): P - inv2},
                          {(0, 1, 0): (2**64 + 9) % P, (1, 0, 0): (-2**31) % P}]
    info0 = M.write_input(tmp_path / "b.ms", polys, 0)
    text0 = (tmp_path / "b.ms").read_text()
    assert_canonical(text0, 0)
    assert M.parse_input(text0).polys == [{(2, 1, 0): 2, (0, 0, 1): -3, (0, 0, 0): 15},     # cleared: times 3
                                          {(1, 0, 1): 2, (0, 0, 0): -1},
                                          {(0, 1, 0): 2**64 + 9, (1, 0, 0): -2**31}]
    assert info0.sha256 != info.sha256 and info.nbytes == len(text)


def test_writer_sympy_expands_products_and_orders_variables():
    import sympy
    x, w, sat = sympy.symbols("x w sat")
    text, info = M.format_input([sat * x * w * (w - 1) - 1, (x - 1) * (w - 2)], 32003, ["sat", "x", "w"])
    assert_canonical(text, 32003)
    assert info.variables == ("sat", "x", "w")
    assert M.parse_input(text).polys == [{(1, 1, 2): 1, (1, 1, 1): 32002, (0, 0, 0): 32002},
                                         {(0, 1, 1): 1, (0, 1, 0): 32001, (0, 0, 1): 32002, (0, 0, 0): 2}]
    # another variable order: same polynomials, exponents permuted
    text2, _ = M.format_input([sat * x * w * (w - 1) - 1], 32003, ["w", "x", "sat"])
    assert M.parse_input(text2).polys == [{(2, 1, 1): 1, (1, 1, 1): 32002, (0, 0, 0): 32002}]


def test_writer_guards_and_target():
    import sympy
    h, g, s = sympy.symbols("h g s")
    gens = [h * s - g, s**2 - 2]
    text, info = M.format_input(gens, P, ["h", "g", "s"], guards=[16 * h + g, -12 * g], target=s - h)
    assert info.variables == ("zg0", "zg1", "zt", "h", "g", "s")
    assert info.guard_variables == ("zg0", "zg1") and info.target_variable == "zt" and info.n_polys == 5
    assert_canonical(text, P)
    polys = M.parse_input(text).polys
    one = (0,) * 6
    assert polys[2] == {(1, 0, 0, 1, 0, 0): 16, (1, 0, 0, 0, 1, 0): 1, one: P - 1}          # (16h+g)*zg0 - 1
    assert polys[3] == {(0, 1, 0, 0, 1, 0): P - 12, one: P - 1}                              # -12g*zg1 - 1
    assert polys[4] == {(0, 0, 1, 0, 0, 1): 1, (0, 0, 1, 1, 0, 0): P - 1, one: P - 1}        # (s-h)*zt - 1
    text2, info2 = M.format_input(gens, P, ["h", "g", "s"], guards=[g], target=s, aux_last=True,
                                  guard_prefix="inv", target_name="tau")
    assert info2.variables == ("h", "g", "s", "inv0", "tau")
    text0, _ = M.format_input(gens, 0, ["h", "g", "s"], guards=[sympy.Rational(1, 2) * g])
    assert M.parse_input(text0).polys[-1] == {(1, 0, 1, 0): 1, (0, 0, 0, 0): -1}             # primitive part of g/2


def test_writer_unused_variables_and_zero_generators():
    import flint
    ctx = flint.fmpq_mpoly_ctx.get(["a", "b", "c", "d"], flint.Ordering.degrevlex)
    a, b, c, d = ctx.gens()
    text, info = M.format_input([a * c - 1, P * b + P * d, c - 2], P)
    assert info.variables == ("a", "c") and info.dropped_variables == ("b", "d") and info.dropped_zero == 1
    assert info.n_polys == 2
    text, info = M.format_input([a * c - 1], P, keep_unused=True)
    assert info.variables == ("a", "b", "c", "d") and info.dropped_variables == ()
    assert M.lint_text(text).warnings == {"unused-variable": 2}
    with pytest.raises(ValueError, match="vanishes"):
        M.format_input([P * a], P)
    with pytest.raises(ValueError, match="no generators"):
        M.format_input([], P, ["a"])
    with pytest.raises(ValueError, match="guard or target vanishes"):
        M.format_input([a - 1], P, guards=[P * b])
    with pytest.raises(ZeroDivisionError):
        M.format_input([a / P - 1], P)


def test_writer_refuses_bad_requests():
    import flint
    import sympy
    x, y = sympy.symbols("x y")
    with pytest.raises(ValueError, match="prime"):
        M.format_input([x - 1], 65520, ["x"])
    with pytest.raises(ValueError, match="prime"):
        M.format_input([x - 1], 2**31 + 11, ["x"])
    with pytest.raises(ValueError):
        M.format_input([x - 1], -7, ["x"])
    with pytest.raises(ValueError, match="not among the"):
        M.format_input([x * y - 1], P, ["x"])
    with pytest.raises(ValueError, match="clash"):
        M.format_input([x - 1], P, ["x", "zt"], target=x)
    with pytest.raises(ValueError, match="identifiers"):
        M.format_input([x - 1], P, ["x", "x"])
    with pytest.raises(ValueError, match="needs"):
        M.format_input([{(1,): 1}], P)
    cn = flint.nmod_mpoly_ctx.get(["x"], 32003, flint.Ordering.degrevlex)
    with pytest.raises(ValueError, match="Z/32003"):
        M.format_input([cn.gens()[0] - 1], P)
    assert M.format_input([cn.gens()[0] - 1], 32003)[0] == "x\n32003\n1*x+32002\n"


def test_writer_accepts_dicts_and_strict_strings():
    text, info = M.format_input([{(1, 1): Fraction(1, 2), (0, 0): -1}, "3*x^2-y", "2/3*x-1"], 0, ["x", "y"])
    assert text == "x,y\n0\n1*x*y-2,\n3*x^2-1*y,\n2*x-3\n"
    with pytest.raises(ValueError, match="strict"):
        M.format_input(["y*3*x-1"], 0, ["x", "y"])          # a string outside the grammar is refused, not guessed
    with pytest.raises(ValueError, match="strict"):
        M.format_input(["(x-1)*(y-2)"], 0, ["x", "y"])


def test_writer_random_round_trip():
    rng = random.Random(7)
    names = ["k3v0", "k3v1", "k3v10", "s", "sat", "x"]
    for trial in range(60):
        char = rng.choice([0, 32003, P, 2147483629])
        polys = []
        for _ in range(rng.randint(1, 5)):
            f = {}
            for _ in range(rng.randint(1, 12)):
                mon = tuple(rng.choice([0, 0, 0, 1, 2, 5]) for _ in names)
                f[mon] = Fraction(rng.randint(-2**70, 2**70), rng.randint(1, 30))
            polys.append(f)
        try:
            text, info = M.format_input(polys, char, names, keep_unused=True)
        except (ZeroDivisionError, ValueError):
            continue
        assert_canonical(text, char)
        back = M.parse_input(text)
        assert back.report.ok and len(back.polys) == info.n_polys
        want = [M._reduce({m: c for m, c in f.items() if c}, char) for f in polys]
        assert back.polys == [w for w in want if w]


def test_writer_self_check_catches_a_broken_formatter(monkeypatch):
    """Fault injection: if the formatter wrote something else than what was meant, format_input must refuse."""
    good = M._format_poly
    monkeypatch.setattr(M, "_format_poly", lambda terms, names, char: good(terms, names, char).replace("3*", "x*3*", 1))
    with pytest.raises(RuntimeError, match="self-check"):
        M.format_input(["3*x*y-1"], P, ["x", "y"])
    monkeypatch.setattr(M, "_format_poly", lambda terms, names, char: good(terms, names, char).replace("3*", "4*", 1))
    with pytest.raises(RuntimeError, match="self-check"):
        M.format_input(["3*x*y-1"], P, ["x", "y"])


def test_extend_input(tmp_path):
    src, dst = tmp_path / "base.ms", tmp_path / "next.ms"
    M.write_input(src, ["nr2*a-ni2", "a^2-2"], P, ["a", "nr2", "ni2"])
    info = M.extend_input(src, dst, equations=["nr2"], target="ni2")
    assert info.variables == ("zt", "a", "nr2", "ni2") and info.n_polys == 4
    assert dst.read_text() == "zt,a,nr2,ni2\n65521\n1*a*nr2+65520*ni2,\n1*a^2+65519,\n1*nr2,\n1*zt*ni2+65520\n"
    assert src.read_text() == "a,nr2,ni2\n65521\n1*a*nr2+65520*ni2,\n1*a^2+65519\n"       # the source is untouched
    bad = tmp_path / "bad.ms"
    bad.write_text("a,nr2\n65521\nnr2*2*a-1\n")
    with pytest.raises(ValueError, match="not a strict msolve input"):
        M.extend_input(bad, dst, equations=["nr2"])
    with pytest.raises(ValueError):
        M.extend_input(src, dst, equations=["unknown-1"])


# ---------------------------------------------------------------------------------------------------------------------
# answers (texts are outputs of msolve 0.11.0, recorded 2026-11-18)
# ---------------------------------------------------------------------------------------------------------------------

G2 = """#Reduced Groebner basis data
#---
#field characteristic: 65521
#variable order:       x, y, z
#monomial order:       graded reverse lexicographical
#length of basis:      3 elements sorted by increasing leading monomials
#---
[1*x^1+1*y^1+1*z^1+65520,
1*z^2+65519*z^1+65520,
1*y^2+1*y^1*z^1+65520*y^1+1*z^1]:

"""
G1 = """#Leading ideal data
#---
#field characteristic: 65521
#variable order:       x, y, z
#monomial order:       graded reverse lexicographical
#length of basis:      3 elements sorted by increasing leading monomials
#---
[x^1,
z^2,
y^2]:

"""
UNIT_G2 = G2.split("#length")[0] + "#length of basis:      1 element\n#---\n[1]:\n\n"
UNIT_G1 = G1.split("#length")[0] + "#length of basis:      1 element\n#---\n[1]:\n\n"
ELIM = """#Reduced Groebner basis data
#---
#field characteristic: 65521
#variable order:       x, y, z
#monomial order:       eliminating first 2 variables, blocks: graded reverse lexicographical
#length of basis:      3 elements sorted by increasing leading monomials
#---
[1*z^2+65519*z^1+65520,
1*x^1+1*y^1+1*z^1+65520,
1*y^2+1*y^1*z^1+65520*y^1+1*z^1]:
"""
CHAR0_G2 = """#Reduced Groebner basis data
#---
#field characteristic: 0
#variable order:       x, y, z
#monomial order:       graded reverse lexicographical
#length of basis:      3 elements sorted by increasing leading monomials
#---
[x+y+z-1,
z^2-2*z-1,
y^2+y*z-y+z]:
"""
SOLVE_P = """[0, [65521,
3,
4,
['z', 'y', 'x'],
[0, 0, 1],
[1,
[[4,
[65520, 65517, 0, 0, 1]],
[0,
[1]],
[
[[3,
[32761, 32761, 32761, 32760]]],
[[3,
[32759, 32761, 32760, 32761]]]
]]]]]:
"""
SOLVE_0_REAL = """[0, [1,
[[[-84743368174986395775499260322741176759 / 2^128, -42371684087493197887749630161370588379 / 2^127], [141493826627748854716391701319497822653 / 2^126, 282987653255497709432783402638995645307 / 2^127]]]
]]:
"""
SOLVE_0_PARAM = """[0, [0,
3,
4,
['z', 'y', 'x'],
[0, 0, 1],
[1,
[[4, [-1, -4, 0, 0, 1]],
[3, [-4, 0, 0, 4]],
[
[[3, [0, 8, 4, -4]],
1],
[[3, [8, 4, -4, 0]],
1]
]]]]]:
"""


def test_parse_answer_groebner_modes():
    a = M.parse_answer(G2)
    assert a.status == M.BASIS and a.ok and a.is_unit is False and a.mode == "g2" and a.char == P
    assert a.variables == ("x", "y", "z") and len(a.basis) == 3 and a.eliminated == 0
    assert a.basis[1] == "1*z^2+65519*z^1+65520"
    assert a.leading_monomials() == ("x^1", "z^2", "y^2") and a.vdim() == 4
    b = M.parse_answer(G1, mode="g1")
    assert b.status == M.BASIS and b.mode == "g1" and b.leading_monomials() == ("x^1", "z^2", "y^2") and b.vdim() == 4
    for text, mode in ((UNIT_G2, "g2"), (UNIT_G1, "g1")):
        u = M.parse_answer(text, mode)
        assert u.status == M.UNIT and u.is_unit is True and u.vdim() == 0 and u.leading_monomials() == ("1",)
    c = M.parse_answer(CHAR0_G2)
    assert c.status == M.BASIS and c.char == 0 and c.basis == ("x+y+z-1", "z^2-2*z-1", "y^2+y*z-y+z")
    assert c.leading_monomials() == ("x", "z^2", "y^2") and c.vdim() == 4


def test_parse_answer_elimination():
    e = M.parse_answer(ELIM, "g2")
    assert e.status == M.BASIS and e.eliminated == 2
    assert e.elimination_ideal() == ("1*z^2+65519*z^1+65520",)
    one = M.parse_answer(ELIM.replace("first 2 variables", "first variable"))
    assert one.eliminated == 1 and len(one.elimination_ideal()) == 2


def test_parse_answer_solve_mode():
    assert M.parse_answer("[-1]:\n").status == M.UNIT and M.parse_answer("[-1]:\n", "solve").dimension == -1
    pos = M.parse_answer("[1, 2, -1, []]:\n")
    assert pos.status == M.SOLUTIONS and pos.dimension == 1 and pos.is_unit is False
    s = M.parse_answer(SOLVE_P, "solve")
    assert s.status == M.SOLUTIONS and s.dimension == 0 and s.degree == 4 and s.char == P
    assert s.variables == ("z", "y", "x")
    assert M.parse_answer(SOLVE_0_PARAM).degree == 4 and M.parse_answer(SOLVE_0_PARAM).char == 0
    r = M.parse_answer(SOLVE_0_REAL)
    assert r.status == M.SOLUTIONS and r.dimension == 0 and r.degree is None
    with pytest.raises(ValueError):
        s.leading_monomials()


NOT_ANSWERS = [
    ("empty", "", None),
    ("blank", "\n\n", None),
    ("truncated-basis", G2[:G2.index("1*y^2")], None),
    ("no-closing", G2.replace("]:", ""), None),
    ("header-only", G2[:G2.index("[")], None),
    ("fewer-elements", G2.replace("1*z^2+65519*z^1+65520,\n", ""), None),
    ("header-cut", G2.replace("#length of basis:      3 elements sorted by increasing leading monomials\n", ""), None),
    ("garbage", "Segmentation fault\n", None),
    ("mode-mismatch-g1", G2, "g1"),
    ("mode-mismatch-g2", G1, "g2"),
    ("mode-mismatch-solve", G2, "solve"),
    ("solve-as-g2", "[-1]:\n", "g2"),
    ("solve-truncated", SOLVE_P[:120], "solve"),
    ("solve-truncated-closed", SOLVE_P[:60] + "]:", "solve"),
    ("solve-unbalanced", SOLVE_P.replace("]]]]]:", "]]]]:"), "solve"),
    ("unit-among-others", UNIT_G2.replace("1 element", "2 elements").replace("[1]:", "[1,\n1*x^1]:"), None),
    ("stray-text", G2.replace("[1*x^1+", "[1*x^1 error: +"), None),
]


@pytest.mark.parametrize("name,text,mode", NOT_ANSWERS, ids=[e[0] for e in NOT_ANSWERS])
def test_no_answer_never_looks_like_an_answer(name, text, mode):
    a = M.parse_answer(text, mode)
    assert a.status == M.NO_ANSWER and not a.ok and a.reason
    with pytest.raises(M.NoAnswerError):
        a.is_unit
    with pytest.raises(M.NoAnswerError):
        a.leading_monomials()
    with pytest.raises(M.NoAnswerError):
        a.elimination_ideal()
    with pytest.raises(TypeError):
        bool(a)


def test_read_answer_missing_file(tmp_path):
    a = M.read_answer(tmp_path / "none.out", "g2")
    assert a.status == M.NO_ANSWER and "no output file" in a.reason
    with pytest.raises(ValueError):
        M.parse_answer(G2, mode="g3")


def test_vdim():
    assert M.vdim(["x^2", "y^3"], ["x", "y"]) == 6
    assert M.vdim(["x^1", "z^2", "y^2"], ["x", "y", "z"]) == 4
    assert M.vdim(["x^2", "x*y", "y^3"], ["x", "y"]) == 4            # 1, x, y, y^2
    assert M.vdim(["x", "y", "z"], ["x", "y", "z"]) == 1
    assert M.vdim(["1"], ["x", "y"]) == 0
    assert M.vdim(["x^2", "x*y"], ["x", "y"]) is None                # y has no pure power: infinitely many
    assert M.vdim(["x^2"], ["x", "y"]) is None
    assert M.vdim(["x^3*y^2", "x^5", "y^4", "x^4*y"], ["x", "y"]) == 4 + 4 + 4 + 2 + 1     # columns x^0..x^4
    with pytest.raises(ValueError):
        M.vdim(["x*w"], ["x", "y"])
    # against a brute-force count on random zero-dimensional monomial ideals in three variables
    rng = random.Random(3)
    for _ in range(25):
        gens = [(rng.randint(1, 4), 0, 0), (0, rng.randint(1, 4), 0), (0, 0, rng.randint(1, 4))]
        gens += [tuple(rng.randint(0, 3) for _ in range(3)) for _ in range(rng.randint(0, 4))]
        gens = [g for g in gens if any(g)]
        brute = sum(1 for a in range(5) for b in range(5) for c in range(5)
                    if not any(g[0] <= a and g[1] <= b and g[2] <= c for g in gens))
        text = ["*".join("%s^%d" % (v, e) for v, e in zip("xyz", g) if e) for g in gens]
        assert M.vdim(text, ["x", "y", "z"]) == brute


# ---------------------------------------------------------------------------------------------------------------------
# command line
# ---------------------------------------------------------------------------------------------------------------------

def test_cli_lint_and_answer(tmp_path, capsys):
    good, bad, warn = tmp_path / "good.ms", tmp_path / "bad.ms", tmp_path / "warn.ms"
    good.write_text("x,y\n65521\n1*x+65520,\n1*y+65519\n")
    bad.write_text("x,z\n65521\nz*16*x-1,\nx-3\n")
    warn.write_text("x,y,w\n65521\nx-1,\ny-2\n")
    assert M._main(["lint", str(good), str(warn)]) == 0
    out = capsys.readouterr().out
    assert "2 files: 0 with errors, 1 with warnings only, 1 clean" in out and "unused-variable" in out
    assert M._main(["lint", "-q", str(good), str(bad), str(warn)]) == 1
    out = capsys.readouterr().out
    assert "bad.ms: ERROR: coefficient-not-first x1" in out and "warn.ms" not in out.split("3 files")[0]
    assert "3 files: 1 with errors, 1 with warnings only, 1 clean" in out
    ans = tmp_path / "a.out"
    ans.write_text(UNIT_G2)
    assert M._main(["answer", str(ans)]) == 0 and "UNIT" in capsys.readouterr().out
    ans.write_text(G1)
    assert M._main(["answer", str(ans), "--mode", "g1"]) == 0 and "BASIS (3 elements" in capsys.readouterr().out
    assert M._main(["answer", str(ans), "--mode", "g2"]) == 3 and "NO ANSWER" in capsys.readouterr().out
    ans.write_text("")
    assert M._main(["answer", str(ans)]) == 3
    assert M._main(["answer", str(tmp_path / "missing.out")]) == 3


def test_characteristic_line_ascii_digits_only():
    # str.isdigit accepts full-width digits and superscripts; msolve would read them differently (review of M39)
    for cs in ("６５５２１", "65521²"):
        rep = M.lint_text("x,y\n%s\n1*x+1*y\n" % cs)
        assert not rep.ok and "header" in rep.errors


# ---------------------------------------------------------------------------------------------------------------------
# parametrisations (msolve -P 1): outputs of msolve 0.11.0, copied
# ---------------------------------------------------------------------------------------------------------------------

# x^2 + y - 3, y^2 - 2x - 1 mod 65521: x = (y^2 - 1)/2, printed as the numerator 1/2 - y^2/2 (the minus sign)
PAR_P = ("[0, [65521, \n2, \n4, \n['x', 'y'],\n[0, 1],\n[1,\n[[4,\n[65510, 4, 65519, 0, 1]],\n[0,\n[1]],\n[\n"
         "[[2,\n[32761, 0, 32760]]]\n]]]]]:\n")
# the same over Q (with real root boxes)
PAR_0 = ("[0, [0, 2, 4, ['x', 'y'],[0, 1],[1,[[4, [-11, 4, -2, 0, 1]],[3, [4, -4, 0, 4]],[[[3, [2, -24, 6, 0]],1]]]]],"
         "[1,[[[788847355573742808474626804867995229695 / 2^128, 1540717491354966422802005478257803183 / 2^119], "
         "[-3231479611138473933623200084447926746567 / 2^130, -51703673778215582937971201351166827945071 / 2^134]]]]]:")
# x^2 - 2, y^2 - 3 mod 65521: y does not separate, msolve adds A; and with an input variable named A
PAR_A = ("[0, [65521, 3, 4, ['x', 'y', 'A'],[1,1,1],[1,[[4,[1, 0, 65511, 0, 1]],[0,[1]],[[[3,[0, 32756, 0, 32761]]],"
         "[[3,[0, 32766, 0, 32760]]]]]]]]:")
PAR_AA = PAR_A.replace("['x', 'y', 'A']", "['x', 'A', 'A']")
# x, y^2 - 2 mod 65521: a zero numerator is printed [-1, [0]]
PAR_ZERO = "[0, [65521, 2, 2, ['x', 'y'],[0, 1],[1,[[2,[65519, 0, 1]],[0,[1]],[[[-1,[0]]]]]]]]:"


def test_parametrization_from_msolve_output():
    par = M.parse_answer(PAR_P, "solve").parametrization()
    assert (par.char, par.variables, par.linear_form, par.degree, par.n_points) == (65521, ("x", "y"), (0, 1), 4, 4)
    assert par.eliminant == (65510, 4, 65519, 0, 1) and par.denominator == (1,) and par.scales == (1,)
    assert par.numerators == ((32761, 0, 32760),) and not par.added_variable
    assert par.coordinates() == {"x": ([32760, 0, 32761], [1]), "y": ([0, 1], [1])}      # x = (y^2 - 1)/2
    q = M.parse_answer(PAR_0, "solve").parametrization()
    assert q.char == 0 and q.denominator == (4, -4, 0, 4) and q.numerators == ((2, -24, 6, 0),) and q.scales == (1,)
    assert q.coordinates()["x"] == ([-2, 24, -6], [4, -4, 0, 4])
    a = M.parse_answer(PAR_A, "solve").parametrization()
    assert a.added_variable and a.input_variables == ("x", "y") and set(a.coordinates()) == {"x", "y"}
    aa = M.parse_answer(PAR_AA, "solve").parametrization()
    assert aa.input_variables == ("x", "A") and set(aa.coordinates()) == {"x", "A"}
    z = M.parse_answer(PAR_ZERO, "solve").parametrization()
    assert z.numerators == ((0,),) and z.coordinates()["x"] == ([0], [1])


def test_parametrization_absent_or_malformed():
    assert M.parse_answer("[-1]:", "solve").parametrization() is None                 # no solution
    assert M.parse_answer("[1, 2, -1, []]:", "solve").parametrization() is None       # infinitely many
    assert M.parse_answer("[0, [1,[]]]:", "solve").parametrization() is None          # char 0 without -P
    with pytest.raises(ValueError):
        M.parse_answer("#Leading ideal data\n#---\n#field characteristic: 7\n#variable order:       x\n"
                       "#monomial order:       graded reverse lexicographical\n#length of basis:      1 element\n"
                       "#---\n[x^1]:\n", "g1").parametrization()
    with pytest.raises(M.NoAnswerError):
        M.parse_answer(PAR_P[:-30], "solve").parametrization()                        # truncated: no answer at all
    broken = [PAR_P.replace("[32761, 0, 32760]", "[32761, 0]"),                        # degree 2 with 2 coefficients
              PAR_P.replace("[0, 1],\n[1,", "[0, 1, 1],\n[1,"),                         # linear form too long
              PAR_P.replace("[[2,\n[32761, 0, 32760]]]", "[[2,\n[32761, 0, 32760]]], [[0, [1]]]"),   # one numerator too many
              PAR_P.replace("'x', 'y'", "'x', 7"), PAR_P.replace("[1,\n[[4", "[2,\n[[4"),
              PAR_P.replace("65510, 4", "65510 4"), PAR_P.replace("]]]]]:", "]]]]] x]:")]
    for text in broken:
        a = M.parse_answer(text, "solve")
        if a.ok:
            with pytest.raises(M.NoAnswerError):
                a.parametrization()
