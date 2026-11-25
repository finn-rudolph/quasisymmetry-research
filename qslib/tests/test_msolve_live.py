"""Tests that run the msolve binary (tiny inputs, each with a timeout), with Singular as the independent engine.

Three groups:
  1. the strict format is read correctly: writer -> msolve -g 2 == Singular std, at two primes and over Q;
     inputs the linter tolerates give the same answer as their canonical form;
  2. the pitfalls: what msolve 0.11.0 does with inputs the linter rejects (these tests PIN msolve 0.11.0, run
     explicitly on this machine's 0.11.0 release, msolve_suite.reference_executable(); master's behaviour on the same
     inputs is pinned by the master suite, qslib/msolve_suite.py).  The pin is keyed on the binary, not on `msolve -V`
     alone: master also answers 0.11.0 (M84), and msolve_version tells it apart by its help text;
  3. the runner: NO_ANSWER for a crash, a spin killed by the timeout, an empty generator list, a truncated or stale
     output, and the OMP_NUM_THREADS trap under a memory limit.
Everything else runs the library's default, this machine's msolve master build (it must have a pass of the master
suite: otherwise these tests fail with BuildError, which says how to run the suite).  Stand-ins (shell scripts) are
run with require_pass=False.
"""
import os
import resource
import shutil
import subprocess
import time

import pytest

from qslib import msolve as M
from qslib import msolve_suite
from msolve_cases import PITFALLS, TOLERATED

REF = msolve_suite.reference_executable()            # the 0.11.0 release on this machine (or None)
MASTER = any(os.path.isfile(c) for c in M.master_candidates())
VERSION = "0.11.0+dev"                               # the build of the library's default (a master build)
pytestmark = pytest.mark.skipif(not MASTER, reason="no msolve master build for this machine (%s)"
                                % ", ".join(M.master_candidates()))
only_011 = pytest.mark.skipif(REF is None, reason="pins the behaviour of the msolve 0.11.0 release (not installed)")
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
    if kw.get("executable") is not None:
        kw.setdefault("require_pass", False)        # stand-ins and the 0.11.0 reference, named explicitly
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
    bad = run_text(tmp_path, "bad.ms", text, timeout=3, executable=REF)    # ... and this is what 0.11.0 does
    if behaviour == "none":
        assert not bad.answer.ok
        return
    assert bad.returncode == 0 and bad.answer.ok              # silent: exit status 0 and a complete answer
    char = int(next(ln for ln in text.split("\n") if ln.strip().isdigit()))
    info = M.write_input(tmp_path / "good.ms", [sympy.sympify(s) for s in intended], char, variables.split(","),
                         keep_unused=True)
    good = M.run_msolve(info.path, timeout=20, executable=REF)
    assert good.answer.ok
    assert answer_key(bad.answer) != answer_key(good.answer)  # ... which is not the answer for the system meant


@only_011
def test_pitfall_exponent_is_16_bit(tmp_path):
    bad = run_text(tmp_path, "bad.ms", "x,y\n65521\nx^65536-y,\ny-1\n", executable=REF)
    assert bad.answer.basis == ("1*y^1+65520",)               # x^65536 was read as x^0
    ok = run_text(tmp_path, "ok.ms", "x,y\n65521\nx^32767-y,\ny-1\n", lint=True, executable=REF)
    assert ok.answer.basis == ("1*y^1+65520", "1*x^32767+65520")


@only_011
def test_pitfall_composite_characteristic_is_not_refused(tmp_path):
    run = run_text(tmp_path, "bad.ms", "x,y\n65520\nx-1,\ny-2\n", executable=REF)
    assert run.returncode == 0 and run.answer.ok              # msolve computes "modulo 65520" without a warning
    assert not M.lint_text("x,y\n65520\nx-1,\ny-2\n").ok


@only_011
def test_pitfall_non_first_coefficient_between_2_31_and_2_63_is_read(tmp_path):
    """Why the linter's limit is 2^31 although only the first-written coefficient is truncated there: the strict
    format does not depend on the position.  This pins the positional behaviour."""
    c = 2**32 + 3
    later = run_text(tmp_path, "later.ms", "x,y\n65521\ny-1+%d*x,\ny-2\n" % c, executable=REF)
    good = run_text(tmp_path, "good.ms", "x,y\n65521\ny-1+%d*x,\ny-2\n" % (c % P1), lint=True, executable=REF)
    first = run_text(tmp_path, "first.ms", "x,y\n65521\n%d*x+y-1,\ny-2\n" % c, executable=REF)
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
    assert g2.command[0] == M.default_executable() and g2.command[g2.command.index("-g") + 1] == "2"
    assert "-t" in g2.command and g2.version == "0.11.0+dev"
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


