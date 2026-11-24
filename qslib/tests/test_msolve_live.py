"""Tests that run the msolve binary (tiny inputs, each with a timeout), with Singular as the independent engine.

Three groups:
  1. the strict format is read correctly: writer -> msolve -g 2 == Singular std, at two primes and over Q;
     inputs the linter tolerates give the same answer as their canonical form;
  2. the pitfalls: what msolve 0.11.0 does with inputs the linter rejects (these tests PIN msolve 0.11.0; if one fails
     after an msolve upgrade, update the pitfall list in qslib/README.md: the strict format itself stays valid).  The
     pin is keyed on the binary, not on `msolve -V` alone: master also answers 0.11.0 (M84), and msolve_version tells
     it apart by its help text, so with master on PATH these tests are skipped instead of failing or passing wrongly;
  3. the runner: NO_ANSWER for a crash, a spin killed by the timeout, an empty generator list, a truncated or stale
     output, and the OMP_NUM_THREADS trap under a memory limit.
"""
import os
import resource
import shutil
import subprocess
import time

import pytest

from qslib import msolve as M
from msolve_cases import PITFALLS, TOLERATED

VERSION = M.msolve_version()
pytestmark = pytest.mark.skipif(VERSION is None, reason="msolve is not installed")
only_011 = pytest.mark.skipif(VERSION != "0.11.0", reason="pins the behaviour of the msolve 0.11.0 release (found %s)"
                                                           % VERSION)
needs_singular = pytest.mark.skipif(shutil.which("Singular") is None, reason="Singular is not installed")
P1, P2 = 65521, 32003


def lead(mon):
    """Sort key of a monomial in the degree reverse lexicographic order (first variable largest)."""
    return (sum(mon), tuple(-e for e in reversed(mon)))


