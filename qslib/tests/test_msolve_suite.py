"""The master suite (qslib/msolve_suite.py) and the build policy of qslib.msolve (the machine's master build, run only
with a pass of the suite; 0.11.0 only when named explicitly).

  1. canonical forms and profiles (no msolve);
  2. the policy: which binary runs, the registry, fingerprints (stand-ins; the real builds where installed);
  3. the suite itself on this machine's builds (the referee's rerun: `python -m qslib.msolve suite`);
  4. the registry file of the repository: every line well-formed, no home paths.
"""
import json
import os
import re
import shutil
import subprocess
import sys

import pytest

from qslib import msolve as M
from qslib import msolve_suite as Q

REF = Q.reference_executable()
MASTERS = [c for c in M.master_candidates() if os.path.isfile(c)]


# ---------------------------------------------------------------------------------------------------------------------
# 1. canonical forms
# ---------------------------------------------------------------------------------------------------------------------

def test_canonical_basis_is_invariant_under_scaling_and_order():
    v = ("x", "y")
    a = Q.basis_key(["1*x^2+3*y^1+7", "2*y^2+65519"], v, 65521)
    b = Q.basis_key(["65520*y^2+1", "5*x^2+15*y+35"], v, 65521)         # -1/2 and 5 times, other order
    assert a == b and a != "unit"
    assert Q.basis_key(["1*x^2+3*y^1+8", "2*y^2+65519"], v, 65521) != a  # one coefficient off
    assert Q.basis_key(["1*x^2+3*y^1+7"], v, 65521) != a                  # an element missing
    assert Q.basis_key(["1*x^2+3*y^1+7", "2*y^2+65519"], v, 32003) != a  # another prime
    assert Q.basis_key(["1"], v, 65521) == "unit"
    assert Q.basis_key(["2/3*x-1", "y"], v, 0) == Q.basis_key(["-4*x+6", "-y"], v, 0)
    assert Q.basis_key(["2/3*x-1", "y"], v, 0) != Q.basis_key(["2/3*x+1", "y"], v, 0)


def test_leading_key_and_vanishing():
    v = ("x", "y")
    assert Q.leading_key(["y^1", "x^2"], v, 65521) == Q.leading_key(["x^2", "y"], v, 65521)
    assert Q.leading_key(["y^1", "x^3"], v, 65521) != Q.leading_key(["x^2", "y"], v, 65521)
    assert Q.vanishes(["1*x^2+65517", "1*y+65519"], v, 65521, [2, 2])
    assert not Q.vanishes(["1*x^2+65517", "1*y+65519"], v, 65521, [2, 3])
    assert Q.vanishes(["3*x-1", "y^2-1/4"], v, 0, [Q.Fraction(1, 3), Q.Fraction(-1, 2)])
    assert Q.drl_lead({(2, 0): 1, (0, 3): 1, (1, 1): 1}) == (0, 3)


def test_profiles():
    assert Q.parse_profile("g2") == dict(mode="g2", elim=0, param=0, linalg=None, max_pairs=0, threads=1, repeat=1)
    p = Q.parse_profile("g2-m300-t4-x2")
    assert (p["max_pairs"], p["threads"], p["repeat"]) == (300, 4, 2)
    assert Q.parse_profile("e3")["elim"] == 3 and Q.parse_profile("P1") ["param"] == 1
    assert Q.parse_profile("g1-m300-l44")["linalg"] == 44
    for bad in ("g3", "g2-l42", "e", "g2-q1"):
        with pytest.raises(ValueError):
            Q.parse_profile(bad)


def test_manifest_inputs_are_pinned(tmp_path):
    cases = Q.load_cases()
    assert len(cases) >= 40 and len({c.name for c in cases}) == len(cases)
    families = {c.family for c in cases}
    assert {"planted point", "planted points", "unit", "Bezout", "positive dim.", "fat point", "over Q"} <= families
    assert any(f.startswith("pipeline") for f in families)
    # every case: a strict input, profiles that parse, a known answer for each Groebner-basis profile
    for c in cases:
        assert M.lint_file(c.path).ok, c.name
        for p in c.profiles:
            prof = Q.parse_profile(p)
            if prof["mode"] == "g2" and not prof["elim"] and "g2" not in c.known:
                assert "vdim" in c.known or "status" in c.known, c.name
    non_units = [c for c in cases if c.known.get("status") == "basis"]
    assert len(non_units) > 2 * len([c for c in cases if c.known.get("status") == "unit"])   # non-units first
    total = sum(os.path.getsize(c.path) for c in cases)
    assert total < 1_000_000
    # an altered or missing input is refused
    d = tmp_path / "data"
    shutil.copytree(Q.DATA_DIR, d)
    victim = d / cases[0].file
    victim.write_text(victim.read_text().replace("65521", "65519", 1) if "65521" in victim.read_text()
                      else victim.read_text() + "\n")
    with pytest.raises(ValueError, match="pinned"):
        Q.load_cases(str(d))
    victim.unlink()
    with pytest.raises(ValueError, match="missing"):
        Q.load_cases(str(d))