def test_run_sets_omp_num_threads_and_records_the_memory_limit(tmp_path, monkeypatch):
    exe = fake(tmp_path, "fake_env", 'echo "$OMP_NUM_THREADS $OMP_WAIT_POLICY" > "$out.env"\ncat > "$out" <<EOF\n%sEOF\n'
               % UNIT_OUT)
    monkeypatch.delenv("OMP_WAIT_POLICY", raising=False)
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, threads=3)
    # OMP_WAIT_POLICY=PASSIVE by default (M88/W11H3T: master's idle threads spin otherwise), the caller's value wins
    assert (tmp_path / "s.ms.out.env").read_text().strip() == "3 PASSIVE" and run.omp_num_threads == 3
    assert run.omp_wait_policy == "PASSIVE" and run.answer.is_unit
    monkeypatch.setenv("OMP_WAIT_POLICY", "ACTIVE")
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, threads=2)
    assert (tmp_path / "s.ms.out.env").read_text().strip() == "2 ACTIVE" and run.omp_wait_policy == "ACTIVE"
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


def test_run_memory_cap_kills_the_run(tmp_path):
    """max_rss_gb: a run above the cap is killed (NO ANSWER 'memory cap', not a timeout); below it nothing happens."""
    import sys
    exe = fake(tmp_path, "fake_hog", 'exec %s -c "x = bytearray(400 * 2**20); import time; time.sleep(30)"\n'
               % sys.executable)
    t0 = time.time()
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, timeout=20, max_rss_gb=0.2)
    assert not run.answer.ok and "memory cap" in run.answer.reason and not run.timed_out and time.time() - t0 < 10
    ok = run_text(tmp_path, "s.ms", SMALL, lint=True, max_rss_gb=1.0)
    assert ok.answer.status == M.BASIS
    with pytest.raises(ValueError):
        run_text(tmp_path, "s.ms", SMALL, max_rss_gb=0)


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
    run = M.run_msolve(tmp_path / "s.ms", timeout=5, executable=str(tmp_path / "no_such_msolve"), require_pass=False)
    assert not run.answer.ok and "cannot start" in run.answer.reason and run.returncode is None
    with pytest.raises(M.BuildError, match="not found"):           # named explicitly and checked: refused
        M.run_msolve(tmp_path / "s.ms", timeout=5, executable=str(tmp_path / "no_such_msolve"))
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
    without.write_text("#!/bin/bash\n" + limit2 + 'unset OMP_NUM_THREADS\nexec %s "$@"\n' % REF)
    without.chmod(0o755)
    spin = run_text(tmp_path, "s.ms", SMALL, executable=str(without), timeout=2)
    assert spin.answer.status == M.NO_ANSWER and (spin.timed_out or spin.returncode != 0)
    with3 = tmp_path / "msolve_no_omp_3g"
    with3.write_text('#!/bin/bash\nulimit -v 3145728 2>/dev/null\nunset OMP_NUM_THREADS\nexec %s "$@"\n' % REF)
    with3.chmod(0o755)
    crash = run_text(tmp_path, "s.ms", SMALL, executable=str(with3), timeout=2)
    assert crash.answer.status == M.NO_ANSWER
    with_omp = tmp_path / "msolve_omp"
    with_omp.write_text("#!/bin/bash\n" + limit2 + 'exec %s "$@"\n' % REF)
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


# ---------------------------------------------------------------------------------------------------------------------
# 4. provenance: which input, which binary, which build (P3 of rounds/R11/qslib_check/PROPOSALS.md)
# ---------------------------------------------------------------------------------------------------------------------

def master_stub(tmp_path, name="msolve_master", help_line="    --elim-drl           EDRL  With option -e: ..."):
    """A stand-in for a development build: answers -V with 0.11.0 (as master does), lists `help_line` in its help
    text, records its arguments and runs the real msolve (the default build) for everything else."""
    real = M.default_executable()
    path = tmp_path / name
    path.write_text('#!/bin/bash\n[ "$1" = "-V" ] && { echo 0.11.0; exit 0; }\n'
                    '[ "$1" = "-h" ] && { echo "%s"; exit 0; }\necho "$@" > "%s.args"\n'
                    'args=(); while [ $# -gt 0 ]; do [ "$1" = "--elim-drl" ] && { shift 2; continue; }; '
                    'args+=("$1"); shift; done\nexec %s "${args[@]}"\n' % (help_line, path, real))
    path.chmod(0o755)
    return str(path)