def normal(terms, p):
    """A polynomial {exponents: coefficient} made monic (mod p, or over Q for p = 0), as a hashable set."""
    lc = terms[max(terms, key=lead)]
    if p:
        inv = pow(int(lc) % p, -1, p)
        return frozenset((m, int(c) * inv % p) for m, c in terms.items())
    return frozenset((m, c / lc if c % lc else c // lc) for m, c in ((m, M.Fraction(c)) for m, c in terms.items()))


def answer_key(a):
    """Comparable content of an Answer: status and the basis as a set of monic polynomials."""
    assert a.ok, a.reason
    return a.status, a.char, a.variables, frozenset(normal(M.parse_polynomial(g, a.variables), a.char) for g in a.basis)


def run_text(tmp_path, name, text, **kw):
    path = tmp_path / name
    path.write_text(text)
    kw.setdefault("timeout", 20)
    kw.setdefault("lint", False)
    return M.run_msolve(path, **kw)


def singular_text(e):
    """A sympy expression in Singular's syntax, fully parenthesised and NOT expanded (Singular reads `x^2/3` as
    x^(2/3), so sympy's own printing cannot be used)."""
    if e.is_Add:
        return "(" + "+".join(singular_text(a) for a in e.args) + ")"
    if e.is_Mul:
        return "(" + "*".join(singular_text(a) for a in e.args) + ")"
    if e.is_Pow:
        return "(%s)^%d" % (singular_text(e.base), int(e.exp))
    if e.is_Rational:
        return "(%d/%d)" % (e.p, e.q) if e.q != 1 else "(%d)" % e.p
    assert e.is_Symbol, e
    return e.name


def singular_basis(exprs, variables, p):
    """Reduced Groebner basis (dp order) of sympy expressions by Singular, as a set of monic polynomials.  Singular
    gets the expressions unexpanded (parentheses, fractions, large integers): nothing of qslib's writer is used."""
    gens = ",\n".join(singular_text(e) for e in exprs)
    script = ("ring r = %d, (%s), dp;\nshort = 0;\noption(redSB);\nideal I = %s;\nideal G = std(I);\nint i;\n"
              "for (i = 1; i <= ncols(G); i++) { print(string(G[i])); }\nprint(\"END\");\nquit;\n"
              % (p, ",".join(variables), gens))
    r = subprocess.run(["Singular", "-q"], input=script, capture_output=True, text=True, timeout=60)
    lines = r.stdout.strip().split("\n")
    assert r.returncode == 0 and lines[-1] == "END" and "?" not in r.stdout, r.stdout[-400:]   # Singular goes on after errors
    return frozenset(normal(M.parse_polynomial(ln, variables), p) for ln in lines[:-1])


# ---------------------------------------------------------------------------------------------------------------------
# 1. the strict format is read correctly
# ---------------------------------------------------------------------------------------------------------------------

def systems():
    import sympy
    x, y, z, h, g, s = sympy.symbols("x y z h g s")
    R = sympy.Rational
    return {
        # coefficients >= 2^31 written first and later, >= 2^63, >= 2^64 (the defects of the truncation kind)
        "large": (["x", "y", "z"], [2**31 * x * y + (2**64 + 9) * z - 1, 2**63 * x**2 - (2**32 + 3) * y * z + 7 * z,
                                    x + y + z - (2**31 + 5)], [], None),
        # rational coefficients (misread in characteristic p when written as fractions)
        "rational": (["x", "y", "z"], [R(2, 3) * x**2 - R(1, 7) * y + R(5, 11), x * y - R(3, 5) * z,
                                       R(1, 2) * z**2 - x + R(1, 3)], [], None),
        # guards that are products with numbers inside, and a Rabinowitsch target that is a product
        "guards": (["h", "g", "s"], [h * s - g, s**3 - 2 * s + g * h], [(16 * h + g) * (h - 1), -12 * g], s * (s - h)),
        # a target in the radical: s^2 vanishes on V(s^3), so the ideal with the target is the unit ideal
        "radical": (["h", "s"], [s**3, h - 1], [h], s**2),
    }


@needs_singular
@pytest.mark.parametrize("name", ["large", "rational", "guards", "radical"])
@pytest.mark.parametrize("p", [P1, P2])
def test_writer_round_trip_against_singular(tmp_path, name, p):
    import sympy
    variables, gens, guards, target = systems()[name]
    info = M.write_input(tmp_path / "in.ms", gens, p, variables, guards=guards, target=target)
    assert not M.lint_file(info.path).counts
    run = M.run_msolve(info.path, timeout=60)
    assert run.answer.ok and run.answer.variables == info.variables and run.answer.char == p
    # the same system for Singular, with the auxiliary equations as unexpanded products
    aux = [sympy.Symbol(v) * q - 1 for v, q in zip(info.guard_variables, guards)]
    if target is not None:
        aux.append(sympy.Symbol(info.target_variable) * target - 1)
    assert answer_key(run.answer)[3] == singular_basis(gens + aux, info.variables, p)
    assert run.answer.is_unit == (name == "radical")


@needs_singular
def test_writer_round_trip_over_Q(tmp_path):
    variables, gens, _, _ = systems()["rational"]
    info = M.write_input(tmp_path / "in.ms", gens, 0, variables)
    run = M.run_msolve(info.path, timeout=60)
    assert run.answer.ok and run.answer.char == 0
    assert answer_key(run.answer)[3] == singular_basis(gens, variables, 0)


@pytest.mark.parametrize("name,text,warn", TOLERATED, ids=[e[0] for e in TOLERATED])
def test_tolerated_inputs_are_read_like_their_canonical_form(tmp_path, name, text, warn):
    parsed = M.parse_input(text)
    assert parsed.report.ok
    canonical, _ = M.format_input(parsed.polys, parsed.char, parsed.variables, keep_unused=True)
    raw, canon = run_text(tmp_path, "raw.ms", text), run_text(tmp_path, "canon.ms", canonical)
    assert raw.returncode == 0 and canon.returncode == 0
    assert answer_key(raw.answer) == answer_key(canon.answer)


def test_long_terms_and_many_variables(tmp_path):
    """A term of several thousand characters in 120 variables with long names is read correctly."""
    names = ["v%030d" % i for i in range(120)]
    big = {tuple((i % 3) + 1 for i in range(120)): 7, (0,) * 120: -7}
    ones = [{tuple(int(j == i) for j in range(120)): 1, (0,) * 120: -1} for i in range(1, 120)]
    info = M.write_input(tmp_path / "long.ms", [big] + ones, P1, names)
    run = M.run_msolve(info.path, timeout=60)
    first = [g for g in run.answer.basis if names[0] + "^" in g]
    assert len(run.answer.basis) == 120 and first == ["1*%s^1+65520" % names[0]]


# ---------------------------------------------------------------------------------------------------------------------
# 2. pitfalls of msolve 0.11.0
# ---------------------------------------------------------------------------------------------------------------------

@only_011
@pytest.mark.parametrize("name,text,variables,intended,behaviour", PITFALLS, ids=[e[0] for e in PITFALLS])
def test_pitfall(tmp_path, name, text, variables, intended, behaviour):
    import sympy
    assert not M.lint_text(text).ok                           # the linter rejects the input ...
    bad = run_text(tmp_path, "bad.ms", text, timeout=3)       # ... and this is what msolve does with it
    if behaviour == "none":
        assert not bad.answer.ok
        return
    assert bad.returncode == 0 and bad.answer.ok              # silent: exit status 0 and a complete answer
    char = int(next(ln for ln in text.split("\n") if ln.strip().isdigit()))
    info = M.write_input(tmp_path / "good.ms", [sympy.sympify(s) for s in intended], char, variables.split(","),
                         keep_unused=True)
    good = M.run_msolve(info.path, timeout=20)
    assert good.answer.ok
    assert answer_key(bad.answer) != answer_key(good.answer)  # ... which is not the answer for the system meant


@only_011
def test_pitfall_exponent_is_16_bit(tmp_path):
    bad = run_text(tmp_path, "bad.ms", "x,y\n65521\nx^65536-y,\ny-1\n")
    assert bad.answer.basis == ("1*y^1+65520",)               # x^65536 was read as x^0
    ok = run_text(tmp_path, "ok.ms", "x,y\n65521\nx^32767-y,\ny-1\n", lint=True)
    assert ok.answer.basis == ("1*y^1+65520", "1*x^32767+65520")


@only_011
def test_pitfall_composite_characteristic_is_not_refused(tmp_path):
    run = run_text(tmp_path, "bad.ms", "x,y\n65520\nx-1,\ny-2\n")
    assert run.returncode == 0 and run.answer.ok              # msolve computes "modulo 65520" without a warning
    assert not M.lint_text("x,y\n65520\nx-1,\ny-2\n").ok


@only_011
def test_pitfall_non_first_coefficient_between_2_31_and_2_63_is_read(tmp_path):
    """Why the linter's limit is 2^31 although only the first-written coefficient is truncated there: the strict
    format does not depend on the position.  This pins the positional behaviour."""
    c = 2**32 + 3
    later = run_text(tmp_path, "later.ms", "x,y\n65521\ny-1+%d*x,\ny-2\n" % c)
    good = run_text(tmp_path, "good.ms", "x,y\n65521\ny-1+%d*x,\ny-2\n" % (c % P1), lint=True)
    first = run_text(tmp_path, "first.ms", "x,y\n65521\n%d*x+y-1,\ny-2\n" % c)
    assert answer_key(later.answer) == answer_key(good.answer) != answer_key(first.answer)


# ---------------------------------------------------------------------------------------------------------------------
# 3. the runner
# ---------------------------------------------------------------------------------------------------------------------

SMALL = "x,y,z\n65521\n1*x^2+1*y^2+1*z^2+65518,\n1*x*y+65520*z,\n1*x+1*y+1*z+65520\n"
UNIT_OUT = ("#Reduced Groebner basis data\n#---\n#field characteristic: 65521\n#variable order:       x, y, z\n"
            "#monomial order:       graded reverse lexicographical\n#length of basis:      1 element\n#---\n[1]:\n")
FIND_OUT = 'out=""; while [ $# -gt 0 ]; do [ "$1" = "-o" ] && out=$2; shift; done\n'


def fake(tmp_path, name, body):
    """An executable shell script standing in for msolve; $out is the file given after -o."""
    path = tmp_path / name
    path.write_text("#!/bin/bash\n" + FIND_OUT + body)
    path.chmod(0o755)
    return str(path)


def gone(pid, wait=2.0):
    """True once no process `pid` exists (zombies of other parents count as existing, so wait a little)."""
    end = time.time() + wait
    while time.time() < end:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return True
        try:
            with open("/proc/%d/stat" % pid) as fh:
                if fh.read().split(")")[-1].split()[0] == "Z":
                    return True
        except OSError:
            return True
        time.sleep(0.05)
    return False


def test_run_modes_agree(tmp_path):
    g2 = run_text(tmp_path, "s.ms", SMALL, lint=True, threads=2)
    assert g2.answer.status == M.BASIS and g2.returncode == 0 and not g2.timed_out and g2.answer.mode == "g2"
    assert g2.command[0] == "msolve" and "-t" in g2.command and g2.command[g2.command.index("-g") + 1] == "2"
    assert g2.omp_num_threads == 2 and g2.max_rss_kb > 1000 and 0 < g2.seconds < 20
    assert g2.lint is not None and g2.lint.ok and g2.output_path.endswith("s.ms.out") and not g2.probabilistic
    g1 = run_text(tmp_path, "s.ms", SMALL, mode="g1", max_pairs=100)
    assert g1.answer.mode == "g1" and "-m" in g1.command
    assert g1.answer.leading_monomials() == g2.answer.leading_monomials() and g1.answer.vdim() == 4
    sol = run_text(tmp_path, "s.ms", SMALL, mode="solve")
    assert sol.answer.status == M.SOLUTIONS and sol.answer.dimension == 0 and sol.answer.degree == 4
    assert "-g" not in sol.command
    el = run_text(tmp_path, "s.ms", SMALL, elim=2)
    assert el.answer.eliminated == 2 and el.answer.elimination_ideal() == ("1*z^2+65519*z^1+65520",)
    pr = run_text(tmp_path, "s.ms", SMALL, linalg=44)
    assert pr.probabilistic and pr.command[pr.command.index("-l") + 1] == "44"
    assert answer_key(pr.answer) == answer_key(g2.answer)


def test_run_unit_and_positive_dimension(tmp_path):
    u = run_text(tmp_path, "u.ms", "x,y\n65521\n1*x+65520,\n1*x+65519,\n1*y\n", lint=True)
    assert u.answer.is_unit and u.answer.status == M.UNIT
    us = run_text(tmp_path, "u.ms", "x,y\n65521\n1*x+65520,\n1*x+65519,\n1*y\n", mode="solve")
    assert us.answer.is_unit and us.answer.dimension == -1
    pos = run_text(tmp_path, "p.ms", "x,y\n65521\n1*x*y+65520\n", mode="solve")
    assert pos.answer.status == M.SOLUTIONS and pos.answer.dimension == 1
    pg = run_text(tmp_path, "p.ms", "x,y\n65521\n1*x*y+65520\n", mode="g1")
    assert pg.answer.status == M.BASIS and pg.answer.vdim() is None


def test_run_sets_omp_num_threads_and_records_the_memory_limit(tmp_path):
    exe = fake(tmp_path, "fake_env", 'echo "$OMP_NUM_THREADS" > "$out.env"\ncat > "$out" <<EOF\n%sEOF\n' % UNIT_OUT)
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, threads=3)
    assert (tmp_path / "s.ms.out.env").read_text().strip() == "3" and run.omp_num_threads == 3
    assert run.answer.is_unit
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    inf = resource.RLIM_INFINITY
    assert run.rlimit_as == (-1 if soft == inf else soft, -1 if hard == inf else hard)


def test_run_crash_is_no_answer(tmp_path):
    exe = fake(tmp_path, "fake_segv", "kill -SEGV $$\n")
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert run.returncode == -11 and not run.answer.ok and "SIGSEGV" in run.answer.reason
    with pytest.raises(M.NoAnswerError):
        run.answer.is_unit
    # a complete-looking output followed by a crash is still no answer
    exe = fake(tmp_path, "fake_late_segv", 'cat > "$out" <<EOF\n%sEOF\nkill -SEGV $$\n' % UNIT_OUT)
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert M.read_answer(run.output_path).status == M.UNIT and run.answer.status == M.NO_ANSWER
    exe = fake(tmp_path, "fake_rc1", 'cat > "$out" <<EOF\n%sEOF\nexit 1\n' % UNIT_OUT)
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert run.returncode == 1 and run.answer.status == M.NO_ANSWER and "exit status 1" in run.answer.reason


def test_run_spin_is_killed_by_the_timeout(tmp_path):
    exe = fake(tmp_path, "fake_spin", 'echo $$ > "$out.pid"\nwhile :; do :; done\n')
    t0 = time.time()
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, timeout=1)
    assert run.timed_out and run.answer.status == M.NO_ANSWER and "timeout" in run.answer.reason
    assert run.returncode == -9 and 0.9 < time.time() - t0 < 5
    assert gone(int((tmp_path / "s.ms.out.pid").read_text()))


