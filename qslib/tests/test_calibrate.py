"""Tests of qslib.calibrate (the line check for guard weights) and of what a weighted input means.

  1. the rule (verdict) as a pure function;
  2. the check's run logic against a stub msolve (a script that burns a set CPU time per guard weight, prints a
     -v 2 log line and answers): the slack (a stopped variant is unfinished, never ranked), the pick, the verdicts, the
     warnings (a non-unit answer only under -l 44; INCONSISTENT answers under exact linear algebra), the grid's
     doubling, the command line (--write, --json, --print-cluster, exit status);
  3. live, on tiny systems with this machine's admitted msolve master build (skipped without one) and Singular as the
     independent engine: `[1]` unchanged under g = 4; vdim multiplied by the product of the weights at two primes;
     membership of a guard-free polynomial unchanged; Run.cpu_seconds; the check end to end.
"""
import hashlib
import json
import os
import shutil
import sys
import textwrap

import pytest

from qslib import calibrate as C
from qslib import msolve as M
from qslib import weights as W

P = 65521
MASTER = any(os.path.isfile(c) for c in M.master_candidates())
needs_master = pytest.mark.skipif(not MASTER, reason="no msolve master build for this machine")
needs_singular = pytest.mark.skipif(shutil.which("Singular") is None, reason="Singular is not installed")

# ---------------------------------------------------------------------------------------------------------------------
# 1. the rule
# ---------------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("cpu1,cpu4,mat1,mat4,code,send", [
    (None, None, None, None, "both", (1, 4)),        # the line did not finish: both forms
    (None, 10.0, None, 5, "weighted", (4,)),         # only g = 4 finished
    (10.0, None, 5, None, "plain", (1,)),            # only g = 1 finished
    (100.0, 130.0, 4e10, 1e10, "plain+twin", (1, 4)),   # g = 1 faster by 1.3x, g = 4's matrix 4x smaller
    (100.0, 130.0, 1e10, 9e9, "plain", (1,)),        # faster, matrix about the same: no twin
    (100.0, 130.0, None, None, "plain", (1,)),       # no matrix data: no twin
    (100.0, 120.0, 4e10, 1e10, "weighted", (4,)),    # exactly 1.2x: not MORE than 1.2x -> the default holds
    (100.0, 110.0, None, None, "weighted", (4,)),
    (100.0, 50.0, None, None, "weighted", (4,)),
])
def test_verdict_rule(cpu1, cpu4, mat1, mat4, code, send):
    v = C.verdict(cpu1, cpu4, mat1, mat4)
    assert (v.code, v.send) == (code, send)
    assert v.text.startswith({"both": "BOTH", "weighted": "WEIGHTED g = 4", "plain": "PLAIN g = 1",
                              "plain+twin": "PLAIN g = 1"}[code])


# ---------------------------------------------------------------------------------------------------------------------
# 2. the run logic against a stub msolve
# ---------------------------------------------------------------------------------------------------------------------

FAMILY = "x,y,zg,t,u\n65521\nx^2-t*y,\ny^2-u*x+t,\nzg*t*u-1\n"     # two parameters, one guard row


def stub(tmp_path, table):
    """A stand-in for msolve: reads the guard weight g of its input (the exponent of zg), burns table[g]['cpu']
    seconds of CPU, prints one F4 row (matrix table[g]['rows'] x 1000) and msolve's final line, answers [1] or a
    basis (table[g]['answer']).  -V / -h answer like a release build."""
    cfg = tmp_path / "stub.json"
    cfg.write_text(json.dumps({str(k): v for k, v in table.items()}))
    path = tmp_path / "msolve_stub"
    path.write_text(textwrap.dedent('''\
        #!%s
        import json, re, sys, time
        a = sys.argv[1:]
        if a[:1] == ["-V"]:
            print("0.11.0"); sys.exit(0)
        if a[:1] == ["-h"]:
            print("-V, --version   Prints msolve's version"); sys.exit(0)
        inp, out = a[a.index("-f") + 1], a[a.index("-o") + 1]
        m = re.search(r"zg(?:\\^(\\d+))?", open(inp).read().split("\\n", 2)[2])
        g = m.group(1) or "1"
        row = json.load(open("%s"))[g]
        end = time.process_time() + row["cpu"]
        while time.process_time() < end:
            pass
        print(" 20       2       9 %%8d x 1000        1.03%%%%        0 new       2 zero         0.11 | %%.2f       "
              %% (row["rows"], row["cpu"]))
        print("msolve overall time          1.00 sec (elapsed) / %%.2f sec (cpu)" %% row["cpu"], flush=True)
        head = ("#Reduced Groebner basis data\\n#---\\n#field characteristic: 65521\\n#variable order:       x, y\\n"
                "#monomial order:       graded reverse lexicographical\\n")
        body = ("#length of basis:      1 element\\n#---\\n[1]:\\n\\n" if row["answer"] == "unit" else
                "#length of basis:      2 elements sorted by increasing leading monomials\\n#---\\n"
                "[1*x^1+65520,\\n1*y^1+65520]:\\n\\n")
        open(out, "w").write(head + body)
        ''' % (sys.executable, cfg)))
    path.chmod(0o755)
    return str(path)


