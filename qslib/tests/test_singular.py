"""Tests of qslib.singular: the fail-closed runner (fault injection: errors, fatal texts, early stop, spin, memory
hog, exit status, signal), the converters (round trips through Singular's own printing), check_basis (a basis, a
non-basis, a basis missing a generator, over Q(t)), and agreement with msolve on the systems of test_msolve_live.py."""
import os
import re
import shutil
import subprocess
import sys
from fractions import Fraction

import pytest

from qslib import msolve as M
from qslib import singular as S

pytestmark = pytest.mark.skipif(shutil.which("Singular") is None, reason="Singular is not installed")
needs_msolve = pytest.mark.skipif(shutil.which("msolve") is None, reason="msolve is not installed")

# the log of X41's run generic10Q_dp (swarm/X41/runs/generic10Q_dp.solver.txt): Singular recovered from an allocation
# failure, went on with an empty basis and printed its success markers
X41_LOG = """INPUT_ROWS 27
INTERRED_ROWS 14
FLINT exception (General error):
    Unable to allocate memory (101187584).
Singular : signal 6 (v: 44105):
current line:>>ideal G=std(I);<<
Segment fault/Bus error occurred at 14 because of 246 (r:1795382644)
please inform the authors
trying to restart...
GENERIC_DIM 8 SIZE 0 MULT 1
INPUT_REMAINDER_SIZE 14
COMPLETED_GENERIC_GB"""


def quoted(line):
    return '"%s"' % line.replace("\\", "\\\\").replace('"', '\\"')


# ---------------------------------------------------------------------------------------------------------------------
# the runner
# ---------------------------------------------------------------------------------------------------------------------

def test_a_clean_run_and_its_record(tmp_path):
    script = S.ring(0, ["x", "y"]) + "\nideal I = x^2-1, y-x;\nideal G = std(I);\n" + S.emit("G", "G") + S.emit("n", "size(G)")
    r = S.run(script, log_path=tmp_path / "log.txt", script_path=tmp_path / "s.sing")
    assert r.ok and r.reason == "" and r.values == {"G": "x-y,y^2-1", "n": "2"} and r.value("n") == "2"
    assert r.returncode == 0 and not r.timed_out and r.killed == "" and r.peak_rss_kb > 1000 and r.seconds < 30
    assert r.binary == os.path.realpath(shutil.which("Singular")) and r.version and r.version[0].isdigit()
    import hashlib
    kept = (tmp_path / "s.sing").read_bytes()
    assert r.script_path == str(tmp_path / "s.sing") and r.script_sha256 == hashlib.sha256(kept).hexdigest()
    assert kept.decode().endswith("quit;\n") and "QSLIB_END_" in kept.decode()
    assert "x-y,y^2-1" in (tmp_path / "log.txt").read_text()
    line = r.summary()
    assert line.startswith("OK; script sha256 %s; Singular %s " % (r.script_sha256[:16], r.version))
    with pytest.raises(TypeError):
        bool(r)
    temp = S.run("int a = 1;\n" + S.emit("a", "a"))
    assert temp.ok and temp.script_path is None and temp.values == {"a": "1"}


def test_an_error_in_the_middle_is_not_ok_although_the_end_is_reached():
    script = (S.ring(0, ["x"]) + "\npoly f = x + undefined_thing;\n" + 'print("FORWARD_IDENTITY_OK");\n'
              + S.emit("f", "f"))
    r = S.run(script)
    assert not r.ok and r.returncode == 0 and "error line" in r.reason and r.error_lines
    assert "FORWARD_IDENTITY_OK" in r.output and r.output.rstrip().endswith(r.output.rstrip().split("\n")[-1])
    with pytest.raises(S.SingularError):
        r.values
    assert "f" in r.raw_values                       # kept for diagnosis
    assert not S.run('ERROR("planted");\nprint("CERTIFICATE_COMPLETE");').ok


@pytest.mark.parametrize("text", list(S.FATAL) + [ln for ln in X41_LOG.split("\n") if any(
    f in ln.lower() for f in S.FATAL)])
def test_fatal_texts_make_a_run_fail(text):
    r = S.run("print(%s);\n" % quoted(text.upper() if len(text) % 2 else text) + 'print("COMPLETED_GENERIC_GB");')
    assert not r.ok and r.returncode == 0 and "fatal text" in r.reason and r.fatal_lines


def test_x41s_recovered_run_is_not_ok():
    r = S.run("\n".join("print(%s);" % quoted(ln) for ln in X41_LOG.split("\n")))
    assert not r.ok and len(r.fatal_lines) >= 4
    clean = S.run('print("FORWARD_IDENTITY_OK");\nprint("CERTIFICATE_COMPLETE");')
    assert clean.ok


