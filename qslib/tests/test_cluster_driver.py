"""Local tests of the generic cluster driver qslib/cluster/gen_solve.sh on tiny inputs (a few seconds).

The driver is run as on the cluster: from another working directory, WITHOUT PYTHONPATH (it must find qslib from its
own location).  It runs the build qslib.msolve admits (this machine's master build with a pass of the master suite);
a stand-in given with -M and registered in a temporary registry ($QSLIB_MSOLVE_REGISTRY) makes chosen targets spin
or crash."""
import os
import re
import subprocess
import sys

import pytest

import qslib
from qslib import msolve as M

DRIVER = os.path.join(os.path.dirname(os.path.abspath(qslib.__file__)), "cluster", "gen_solve.sh")
def _default():
    try:
        return M.default_executable()
    except M.BuildError:
        return None


DEFAULT = _default()
pytestmark = pytest.mark.skipif(DEFAULT is None, reason="no admitted msolve build on this machine")

BASIS = "x,y\n65521\n1*x^2+65517,\n1*y+65519\n"          # x^2 = 4, y = 2
UNIT = "x,y\n65521\n1*x+65520,\n1*x+65519,\n1*y\n"       # x = 1 and x = 2


def drive(tmp_path, *args, path_prefix=None, home=None, registry=None, prefix=None, extra_env=None):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "SLURM_JOB_ID", "SLURM_CPUS_PER_TASK",
                                                            M.REGISTRY_ENV, M.PREFIX_ENV, "OMP_WAIT_POLICY")}
    env.update(extra_env or {})
    env["PYTHON"] = sys.executable
    if path_prefix:
        env["PATH"] = str(path_prefix) + os.pathsep + env["PATH"]
    if home:
        env["HOME"] = str(home)
    if registry:
        env[M.REGISTRY_ENV] = str(registry)
    if prefix:
        env[M.PREFIX_ENV] = str(prefix)
    r = subprocess.run(["bash", DRIVER, *args], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def register(tmp_path, *exes):
    """A temporary registry that admits these stand-ins (their fingerprints with result PASS)."""
    path = tmp_path / "passes.jsonl"
    path.write_text("".join(M.json_dumps({"result": "PASS", "fingerprint": M.build_identity(str(e))["fingerprint"]})
                            + "\n" for e in exes))
    return path


def write(tmp_path, **files):
    for name, text in files.items():
        (tmp_path / (name + ".ms")).write_text(text)


def test_all_targets_answered(tmp_path):
    gen = "printf 'x,y\\n65521\\n1*x^2+65517,\\n1*y+65519\\n' > a.ms; printf 'x,y\\n65521\\n1*x+65520,\\n1*x+65519,\\n1*y\\n' > b.ms"
    rc, out = drive(tmp_path, "-g", gen, "-t", "20", "-j", "2", "-m", "100", "-G", "g2", "-o", "answers", "--", "a.ms", "b.ms")
    assert rc == 0, out
    assert "generator rc=0" in out and "targets without answer: 0 of 2" in out
    assert "a.ms: BASIS (2 elements, mode g2)" in out and "b.ms: UNIT (1 elements, mode g2)" in out
    assert out.count("   rc=0 seconds=") == 2 and out.count("maxrss_kb=") == 2 and "omp_num_threads=2" in out
    assert "sha256 " in out and "lint OK" in out and "-m 100" in out and "head: [1*y^1+65519, 1*x^2+65517]:" in out
    assert M.read_answer(tmp_path / "answers" / "a.ms.answer", "g2").vdim() == 2
    assert M.read_answer(tmp_path / "answers" / "b.ms.answer", "g2").is_unit
    assert (tmp_path / "answers" / "a.ms.log").exists()


def test_default_mode_is_leading_ideal_and_answers_sit_next_to_targets(tmp_path):
    write(tmp_path, a=BASIS)
    rc, out = drive(tmp_path, "-t", "20", "--", "a.ms")
    assert rc == 0 and "a.ms: BASIS (2 elements, mode g1)" in out
    assert M.read_answer(tmp_path / "a.ms.answer", "g1").leading_monomials() == ("y^1", "x^2")


def test_timeout_crash_and_missing_target_give_exit_status_1(tmp_path):
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "msolve").write_text(
        "#!/bin/bash\ncase \"$*\" in\n  *spin.ms*) while :; do :; done ;;\n  *crash.ms*) kill -SEGV $$ ;;\n"
        "  *) exec %s \"$@\" ;;\nesac\n" % DEFAULT)
    (bindir / "msolve").chmod(0o755)
    write(tmp_path, good=BASIS, spin=BASIS, crash=BASIS, unit=UNIT)
    rc, out = drive(tmp_path, "-t", "1", "-G", "g2", "-M", str(bindir / "msolve"), "--", "good.ms", "spin.ms",
                    "crash.ms", "nowhere.ms", "unit.ms", registry=register(tmp_path, bindir / "msolve"))
    assert rc == 1, out
    assert "good.ms: BASIS" in out and "unit.ms: UNIT" in out                      # the others are still solved
    assert "spin.ms: NO ANSWER (timeout after 1 s (killed))" in out
    assert "crash.ms: NO ANSWER (killed by signal 11 (SIGSEGV))" in out
    assert "nowhere.ms: NO ANSWER (missing)" in out
    assert "targets without answer: 3 of 5" in out and "timed_out=1" in out and "rc=-11" in out