# ---------------------------------------------------------------------------------------------------------------------
# 2. the policy: which msolve runs
# ---------------------------------------------------------------------------------------------------------------------

def stub(path, version="0.11.0", dev=True):
    """A stand-in msolve: answers -V and -h like master (dev) or the release, writes [1] for everything else."""
    path.parent.mkdir(parents=True, exist_ok=True)
    help_line = "    --elim-drl   EDRL  With option -e: ..." if dev else "-V, --version   Prints msolve's version"
    path.write_text('#!/bin/bash\n[ "$1" = "-V" ] && { echo %s; exit 0; }\n[ "$1" = "-h" ] && { echo "%s"; exit 0; }\n'
                    'out=""; while [ $# -gt 0 ]; do [ "$1" = "-o" ] && out=$2; shift; done\n'
                    'printf "#Reduced Groebner basis data\\n#---\\n#field characteristic: 65521\\n#variable order: x\\n'
                    '#monomial order: graded reverse lexicographical\\n#length of basis: 1 element\\n#---\\n[1]:\\n"'
                    ' > "$out"\n' % (version, help_line))
    path.chmod(0o755)
    return str(path)


def test_default_build_needs_a_pass(tmp_path, monkeypatch):
    monkeypatch.setenv(M.PREFIX_ENV, str(tmp_path / "opt"))
    monkeypatch.setattr(M, "REGISTRY", str(tmp_path / "none.jsonl"))
    monkeypatch.delenv(M.REGISTRY_ENV, raising=False)
    assert M.master_candidates() == [str(tmp_path / "opt" / ("msolve-master-%s" % b) / "bin" / "msolve")
                                     for b in (M.cpu_type(), "ws")]
    with pytest.raises(M.BuildError, match="no msolve master build for this machine"):
        M.default_executable()
    exe = stub(tmp_path / "opt" / "msolve-master-ws" / "bin" / "msolve")
    with pytest.raises(M.BuildError, match="has no pass of the master suite") as e:
        M.default_executable()
    assert "python -m qslib.msolve suite --test" in str(e.value)
    (tmp_path / "x.ms").write_text("x\n65521\nx-1\n")
    with pytest.raises(M.BuildError):
        M.run_msolve(tmp_path / "x.ms", timeout=5)                      # the default run refuses as well
    reg = tmp_path / "reg.jsonl"
    ident = M.build_identity(exe)
    assert ident["libs"] == {} and len(ident["fingerprint"]) == 64       # a script: no shared libraries
    reg.write_text(json.dumps({"result": "FAIL", "fingerprint": ident["fingerprint"]}) + "\nnot json\n")
    monkeypatch.setenv(M.REGISTRY_ENV, str(reg))
    with pytest.raises(M.BuildError):                                    # a FAIL line admits nothing
        M.default_executable()
    with open(reg, "a") as fh:
        fh.write(json.dumps({"result": "PASS", "fingerprint": ident["fingerprint"]}) + "\n")
    assert M.default_executable() == os.path.realpath(exe)
    run = M.run_msolve(tmp_path / "x.ms", timeout=5)
    assert run.answer.is_unit and run.executable_path == os.path.realpath(exe) and run.version == "0.11.0+dev"
    # the binary changes: its pass no longer holds
    with open(exe, "a") as fh:
        fh.write("# rebuilt\n")
    with pytest.raises(M.BuildError, match="has no pass"):
        M.default_executable()


def test_explicit_binaries(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "REGISTRY", str(tmp_path / "none.jsonl"))
    monkeypatch.delenv(M.REGISTRY_ENV, raising=False)
    release = stub(tmp_path / "rel" / "msolve", dev=False)
    dev = stub(tmp_path / "dev" / "msolve")
    other = stub(tmp_path / "other" / "msolve", version="0.12.0", dev=False)
    assert M.admit(release) == os.path.realpath(release)                # the 0.11.0 release: named explicitly
    for exe in (dev, other):
        with pytest.raises(M.BuildError, match="not the 0.11.0 release and has no pass"):
            M.admit(exe)
    with pytest.raises(M.BuildError, match="not found"):
        M.admit(str(tmp_path / "nothing"))
    (tmp_path / "x.ms").write_text("x\n65521\nx-1\n")
    with pytest.raises(M.BuildError):
        M.run_msolve(tmp_path / "x.ms", timeout=5, executable=dev)
    assert M.run_msolve(tmp_path / "x.ms", timeout=5, executable=dev, require_pass=False).answer.is_unit


@pytest.mark.skipif(not MASTERS or not os.path.exists("/lib64/libneogb.so.4"),
                    reason="needs a master build and a system libneogb (the workstation)")