def settings(exe, **kw):
    base = dict(mode="g2", threads=1, timeout=20.0, cap_gb=None, slack=3.0, min_stop=0.3, executable=exe,
                require_pass=False)
    base.update(kw)
    return C.Settings(**base)


def family(tmp_path):
    (tmp_path / "fam.ms").write_text(FAMILY)
    return str(tmp_path / "fam.ms")


def test_check_weighted_wins_and_files(tmp_path):
    exe = stub(tmp_path, {1: dict(cpu=0.6, rows=4000, answer="unit"), 4: dict(cpu=0.2, rows=1000, answer="unit")})
    events = []
    cal = C.calibrate(family(tmp_path), ["t", "u"], settings=settings(exe), out_dir=tmp_path / "out",
                      progress=lambda k, x: events.append(k))
    assert [(v.line, v.scale, v.g, v.finished, v.status) for v in cal.variants] == [
        ("L0", 1, 1, True, "unit"), ("L0", 1, 4, True, "unit")]
    v1, v4 = cal.variants
    assert v1.cpu >= 0.5 and v4.cpu >= 0.15 and v1.largest == (4000, 1000, 20) and v4.matrix == 1000 * 1000
    assert cal.verdict.code == "weighted" and cal.pick == (1, 4) and cal.complete and not cal.warnings
    assert events[0] == "start" and events.count("variant") == 2 and "line" in events
    # the variant files are the line's Kummer forms: g = 4 has zg^4 in its guard row, g = 1 is the restriction itself
    line = W.restrict_to_line(M.parse_input(FAMILY), ["t", "u"], *W.random_lines(2, P, 104)[0])
    assert open(v1.file).read() == M.format_input(line.polys, P, line.variables, keep_unused=True)[0]
    assert "zg^4" in open(v4.file).read() and v4.sha256 == hashlib.sha256(open(v4.file, "rb").read()).hexdigest()
    rec = cal.to_json()
    assert rec["verdict"]["code"] == "weighted" and rec["scores"]["k1_g4"] == pytest.approx(v4.cpu)
    json.dumps(rec, default=str)


def test_check_slack_stops_a_slow_variant_which_is_never_ranked(tmp_path):
    exe = stub(tmp_path, {1: dict(cpu=0.2, rows=1000, answer="unit"), 4: dict(cpu=5.0, rows=10, answer="unit")})
    cal = C.calibrate(family(tmp_path), ["t", "u"], settings=settings(exe), out_dir=tmp_path / "o")
    v1, v4 = cal.variants
    assert v1.finished and not v4.finished and v4.status.startswith("unfinished: timeout")
    assert v4.stop == pytest.approx(max(0.3, 3 * v1.wall), abs=0.05) and v4.wall < 3.0
    assert cal.score(1, 4) is None and cal.pick == (1, 1) and cal.verdict.code == "plain"


def test_check_neither_finishes_and_temporary_directory(tmp_path):
    exe = stub(tmp_path, {1: dict(cpu=5.0, rows=1, answer="unit"), 4: dict(cpu=5.0, rows=1, answer="unit")})
    cal = C.calibrate(family(tmp_path), ["t", "u"], settings=settings(exe, timeout=0.4))
    assert not cal.complete and cal.verdict.code == "both" and cal.pick is None
    assert cal.out_dir is None and not os.path.exists(os.path.dirname(cal.variants[0].file))      # removed


def test_check_plain_with_twin_and_two_lines(tmp_path):
    exe = stub(tmp_path, {1: dict(cpu=0.2, rows=3000, answer="basis"), 4: dict(cpu=0.4, rows=1000, answer="basis")})
    cal = C.calibrate(family(tmp_path), ["t", "u"], lines=2, settings=settings(exe), out_dir=tmp_path / "o")
    assert [v.line for v in cal.variants] == ["L0", "L0", "L1", "L1"] and len(cal.lines) == 2
    assert cal.verdict.code == "plain+twin" and cal.verdict.send == (1, 4)
    assert not cal.warnings                                      # non-unit answers under exact linear algebra: fine