def test_generator_failure_stops_before_solving(tmp_path):
    write(tmp_path, a=BASIS)
    rc, out = drive(tmp_path, "-g", "echo broken generator; exit 3", "-t", "20", "--", "a.ms")
    assert rc == 2 and "GENERATOR FAILED" in out and "generator rc=3" in out and "== target" not in out
    assert not (tmp_path / "a.ms.answer").exists()


def test_stale_target_is_not_solved(tmp_path):
    write(tmp_path, old=UNIT)                                   # left over from an earlier run
    gen = "printf 'x,y\\n65521\\n1*x^2+65517,\\n1*y+65519\\n' > new.ms"
    rc, out = drive(tmp_path, "-g", gen, "-t", "20", "--", "new.ms", "old.ms")
    assert rc == 1 and "old.ms: NO ANSWER (stale)" in out and "new.ms: BASIS" in out
    assert not (tmp_path / "old.ms.answer").exists()
    rc, out = drive(tmp_path, "-g", gen, "-S", "-t", "20", "--", "new.ms", "old.ms")
    assert rc == 0 and "old.ms: UNIT" in out


def test_rejected_and_empty_inputs_are_no_answers(tmp_path):
    write(tmp_path, misread="x,z\n65521\nz*16*x-1,\nx-3\n", empty="x,y\n65521\n", good=BASIS)
    rc, out = drive(tmp_path, "-t", "20", "--", "misread.ms", "empty.ms", "good.ms")
    assert rc == 1 and "targets without answer: 2 of 3" in out
    assert "misread.ms: NO ANSWER (input rejected by the linter: ERROR: coefficient-not-first x1)" in out
    assert "empty.ms: NO ANSWER (input rejected by the linter: ERROR: no-polynomials x1)" in out
    assert "cmd: (not run)" in out
    # without the linter msolve is run: the empty list still gives no answer (exit status 0, no output)
    rc, out = drive(tmp_path, "-n", "-t", "20", "--", "empty.ms")
    assert rc == 1 and "rc=0 " in out and "empty.ms: NO ANSWER" in out


def test_usage_errors(tmp_path):
    assert drive(tmp_path, "-t", "20")[0] == 64                 # no targets
    assert drive(tmp_path, "-G", "g3", "--", "a.ms")[0] == 64
    assert drive(tmp_path, "-t", "soon", "--", "a.ms")[0] == 64
    rc, out = drive(tmp_path, "-h")
    assert rc == 64 and "gen_solve.sh [options] -- TARGET.ms" in out