def test_run_records_input_hash_binary_and_build(tmp_path):
    import hashlib
    run = run_text(tmp_path, "s.ms", SMALL, lint=True)
    assert run.input_sha256 == hashlib.sha256(SMALL.encode()).hexdigest()
    assert run.executable_path == M.default_executable() and run.version == VERSION
    line = run.summary()
    assert line.startswith("BASIS (g2, 3 elements); input sha256 %s; msolve %s " % (run.input_sha256[:16], VERSION))
    assert "\n" not in line and " s; peak " in line
    # without the linter the input is hashed all the same; a rejected input carries its hash too
    assert run_text(tmp_path, "s.ms", SMALL, lint=False).input_sha256 == run.input_sha256
    bad = run_text(tmp_path, "b.ms", "x,z\n65521\nz*16*x-1,\nx-3\n", lint=True)
    assert bad.input_sha256 and bad.command == () and bad.summary().startswith("NO ANSWER (input rejected")
    missing = M.run_msolve(tmp_path / "missing.ms", timeout=5)
    assert missing.input_sha256 is None and "input sha256 ?" in missing.summary()
    nobin = M.run_msolve(tmp_path / "s.ms", timeout=5, executable=str(tmp_path / "no_such_msolve"),
                         require_pass=False)
    assert nobin.executable_path is None and nobin.version is None and "msolve unknown (not found)" in nobin.summary()


def test_run_names_a_development_build_and_passes_elim_drl_only_to_it(tmp_path):
    exe = master_stub(tmp_path)
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, elim=2, elim_drl=0)
    assert run.answer.ok and run.version == "0.11.0+dev" and run.executable_path == os.path.realpath(exe)
    i = run.command.index("--elim-drl")
    assert run.command[i + 1] == "0" and "--elim-drl 0" in (tmp_path / "msolve_master.args").read_text()
    assert "msolve 0.11.0+dev " in run.summary()
    release = master_stub(tmp_path, "msolve_release", "-V, --version   Prints msolve's version")
    with pytest.raises(ValueError, match="development builds"):
        run_text(tmp_path, "s.ms", SMALL, executable=release, elim=2, elim_drl=0)
    if REF:
        with pytest.raises(ValueError, match="development builds"):
            run_text(tmp_path, "s.ms", SMALL, elim=2, elim_drl=0, executable=REF)   # the 0.11.0 release
    with pytest.raises(ValueError, match="elim"):
        run_text(tmp_path, "s.ms", SMALL, executable=exe, elim_drl=0)  # --elim-drl acts on -e runs only
    with pytest.raises(ValueError):
        run_text(tmp_path, "s.ms", SMALL, executable=exe, elim=2, elim_drl=3)
    # a binary replaced after the run: the build that ran can no longer be told
    replaced = master_stub(tmp_path, "msolve_replaced")
    run = run_text(tmp_path, "s.ms", SMALL, executable=replaced)
    os.utime(replaced, ns=(0, 0))
    assert run.version is None


def test_cli_prints_the_build(tmp_path):
    import sys
    exe = master_stub(tmp_path)
    env = dict(os.environ, HOME=str(tmp_path))
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "version", "--msolve", exe], capture_output=True,
                       text=True, env=env, timeout=60)
    lines = r.stdout.strip().split("\n")                                  # a build without a pass: named, refused
    assert r.returncode == 3 and lines[0] == "0.11.0+dev ~/msolve_master"   # $HOME written as ~
    assert lines[1].startswith("NOT ADMITTED: msolve ~/msolve_master") and "qslib.msolve suite" in lines[1]
    registry = tmp_path / "passes.jsonl"                                   # registered: admitted
    registry.write_text(M.json_dumps({"result": "PASS", "fingerprint": M.build_identity(exe)["fingerprint"]}) + "\n")
    env[M.REGISTRY_ENV] = str(registry)
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "version", "--msolve", exe], capture_output=True,
                       text=True, env=env, timeout=60)
    assert r.returncode == 0 and r.stdout.strip() == "0.11.0+dev ~/msolve_master"
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "which", "--msolve", exe], capture_output=True,
                       text=True, env=env, timeout=60)
    assert r.returncode == 0 and r.stdout.strip() == os.path.realpath(exe)
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "version", "--msolve", str(tmp_path / "nothing")],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 3 and r.stdout.startswith("unknown")
    (tmp_path / "s.ms").write_text(SMALL)
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "run", str(tmp_path / "s.ms"), "--timeout", "20",
                        "--msolve", exe, "--elim", "2", "--elim-drl", "0"], capture_output=True, text=True,
                       env=env, timeout=60)
    assert r.returncode == 0 and "   msolve: 0.11.0+dev ~/msolve_master\n" in r.stdout and "--elim-drl 0" in r.stdout
    if REF:
        r = subprocess.run([sys.executable, "-m", "qslib.msolve", "run", str(tmp_path / "s.ms"), "--timeout", "20",
                            "--elim", "2", "--elim-drl", "0", "--msolve", REF], capture_output=True, text=True,
                           timeout=60)
        assert r.returncode == 3 and "NO ANSWER (refused: --elim-drl exists only in development builds" in r.stdout
    del env[M.REGISTRY_ENV]                                                # not registered: refused, not run
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "run", str(tmp_path / "s.ms"), "--timeout", "20",
                        "--msolve", exe], capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 3 and "NO ANSWER (refused: msolve ~/msolve_master" in r.stdout and "cmd: (not run)" in r.stdout