def test_run_timeout_kills_the_whole_process_group(tmp_path):
    exe = fake(tmp_path, "fake_child", 'sleep 300 &\necho $! > "$out.pid"\nwait\n')
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, timeout=1)
    assert run.timed_out and not run.answer.ok
    assert gone(int((tmp_path / "s.ms.out.pid").read_text()))


def test_run_output_flood_is_drained_and_capped(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "LOG_LIMIT", 100000)
    exe = fake(tmp_path, "fake_flood", 'yes "Allocating memory for matrix failed, segmentation fault will follow." >&2\n')
    log = tmp_path / "flood.log"
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, timeout=1, log_path=log)
    assert run.timed_out and not run.answer.ok and "Allocating memory" in run.stderr_tail
    assert log.stat().st_size == 100000


def test_run_empty_generator_list(tmp_path):
    rejected = run_text(tmp_path, "e.ms", "x,y\n65521\n", lint=True)
    assert rejected.returncode is None and rejected.command == () and not rejected.answer.ok
    assert "rejected by the linter" in rejected.answer.reason and "no-polynomials" in rejected.answer.reason
    ran = run_text(tmp_path, "e.ms", "x,y\n65521\n", lint=False)
    assert ran.returncode == 0 and ran.answer.status == M.NO_ANSWER       # msolve: exit status 0 and no output