def test_check_warnings(tmp_path):
    exe = stub(tmp_path, {1: dict(cpu=0.1, rows=10, answer="basis"), 4: dict(cpu=0.1, rows=10, answer="unit")})
    cal = C.calibrate(family(tmp_path), ["t", "u"], settings=settings(exe), out_dir=tmp_path / "a")
    assert any(w.startswith("INCONSISTENT on L0") for w in cal.warnings)
    cal44 = C.calibrate(family(tmp_path), ["t", "u"], settings=settings(exe, linalg=44), out_dir=tmp_path / "b")
    assert [w for w in cal44.warnings if "not sound" in w] and not [w for w in cal44.warnings if "INCONSISTENT" in w]
    with pytest.raises(ValueError, match="no guard"):
        (tmp_path / "ng.ms").write_text("x,y,t,u\n65521\nx^2-t*y,\ny^2-u*x+t\n")
        C.calibrate(tmp_path / "ng.ms", ["t", "u"], settings=settings(exe))
    with pytest.raises(ValueError, match="non-zero constants"):
        C.calibrate(family(tmp_path), ["t", "u"], line_specs=[((0, 1), (0, 2))], settings=settings(exe))


def test_grid_doubles_the_heaviest_while_it_wins(tmp_path):
    cost = {1: 0.5, 2: 0.4, 4: 0.3, 8: 0.2, 16: 0.12, 32: 0.4}
    exe = stub(tmp_path, {g: dict(cpu=c, rows=100, answer="unit") for g, c in cost.items()})
    cal = C.calibrate(family(tmp_path), ["t", "u"], grid=True, scales=[1], settings=settings(exe, slack=0),
                      out_dir=tmp_path / "g")
    assert [v.g for v in cal.variants] == [1, 2, 4, 8, 16, 32] and cal.pick == (1, 16)
    assert cal.verdict.code == "weighted"


def test_command_line(tmp_path, capsys):
    exe = stub(tmp_path, {1: dict(cpu=0.3, rows=100, answer="unit"), 4: dict(cpu=0.1, rows=100, answer="unit")})
    fam = family(tmp_path)
    out = tmp_path / "cli"
    rc = C.main([fam, "--par", "t,u", "--threads", "1", "--min-stop", "0.3", "--cap", "0", "--out", str(out),
                 "--json", str(tmp_path / "c.json"), "--write", "--msolve", exe], _require_pass=False)
    text = capsys.readouterr().out
    assert rc == 0 and "VERDICT: WEIGHTED g = 4" in text
    info = W.reweight(fam, tmp_path / "ref_g4.ms", guard_weight=4)
    assert "sha256 %s" % info.sha256 in text and open(out / "fam_k1_g4.ms").read() == open(tmp_path / "ref_g4.ms").read()
    assert json.load(open(tmp_path / "c.json"))["verdict"]["code"] == "weighted"
    assert C.main([fam, "--par", "t,u", "--write"]) == 2                     # --write needs --out
    assert C.main([fam, "--par", "t,u", "--line", "1,2,3"]) == 2              # a line needs 2n numbers
    assert C.main([fam, "--par", "t,u", "--out", str(out), "--write", "pick4"]) == 2     # refused before any run
    exe2 = stub(tmp_path, {1: dict(cpu=5, rows=1, answer="unit"), 4: dict(cpu=5, rows=1, answer="unit")})
    assert C.main([fam, "--par", "t,u", "--timeout", "0.3", "--cap", "0", "--msolve", exe2], _require_pass=False) == 3
    capsys.readouterr()
    assert C.main([fam, "--par", "t,u", "--threads", "4", "--print-cluster", "--lane", "M105", "--mem", "64",
                   "--cores", "8", "--hours", "1.5", "--linalg", "2"]) == 0
    cmd = capsys.readouterr().out
    assert "mkdir -p ../out/M105/cal_fam" in cmd and "-c 8 --mem=64G -t 01:30:00" in cmd
    assert "shell_job.sbatch M105 'python -B -m qslib.calibrate" in cmd and "--threads 8 --cap 56" in cmd
    assert "--linalg 2" in cmd and "--threads 4" not in cmd and "--print-cluster" not in cmd
    assert "--timeout 2430" in cmd                                         # 45 % of 1.5 h, not the local 600 s
    capsys.readouterr()
    assert C.main([fam, "--par", "t,u", "--timeout", "900", "--print-cluster"]) == 0
    cmd = capsys.readouterr().out
    assert "--timeout 900" in cmd and cmd.count("--timeout") == 1           # an explicit limit is kept