def test_probe_of_a_binary_is_bounded(tmp_path):
    """msolve -V under `ulimit -v` without OMP_NUM_THREADS spins (seen with 0.11.0 at 2 GiB): a probe must end."""
    spin = tmp_path / "spin"
    spin.write_text("#!/bin/bash\nsleep 300 &\nwhile :; do :; done\n")
    spin.chmod(0o755)
    t0 = time.time()
    assert M._capture([str(spin)], timeout=0.5) is None and time.time() - t0 < 5
    flood = tmp_path / "flood"
    flood.write_text("#!/bin/bash\nyes 0.11.0\n")
    flood.chmod(0o755)
    out = M._capture([str(flood)], timeout=10, limit=10000)
    assert out is not None and len(out) == 10000 and out.startswith("0.11.0\n")
    assert M._capture([str(tmp_path / "nothing")]) is None


def test_display_path_hides_the_home_directory(tmp_path, monkeypatch):
    home = os.path.expanduser("~")
    assert M.display_path(os.path.join(home, "opt", "msolve")) == "~/opt/msolve"
    assert M.display_path(home + "x/msolve") == home + "x/msolve" and M.display_path("/usr/bin/msolve") == "/usr/bin/msolve"
    # $HOME a symbolic link (referee of M90): executable_path is resolved, so the real home must be hidden as well
    (tmp_path / "real").mkdir()
    (tmp_path / "link").symlink_to(tmp_path / "real")
    monkeypatch.setenv("HOME", str(tmp_path / "link"))
    real = os.path.realpath(tmp_path / "real")
    assert M.display_path(os.path.join(real, "opt", "msolve")) == "~/opt/msolve"
    assert M.display_path(str(tmp_path / "link" / "bin" / "msolve")) == "~/bin/msolve"


# ---------------------------------------------------------------------------------------------------------------------
# 5. parametrisations and Galois orbits (msolve -P 1; P4 of rounds/R11/qslib_check/PROPOSALS.md)
# ---------------------------------------------------------------------------------------------------------------------

def solve(tmp_path, polys, variables, p=P1, name="sol.ms"):
    import sympy
    info = M.write_input(tmp_path / name, [sympy.sympify(f) for f in polys], p, variables)
    run = M.run_msolve(info.path, timeout=20, mode="solve", param=1)
    assert run.answer.ok, run.answer.reason
    return run.answer


def test_sign_of_msolves_parametrization_is_pinned(tmp_path):
    """x^2 + y - 3, y^2 - 2x - 1 mod 65521: msolve prints the numerator 1/2 - y^2/2 for x = (y^2 - 1)/2: x = -v(y)."""
    polys = ["x^2 + y - 3", "y^2 - 2*x - 1"]
    par = solve(tmp_path, polys, ["x", "y"]).parametrization()
    assert par.variables == ("x", "y") and par.numerators == ((32761, 0, 32760),)
    assert par.coordinates()["x"] == ([32760, 0, 32761], [1])
    orbits = M.galois_orbits(par, check=polys, variables=["x", "y"])
    assert all(o.verified for o in orbits) and sum(o.degree for o in orbits) == 4
    flipped = M.Parametrization(**{**par.__dict__, "numerators": ((P1 - 32761, 0, P1 - 32760),)})
    with pytest.raises(ValueError, match="does not satisfy"):
        M.galois_orbits(flipped, check=polys, variables=["x", "y"])                 # the other sign fails