def test_a_swapped_library_changes_the_fingerprint(tmp_path, monkeypatch):
    """The 0.11.0 package and master both ship libneogb.so.4 (the F4 code): with LD_LIBRARY_PATH the loader would run
    master's binary on 0.11.0's library.  The fingerprint sees it, so such a run is not admitted."""
    exe = os.path.realpath(MASTERS[0])
    ident = M.build_identity(exe)
    assert any(k.startswith("libneogb") for k in ident["libs"])
    swap = tmp_path / "lib"
    swap.mkdir()
    (swap / "libneogb.so.4").symlink_to("/lib64/libneogb.so.4")
    monkeypatch.setenv("LD_LIBRARY_PATH", str(swap))
    other = M.build_identity(exe)
    assert other["sha256"] == ident["sha256"] and other["fingerprint"] != ident["fingerprint"]
    if M.suite_pass(exe) is None:
        return
    monkeypatch.delenv("LD_LIBRARY_PATH")
    assert M.suite_pass(exe) is not None
    monkeypatch.setenv("LD_LIBRARY_PATH", str(swap))
    assert M.suite_pass(exe) is None
    with pytest.raises(M.BuildError):
        M.admit(exe)


# ---------------------------------------------------------------------------------------------------------------------
# 3. the suite on this machine's builds
# ---------------------------------------------------------------------------------------------------------------------

@pytest.mark.skipif(REF is None or not MASTERS, reason="needs msolve 0.11.0 and a master build")
def test_the_suite_passes_on_this_machine(tmp_path):
    """The whole suite (both builds, every case and profile, the parser pins), as `python -m qslib.msolve suite`."""
    log = tmp_path / "suite.jsonl"
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "suite", "--log", str(log), "--mem-mb", "1000"],
                       capture_output=True,
                       text=True, timeout=1200)
    assert r.returncode == 0, r.stdout[-3000:] + r.stderr[-2000:]
    assert "RESULT: PASS" in r.stdout and "PASS-RECORD " in r.stdout
    rec = json.loads(r.stdout.split("PASS-RECORD ", 1)[1].split("\n")[0])
    assert rec["fingerprint"] == M.build_identity(MASTERS[0])["fingerprint"] and rec["result"] == "PASS"
    runs = [json.loads(ln) for ln in log.read_text().splitlines()]
    assert len(runs) > 100 and {r["role"] for r in runs} == {"ref", "test"}


@pytest.mark.skipif(REF is None or not MASTERS, reason="needs msolve 0.11.0 and a master build")
def test_the_suite_fails_on_a_wrong_build(tmp_path):
    """Fault injection: a 'master' that answers [1] (no solution) on one planted point and is right elsewhere.  The
    suite must fail, name the case, and print no pass record."""
    real = os.path.realpath(MASTERS[0])
    bad = tmp_path / "msolve"
    bad.write_text(
        '#!/bin/bash\ncase "$*" in *pt1_n4d3_65521*) ;; *) exec %s "$@" ;; esac\n'
        'out=""; g=""; args=("$@")\n'
        'for ((i=0;i<${#args[@]};i++)); do [ "${args[$i]}" = "-o" ] && out=${args[$((i+1))]}; '
        '[ "${args[$i]}" = "-g" ] && g=1; done\n'
        '%s "$@" || exit $?\n'
        'if [ -n "$g" ]; then printf "#Reduced Groebner basis data\\n#---\\n#field characteristic: 65521\\n'
        '#variable order: x0, x1, x2, x3\\n#monomial order: graded reverse lexicographical\\n'
        '#length of basis: 1 element\\n#---\\n[1]:\\n" > "$out"; else printf "[-1]:\\n" > "$out"; fi\n'
        % (real, real))
    bad.chmod(0o755)
    r = subprocess.run([sys.executable, "-m", "qslib.msolve", "suite", "--test", str(bad), "--cases",
                        "^pt1_n4d3_65521$", "--no-pitfalls"], capture_output=True, text=True, timeout=600)
    assert r.returncode == 1 and "RESULT: FAIL" in r.stdout, r.stdout[-2000:] + r.stderr[-1000:]
    assert re.search(r"FAIL pt1_n4d3_65521 \[g2\] basis = known", r.stdout), r.stdout[-2000:]
    assert re.search(r"FAIL pt1_n4d3_65521 \[P1\] dimension = 0", r.stdout), r.stdout[-2000:]
    assert "PASS-RECORD" not in r.stdout


# ---------------------------------------------------------------------------------------------------------------------
# 4. the registry of the repository
# ---------------------------------------------------------------------------------------------------------------------

def test_registry_lines_are_well_formed():
    if not os.path.exists(M.REGISTRY):
        pytest.skip("no registry yet")
    with open(M.REGISTRY, encoding="utf-8") as fh:
        text = fh.read()
    assert "/home/" not in text and "@" not in text                      # no home paths, no e-mail addresses
    for ln in text.splitlines():
        rec = json.loads(ln)
        assert rec["result"] == "PASS" and re.fullmatch(r"[0-9a-f]{64}", rec["fingerprint"])
        for key in ("sha256", "libs", "path", "build", "commit", "cpu", "date", "suite", "cases", "ref"):
            assert key in rec, key
        assert rec["path"].startswith("~") or rec["path"].startswith("/usr")