# ---------------------------------------------------------------------------------------------------------------------
# 3. live: what a weighted input means (msolve master; Singular as the independent engine)
# ---------------------------------------------------------------------------------------------------------------------

def solve(tmp_path, name, polys, char, variables, **kw):
    info = M.write_input(tmp_path / name, polys, char, variables, **kw)
    run = M.run_msolve(info.path, timeout=60, mode="g2")
    assert run.answer.ok, run.summary()
    return run


@needs_master
def test_unit_unchanged_under_guard_weight(tmp_path):
    # x y = 0 and x = 1 force y = 0, which the guard y != 0 forbids: [1]; without the guard: not [1]
    for g in (1, 2, 4, 8):
        assert solve(tmp_path, "u%d.ms" % g, ["x*y", "x-1"], P, ["x", "y"], guards=["y"], guard_weight=g).answer.is_unit
    assert not solve(tmp_path, "free.ms", ["x*y", "x-1"], P, ["x", "y"]).answer.is_unit


@needs_master
@pytest.mark.parametrize("p", [65521, 65519])
def test_vdim_multiplied_by_the_product_of_the_weights(tmp_path, p):
    gens = ["x^2-3", "y^2-x-5"]                          # four points; the guard x + y + 7 is non-zero at all four
    base = solve(tmp_path, "b.ms", gens, p, ["x", "y"], guards=["x+y+7"]).answer.vdim()
    assert base == 4
    g4 = solve(tmp_path, "g4.ms", gens, p, ["x", "y"], guards=["x+y+7"], guard_weight=4).answer.vdim()
    assert g4 == 4 * base
    W.reweight(tmp_path / "g4.ms", tmp_path / "g4x2.ms", {"x": 2})          # the unknown x too: 4 * 2 * 4
    run = M.run_msolve(tmp_path / "g4x2.ms", timeout=60, mode="g2")
    assert run.answer.vdim() == 8 * base


@needs_master
@needs_singular
def test_membership_of_a_guard_free_polynomial_unchanged(tmp_path):
    from qslib import singular as S
    # x y = 0 and y^2 = y with y != 0: the contraction to K[x, y] is (x, y - 1); x is in it only through the guard
    M.write_input(tmp_path / "p.ms", ["x*y", "y^2-y"], P, ["x", "y"], guards=["y"])
    W.reweight(tmp_path / "p.ms", tmp_path / "w.ms", guard_weight=4)
    for f, member in (("x", True), ("y-1", True), ("x^2+y-1", True), ("y", False), ("x-1", False)):
        got = []
        for name in ("p.ms", "w.ms"):
            ring, ideal = S.from_msolve_input(tmp_path / name)
            run = S.run(ring + "\n" + ideal + "\nideal J = std(I);\n" + S.emit("r", "reduce(%s, J) == 0" % f),
                        timeout=60)
            assert run.ok, run.reason
            got.append(run.values["r"].strip() == "1")
        assert got == [member, member], (f, got)
    # and msolve's [1] for the Rabinowitsch test of a non-member's complement agrees: x - 1 != 0 is consistent
    assert not solve(tmp_path, "t.ms", ["x*y", "y^2-y"], P, ["x", "y"], guards=["y"], target="x-1",
                     guard_weight=4).answer.is_unit


@needs_master
def test_run_records_cpu_seconds(tmp_path):
    run = solve(tmp_path, "c.ms", ["x^2-3", "y^2-x-5"], P, ["x", "y"])
    assert run.cpu_seconds is not None and 0 <= run.cpu_seconds < 60


@needs_master
def test_check_end_to_end_on_a_tiny_family(tmp_path, capsys):
    import sympy
    x, y, z, t, u = sympy.symbols("x y z t u")
    gens = [x**3 - t * y * z + u, y**2 - u * x - t, z**2 - x * y + t * u - 1]
    info = M.write_input(tmp_path / "fam.ms", gens, P, ["x", "y", "z", "t", "u"], guards=[t * u * (t + u)])
    rc = C.main([info.path, "--par", "t,u", "--threads", "1", "--timeout", "60", "--out", str(tmp_path / "o"),
                 "--write", "4"])
    out = capsys.readouterr().out
    assert rc == 0 and "VERDICT:" in out and out.count(" BASIS ") + out.count(" UNIT ") == 2
    ref = W.reweight(info.path, tmp_path / "ref.ms", guard_weight=4)
    assert "sha256 %s" % ref.sha256 in out