def test_rational_points_and_a_quadratic_orbit(tmp_path):
    import flint
    n = next(a for a in range(2, P1) if pow(a, (P1 - 1) // 2, P1) == P1 - 1)        # a non-square mod p
    polys = ["(x - 1)*(x - 2)*(x^2 - %d)" % n, "y - x - 3"]
    par = solve(tmp_path, polys, ["x", "y"]).parametrization()
    ctx = flint.nmod_mpoly_ctx.get(["x", "y"], P1, flint.Ordering.degrevlex)
    x, y = ctx.gens()
    check = [(x - 1) * (x - 2) * (x**2 - n), y - x - 3]                               # flint polynomials
    orbits = M.galois_orbits(par, check=check)
    assert [o.degree for o in orbits] == [1, 1, 2] and all(o.verified and o.multiplicity == 1 for o in orbits)
    pts = sorted((o.coordinates["x"][0], o.coordinates["y"][0]) for o in orbits if o.degree == 1)
    assert pts == [(1, 4), (2, 5)]
    quad = orbits[2]
    assert len(quad.coordinates["x"]) == 2 and quad.factor[-1] == 1                  # monic phi of degree 2
    assert M.galois_orbits(par)[2].verified is None                                    # no check asked for
    assert M.galois_orbits(par, check=[])[2].verified is None                          # nothing to check: not True


def test_double_root_and_added_variable(tmp_path):
    # a double root: msolve counts it twice (degree 3) and parametrises the radical (w of degree 2)
    par = solve(tmp_path, ["x^3 - x^2", "y - x - 3"], ["x", "y"]).parametrization()
    assert par.degree == 3 and par.n_points == 2
    orbits = M.galois_orbits(par, check=["x^3 - x^2", "y - x - 3"], variables=["x", "y"])
    assert sorted(o.coordinates["x"][0] for o in orbits) == [0, 1] and all(o.multiplicity == 1 for o in orbits)
    # no variable separates the 4 points of x^2 - 2, y^2 - 3: msolve adds A, and theta = -(x + y) (pinned)
    par = solve(tmp_path, ["x^2 - 2", "y^2 - 3"], ["x", "y"]).parametrization()
    assert par.added_variable and par.variables[-1] == "A" and par.input_variables == ("x", "y")
    orbits = M.galois_orbits(par, check=["x^2 - 2", "y^2 - 3"], variables=["x", "y"])
    assert len(orbits) == 4 and all(o.degree == 1 for o in orbits)                   # 2 and 3 are squares mod 65521
    lf = par.linear_form
    for o in orbits:
        theta = -o.factor[0] % P1
        rest = (lf[0] * o.coordinates["x"][0] + lf[1] * o.coordinates["y"][0]) % P1
        assert theta == -rest * pow(lf[2], -1, P1) % P1


def test_reordered_variables_empty_and_positive_dimensional(tmp_path):
    par = solve(tmp_path, ["x^2", "y - 1"], ["x", "y"]).parametrization()
    assert par.variables == ("y", "x")                                               # msolve reorders them
    (o,) = M.galois_orbits(par, check=[{(2, 0): 1}, {(0, 1): 1, (0, 0): -1}], variables=["x", "y"])
    assert o.coordinates == {"x": [0], "y": [1]} and par.degree == 2 and par.n_points == 1
    assert solve(tmp_path, ["x - 1", "x - 2", "y"], ["x", "y"]).parametrization() is None
    assert solve(tmp_path, ["x*y - 1"], ["x", "y"]).parametrization() is None
    with pytest.raises(ValueError, match="does not give"):
        M.galois_orbits(par, check=["z - 1"], variables=["z"])


def test_parametrization_over_Q(tmp_path):
    import sympy
    a = solve(tmp_path, ["x^2 + y - 3", "y^2 - 2*x - 1"], ["x", "y"], p=0)
    par = a.parametrization()
    num, den = par.coordinates()["x"]
    t = sympy.Symbol("t")
    P = lambda c: sum(sympy.Integer(ci) * t**i for i, ci in enumerate(c))
    w = P(par.eliminant)
    assert sympy.rem(sympy.expand(P(num) - P(den) * (t**2 - 1) / 2), w, t) == 0       # x = (y^2 - 1)/2 on w = 0
    with pytest.raises(ValueError):
        M.galois_orbits(par)


def test_truncated_parametrization_is_no_answer(tmp_path):
    full = "[0, [65521, 2, 4, ['x', 'y'],[0, 1],[1,[[4,[65510, 4, 65519, 0, 1]],[0,[1]],[[[2,[32761, 0, 32760]]]]]]]]:"
    exe = fake(tmp_path, "fake_trunc", "printf '%%s' \"%s\" > \"$out\"\n" % full[:70])
    run = run_text(tmp_path, "s.ms", SMALL, executable=exe, mode="solve")
    assert run.returncode == 0 and run.answer.status == M.NO_ANSWER
    with pytest.raises(M.NoAnswerError):
        run.answer.parametrization()