def test_a_script_that_stops_early_is_not_ok():
    r = S.run(S.emit("a", "1") + "quit;\n" + S.emit("b", "2"))
    assert not r.ok and "end marker" in r.reason and r.returncode == 0


def test_values_printed_twice_or_unclosed_are_not_ok():
    r = S.run("int a = 1;\n" + S.emit("k", "a") + S.emit("k", "a"))
    assert not r.ok and "printed twice" in r.reason
    r = S.run('print("QSLIB_VALUE_BEGIN k");\nprint("1");\n')
    assert not r.ok and "not closed" in r.reason
    with pytest.raises(ValueError):
        S.emit("a key", "1")


def test_a_spin_hits_the_timeout():
    r = S.run("int i = 0;\nwhile (1) { i = i + 1; }\n", timeout=1)
    assert not r.ok and r.timed_out and r.killed == "timeout" and r.returncode == -9 and 0.9 < r.seconds < 10


def test_a_memory_hog_hits_the_watchdog():
    r = S.run('string s = "x";\nwhile (1) { s = s + s; }\n', timeout=60, max_rss_gb=0.2)
    assert not r.ok and r.killed == "rss" and "watchdog" in r.reason and r.seconds < 30
    assert r.peak_rss_kb > 0.2 * 2**20


def test_output_limit():
    r = S.run('int i;\nfor (i = 1; i <= 100000; i++) { print("flood flood flood flood"); }\n', output_limit=10000)
    assert not r.ok and r.killed == "output" and len(r.output) <= 10000


def fake_singular(tmp_path, name, tail):
    """A stand-in for Singular that prints the end marker of the script it is given, then runs `tail`."""
    path = tmp_path / name
    path.write_text('#!/bin/bash\nf="${@: -1}"\ngrep -o "QSLIB_END_[0-9a-f]*" "$f"\n' + tail)
    path.chmod(0o755)
    return str(path)


def test_exit_status_and_signals_are_not_ok(tmp_path):
    r = S.run("int a;", executable=fake_singular(tmp_path, "rc1", "exit 1\n"))
    assert not r.ok and r.returncode == 1 and "exit status 1" in r.reason
    r = S.run("int a;", executable=fake_singular(tmp_path, "segv", "kill -SEGV $$\n"))
    assert not r.ok and r.returncode == -11 and "signal 11" in r.reason
    r = S.run("int a;", executable=fake_singular(tmp_path, "fine", "exit 0\n"))
    assert r.ok and r.version is None                 # the marker alone: ok (the stub has no version)
    r = S.run("int a;", executable=str(tmp_path / "no_such_singular"))
    assert not r.ok and "cannot start" in r.reason and r.returncode is None
    with pytest.raises(ValueError):
        S.run("int a;", timeout=0)