def test_run_rejected_input_is_not_run_and_stale_output_is_removed(tmp_path):
    exe = fake(tmp_path, "fake_unit", 'touch "$out.ran"\ncat > "$out" <<EOF\n%sEOF\n' % UNIT_OUT)
    (tmp_path / "bad.ms.out").write_text(UNIT_OUT)                        # a stale answer from an earlier run
    run = run_text(tmp_path, "bad.ms", "x,z\n65521\nz*16*x-1,\nx-3\n", executable=exe, lint=True)
    assert not run.answer.ok and "coefficient-not-first" in run.answer.reason
    assert not (tmp_path / "bad.ms.out.ran").exists() and not (tmp_path / "bad.ms.out").exists()
    # the same stale file, a run that fails: the old answer must not be read
    (tmp_path / "s.ms.out").write_text(UNIT_OUT)
    run = run_text(tmp_path, "s.ms", SMALL, executable=fake(tmp_path, "fake_nothing", "exit 0\n"))
    assert run.returncode == 0 and run.answer.status == M.NO_ANSWER and "no output file" in run.answer.reason


def test_run_truncated_output_is_no_answer(tmp_path):
    exe = fake(tmp_path, "fake_half", 'head -c 230 > "$out" <<EOF\n%sEOF\n' % UNIT_OUT.replace("[1]:", "[1*x^1+3,\n1*y"))
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert run.returncode == 0 and run.answer.status == M.NO_ANSWER
    exe = fake(tmp_path, "fake_empty", ': > "$out"\n')
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert run.returncode == 0 and run.answer.status == M.NO_ANSWER and "empty output" in run.answer.reason