# the header pattern of swarm/ORCH/cluster_out.py (RE_GS_HOST): the header must keep matching it
RE_GS_HOST = re.compile(r"^gen_solve: host (\S+) job (\S+) start (\S+) msolve (.*)$")


def test_header_names_the_build_and_the_binary(tmp_path):
    """msolve master answers -V with 0.11.0 (M84): the header names the build as msolve_version does, and the binary
    with $HOME written as ~ (no home paths in logs that go into git)."""
    write(tmp_path, a=BASIS)
    rc, out = drive(tmp_path, "-t", "20", "--", "a.ms")
    m = RE_GS_HOST.match(out.split("\n")[0])
    assert rc == 0 and m and m.group(4) == "0.11.0+dev %s" % M.display_path(DEFAULT)     # the master build
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "msolve").write_text(
        '#!/bin/bash\n[ "$1" = "-V" ] && { echo 0.11.0; exit 0; }\n'
        '[ "$1" = "-h" ] && { echo "    --elim-drl   EDRL  With option -e: ..."; exit 0; }\nexec %s "$@"\n'
        % DEFAULT)
    (bindir / "msolve").chmod(0o755)
    reg = register(tmp_path, bindir / "msolve")
    rc, out = drive(tmp_path, "-t", "20", "-M", str(bindir / "msolve"), "--", "a.ms", home=tmp_path, registry=reg)
    m = RE_GS_HOST.match(out.split("\n")[0])
    assert rc == 0 and m and m.group(4) == "0.11.0+dev ~/bin/msolve", out[:300]
    assert "   msolve: 0.11.0+dev ~/bin/msolve" in out and "a.ms: BASIS" in out


def test_no_admitted_build_stops_before_the_generator(tmp_path):
    """No master build for this machine (an empty prefix), or a stand-in without a pass: exit 1, nothing generated,
    the reason printed; an msolve first on PATH is not used."""
    write(tmp_path, a=BASIS)
    gen = "touch generated"
    rc, out = drive(tmp_path, "-g", gen, "-t", "20", "--", "a.ms", prefix=tmp_path / "empty")
    assert rc == 1 and "NO MSOLVE MAY RUN: no msolve master build for this machine" in out
    assert "targets without answer: 1 of 1" in out and not (tmp_path / "generated").exists()
    stub = tmp_path / "stub"
    stub.write_text('#!/bin/bash\nexec %s "$@"\n' % DEFAULT)
    stub.chmod(0o755)
    rc, out = drive(tmp_path, "-t", "20", "-M", str(stub), "--", "a.ms")
    assert rc == 1 and "NO MSOLVE MAY RUN: msolve" in out and "has no pass of the master suite" in out


def test_omp_wait_policy_reaches_msolve(tmp_path):
    """OMP_WAIT_POLICY is PASSIVE for msolve unless the caller set it (M88/W11H3T: master's idle OpenMP threads spin
    otherwise, 12x slower at 16 threads on an AMD v3 node); the header and the run line name it."""
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "msolve").write_text('#!/bin/bash\necho "$OMP_WAIT_POLICY" >> "%s"\nexec %s "$@"\n'
                                   % (tmp_path / "policy.txt", DEFAULT))
    (bindir / "msolve").chmod(0o755)
    reg = register(tmp_path, bindir / "msolve")
    write(tmp_path, a=BASIS)
    rc, out = drive(tmp_path, "-t", "20", "-M", str(bindir / "msolve"), "--", "a.ms", registry=reg)
    assert rc == 0 and "(OMP_WAIT_POLICY PASSIVE)" in out and "omp_wait_policy=PASSIVE" in out
    assert (tmp_path / "policy.txt").read_text().split()[-1] == "PASSIVE"
    rc, out = drive(tmp_path, "-t", "20", "-M", str(bindir / "msolve"), "--", "a.ms", registry=reg,
                    extra_env={"OMP_WAIT_POLICY": "ACTIVE"})
    assert rc == 0 and "omp_wait_policy=ACTIVE" in out and (tmp_path / "policy.txt").read_text().split()[-1] == "ACTIVE"