def test_no_address_space_limit_is_set(tmp_path):
    r = S.run('print(system("sh", "ulimit -v > ' + str(tmp_path / "lim.txt") + '"));')
    assert r.ok and (tmp_path / "lim.txt").read_text().strip() == ("unlimited" if r.rlimit_as[0] < 0 else
                                                                   str(r.rlimit_as[0] // 1024))


def test_command_line(tmp_path):
    good = tmp_path / "good.sing"
    good.write_text("int a = 6 * 7;\n" + S.emit("a", "a"))
    bad = tmp_path / "bad.sing"
    bad.write_text("poly f = 1;\n")                   # no ring: an error
    run = lambda f: subprocess.run([sys.executable, "-m", "qslib.singular", "run", str(f), "--timeout", "60"],
                                   capture_output=True, text=True, timeout=120)
    r = run(good)
    assert r.returncode == 0 and "singular: OK; script sha256" in r.stdout and "value a: 42" in r.stdout
    r = run(bad)
    assert r.returncode == 3 and "singular: FAILED (" in r.stdout


# ---------------------------------------------------------------------------------------------------------------------
# converters
# ---------------------------------------------------------------------------------------------------------------------

def read_back(text, variables, char=0):
    """The polynomial `text` as Singular reads it, printed by Singular (short = 0) and parsed by qslib.msolve."""
    r = S.run(S.ring(char, variables) + "\npoly f = %s;\n" % text + S.emit("f", "f"))
    assert r.ok, r.reason
    return {m: Fraction(c) for m, c in M.parse_polynomial(r.value("f"), variables).items()} if r.value("f") != "0" else {}


def test_poly_round_trips_through_singular():
    import flint
    import sympy
    big = 2**64 + 9
    terms = {(2, 1, 0): Fraction(-1, 3), (0, 0, 1): Fraction(big, 7), (1, 0, 0): Fraction(2), (0, 0, 0): Fraction(-5),
             (0, 3, 0): Fraction(-big), (1, 1, 1): Fraction(1), (0, 1, 0): Fraction(-1)}
    names = ["x", "y", "z"]
    text = S.poly(terms, names)
    assert "-(1/3)*x^2*y" in text and "/" not in re.sub(r"\(\d+/\d+\)", "", text)   # rationals in parentheses
    assert read_back(text, names) == terms
    # the same polynomial as sympy, flint and strict msolve text
    x, y, z = sympy.symbols("x y z")
    expr = sum(c * x**m[0] * y**m[1] * z**m[2] for m, c in ((m, sympy.Rational(c.numerator, c.denominator))
                                                             for m, c in terms.items()))
    assert read_back(S.poly(expr, names), names) == terms
    ctx = flint.fmpq_mpoly_ctx.get(names, flint.Ordering.degrevlex)
    fl = ctx.from_dict({m: flint.fmpq(c.numerator, c.denominator) for m, c in terms.items()})
    assert S.poly(fl) == text
    assert read_back(S.poly("3*x^2*y-7*z+1", names), names) == {(2, 1, 0): 3, (0, 0, 1): -7, (0, 0, 0): 1}
    assert S.poly({}, names) == "0" and read_back("0", names) == {}
    # characteristic p: reduced by the writer, and read the same by Singular from the unreduced text
    p = 32003
    red = S.poly(terms, names, char=p)
    want = {m: Fraction(M.exact.mod_p(c, p)) for m, c in terms.items()}
    got = {m: c % p for m, c in read_back(red, names, p).items()}
    assert got == want and {m: c % p for m, c in read_back(text, names, p).items()} == want
    nm = flint.nmod_mpoly_ctx.get(names, p, flint.Ordering.degrevlex).from_dict({m: int(c) for m, c in want.items()})
    assert S.poly(nm, char=p) == red
    with pytest.raises(ValueError):
        S.poly(nm, char=65521)
    with pytest.raises(ZeroDivisionError):
        S.poly({(1, 0, 0): Fraction(1, p)}, names, char=p)


def test_ring_text():
    assert S.ring(0, ["x", "y"], params=["t"]) == "ring r = (0,t), (x,y), dp; short = 0;"
    assert S.ring(32003, ("a", "b"), "(dp(1),dp(1))", name="s") == "ring s = 32003, (a,b), (dp(1),dp(1)); short = 0;"
    for bad in [dict(char=4, variables=["x"]), dict(char=0, variables=["x", "x"]), dict(char=0, variables=["2x"]),
                dict(char=0, variables=["x"], params=["x"]), dict(char=0, variables=["x"], order="dp; quit")]:
        with pytest.raises(ValueError):
            S.ring(**bad)


@needs_msolve
@pytest.mark.parametrize("char", [65521, 0])
def test_from_msolve_input_gives_msolves_basis(tmp_path, char):
    from test_msolve_live import systems, normal
    variables, gens, guards, target = systems()["guards"]
    info = M.write_input(tmp_path / "in.ms", gens, char, variables, guards=guards, target=target)
    ring_text, ideal_text = S.from_msolve_input(info.path)
    assert ring_text.startswith("ring r = %d, (%s), dp;" % (char, ",".join(info.variables)))
    r = S.run(ring_text + "\n" + ideal_text + "\noption(redSB);\nideal G = std(I);\n" + S.emit("G", "G"))
    assert r.ok, r.reason
    sing = frozenset(normal(M.parse_polynomial(v, info.variables), char) for v in r.value("G").split(","))
    ans = M.run_msolve(info.path, timeout=60).answer
    assert frozenset(normal(M.parse_polynomial(g, ans.variables), char) for g in ans.basis) == sing
    bad = tmp_path / "bad.ms"
    bad.write_text("x,z\n65521\nz*16*x-1,\nx-3\n")
    with pytest.raises(ValueError, match="coefficient-not-first"):
        S.from_msolve_input(bad)


# ---------------------------------------------------------------------------------------------------------------------
# check_basis
# ---------------------------------------------------------------------------------------------------------------------

@needs_msolve
@pytest.mark.parametrize("name", ["large", "rational", "guards", "radical"])
@pytest.mark.parametrize("p", [65521, 32003, 0])
def test_check_basis_accepts_msolves_bases(tmp_path, name, p):
    from test_msolve_live import systems
    variables, gens, guards, target = systems()[name]
    info = M.write_input(tmp_path / "in.ms", gens, p, variables, guards=guards, target=target)
    ans = M.run_msolve(info.path, timeout=60).answer
    assert ans.ok
    F = [f for f in M.parse_input(open(info.path).read()).polys]
    chk = S.check_basis(list(ans.basis), F, char=p, variables=info.variables)
    assert chk.ok and chk.is_gb and chk.F_in_G and chk.G_in_F and chk.holds, chk.run.reason


def test_check_basis_refuses_a_non_basis_and_a_missing_generator():
    F = ["x^2+y^2-5", "x*y-2"]                          # 4 points: (1,2), (2,1), (-1,-2), (-2,-1)
    G = ["x^2+y^2-5", "x*y-2", "y^3-5*y+2*x"]           # with the S-polynomial: a Groebner basis for dp
    ok = S.check_basis(G, F, char=0, variables=["x", "y"])
    assert ok.holds and ok.is_gb and ok.F_in_G and ok.G_in_F
    non = S.check_basis(F, F, char=0, variables=["x", "y"])       # F itself is not a Groebner basis
    assert non.ok and non.is_gb is False and non.F_in_G and non.G_in_F and not non.holds
    miss = S.check_basis(G[1:], F, char=0, variables=["x", "y"])  # one element gone: same ideal, not a basis
    assert miss.ok and miss.is_gb is False and miss.F_in_G and not miss.holds
    small = S.check_basis(["x-1"], ["x-1", "y-2"], char=0, variables=["x", "y"])   # a basis of a larger ideal
    assert small.ok and small.is_gb and small.F_in_G is False and small.G_in_F and not small.holds
    more = S.check_basis(G + ["y-2"], F, char=0, variables=["x", "y"])   # an extra element not in (F)
    assert more.ok and more.F_in_G and more.G_in_F is False and not more.holds
    one_way = S.check_basis(G, F, char=0, variables=["x", "y"], both_ways=False)
    assert one_way.G_in_F is None and one_way.holds and "G_outside_F" not in one_way.remainders
    assert S.check_basis(G, F, char=65521, variables=["x", "y"]).holds


def test_check_basis_over_Q_of_t():
    """x^2 = t, x*y = 1 over Q(t): y = x/t, so {x - t*y, t*y^2 - 1} is the Groebner basis for dp (x > y)."""
    F = [{(2, 0, 0): 1, (0, 0, 1): -1}, {(1, 1, 0): 1, (0, 0, 0): -1}]       # over (x, y, t)
    G = ["x-t*y", "t*y^2-1"]
    assert S.check_basis(G, F, char=0, variables=["x", "y"], params=["t"]).holds
    not_gb = S.check_basis(["x-t*y", "x*y-1"], F, char=0, variables=["x", "y"], params=["t"])
    assert not_gb.ok and not_gb.is_gb is False and not_gb.F_in_G and not_gb.G_in_F
    wrong = S.check_basis(["x-t*y", "t*y^2+1"], F, char=0, variables=["x", "y"], params=["t"])
    assert wrong.ok and wrong.is_gb and not wrong.F_in_G and not wrong.holds
    assert S.check_basis(G, F, char=32003, variables=["x", "y"], params=["t"]).holds


def test_variables_named_like_the_scripts_identifiers(tmp_path):
    """Referee of M90: `ideal G = ...` shadows a ring variable G while later generators are read, silently (variables
    x, G gave holds True for (x) = (x, G); `ideal I = I - 1` is the ideal (-1)).  check_basis uses QSLIB_ names;
    ideal(), ring() and from_msolve_input refuse a name that is a variable."""
    for v in ["G", "F", "S", "r", "LG", "LS", "SF"]:
        chk = S.check_basis(["x"], ["x", v], char=0, variables=["x", v])
        assert chk.ok and chk.F_in_G is False and chk.G_in_F and not chk.holds, (v, chk.run.reason)
        assert S.check_basis(["x", v], ["x", v], char=0, variables=["x", v]).holds
    with pytest.raises(ValueError):
        S.check_basis(["x"], ["x"], char=0, variables=["x", "QSLIB_G"])
    with pytest.raises(ValueError, match="ideal name"):
        S.ideal(["I-1", "x-2"], ["I", "x"], name="I")
    assert S.ideal(["I2-1"], ["I2"], name="I") == "ideal I = I2-1;"
    with pytest.raises(ValueError, match="ring name"):
        S.ring(0, ["r", "x"])
    ms = tmp_path / "i.ms"
    ms.write_text("I,x\n0\n1*I-1,\n1*x-2\n")
    with pytest.raises(ValueError, match="ideal_name"):
        S.from_msolve_input(ms)
    ring_text, ideal_text = S.from_msolve_input(ms, ideal_name="J")
    r = S.run(ring_text + "\n" + ideal_text + "\n" + S.emit("J", "J"))
    assert r.ok and r.values["J"] == "I-1,x-2"


def test_check_basis_without_an_answer_raises():
    chk = S.check_basis(["x"], ["x"], char=0, variables=["x"], timeout=0.001)
    assert not chk.ok and chk.is_gb is None
    with pytest.raises(S.SingularError):
        chk.holds