def test_run_argument_checks(tmp_path):
    (tmp_path / "s.ms").write_text(SMALL)
    with pytest.raises(TypeError):
        M.run_msolve(tmp_path / "s.ms")                                   # the timeout is required
    with pytest.raises(ValueError):
        M.run_msolve(tmp_path / "s.ms", timeout=0)
    with pytest.raises(ValueError):
        M.run_msolve(tmp_path / "s.ms", timeout=5, mode="g3")
    run = M.run_msolve(tmp_path / "s.ms", timeout=5, executable=str(tmp_path / "no_such_msolve"))
    assert not run.answer.ok and "cannot start" in run.answer.reason and run.returncode is None
    missing = M.run_msolve(tmp_path / "missing.ms", timeout=5)
    assert not missing.answer.ok and "rejected by the linter" in missing.answer.reason


def test_run_verbose_log_and_cores(tmp_path):
    log = tmp_path / "v.log"
    cores = "%d" % sorted(os.sched_getaffinity(0))[0]
    run = run_text(tmp_path, "s.ms", SMALL, verbose=2, log_path=log, cores=cores)
    assert run.answer.status == M.BASIS and run.command[:3] == ("taskset", "-c", cores)
    assert log.stat().st_size > 0 and run.stderr_tail


@only_011
def test_msolve_without_omp_num_threads_under_a_memory_limit(tmp_path):
    """The trap (qslib/README.md, Environment): under `ulimit -v`, msolve 0.11.0 started WITHOUT OMP_NUM_THREADS segfaults (3 GiB)
    or spins (2 GiB); the runner must report NO_ANSWER.  With the variable set (as run_msolve always does) the same
    run under 2 GiB gives the answer."""
    limit2 = "ulimit -v 2097152\n"
    without = tmp_path / "msolve_no_omp"
    without.write_text("#!/bin/bash\n" + limit2 + 'unset OMP_NUM_THREADS\nexec msolve "$@"\n')
    without.chmod(0o755)
    spin = run_text(tmp_path, "s.ms", SMALL, executable=str(without), timeout=2)
    assert spin.answer.status == M.NO_ANSWER and (spin.timed_out or spin.returncode != 0)
    with3 = tmp_path / "msolve_no_omp_3g"
    with3.write_text('#!/bin/bash\nulimit -v 3145728 2>/dev/null\nunset OMP_NUM_THREADS\nexec msolve "$@"\n')
    with3.chmod(0o755)
    crash = run_text(tmp_path, "s.ms", SMALL, executable=str(with3), timeout=2)
    assert crash.answer.status == M.NO_ANSWER
    with_omp = tmp_path / "msolve_omp"
    with_omp.write_text("#!/bin/bash\n" + limit2 + 'exec msolve "$@"\n')
    with_omp.chmod(0o755)
    fine = run_text(tmp_path, "s.ms", SMALL, executable=str(with_omp), timeout=20)
    assert fine.answer.status == M.BASIS and fine.answer.vdim() == 4


def test_version_tells_a_development_build_from_0_11_0(tmp_path):
    """msolve master answers `-V` with 0.11.0 (M84); the pin of the pitfall tests must not hold for it."""
    def stub(name, help_line):
        path = tmp_path / name
        path.write_text('#!/bin/bash\n[ "$1" = "-V" ] && { echo 0.11.0; exit 0; }\necho "%s"\nexit 1\n' % help_line)
        path.chmod(0o755)
        return str(path)
    assert M.msolve_version(stub("release", "-V, --version               Prints msolve's version")) == "0.11.0"
    assert M.msolve_version(stub("master", "    --elim-drl           EDRL  With option -e: compute a Groebner basis")) \
        == "0.11.0+dev"
    assert M.msolve_version(str(tmp_path / "no_such_msolve")) is None


def test_run_realtime_signal_is_no_answer(tmp_path):
    # real-time signals have no name in signal.Signals; the runner must still return NO ANSWER (review of M39)
    exe = fake(tmp_path, "fake_rt", "kill -40 $$\n")
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe)
    assert run.returncode == -40 and run.answer.status == M.NO_ANSWER and "signal 40" in run.answer.reason
