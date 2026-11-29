"""Regression suite of the reference engines (qslib.engines): known results of rounds 3-8, each reproduced through
the library copy and, where a second engine exists, through that engine as well.

| Known result (source) | Reference engine | Cross-check |
|---|---|---|
| (AX)(i), vacuum, stage 9, mod 65521: degree 536 at (h0, g0, s0) = (4, -9/4, -3/2), 535 at (1, 6, 1) (M31 theorem.md Sec. 5); stage 10 at (1, 6, 1): unit ideal | axis / pcross / pline (M35) | swarm/M31/qexp.py + slices.passes, imported from the lane |
| (AX_p)(ii-b), pressure, stage 9: s1, nr3, ni3 in the radical at (h0, g0, p0, l0) = (1, 6, 1/2, -1/3); none on the line 16 hh + g0 = 0 at (1, -16, 0, 0) (M35 result.md) | axis | - |
| (AX)(ii-b), vacuum, g0 = 6, h0 SYMBOLIC, stage 9: the three targets in the radical off h0 (16 h0 + g0) = 0 (M27 / M31) | axis with parameter pivots | numeric slices of the same engine (stage 8) |
| the engine's conditions are the Cartesian residuals of the one-system (K38 of the old knowledge base, commit 1c3e235) | pline, pcross | the referee's swarm/M35/review_checks/cart8.py, run unchanged against the copy |
| M36's certified real stage-9 jet solves the 765 jet equations (M36 cert9.py) | jetsys | - |
| X3's and X12's certified centres solve the stage-9 equations; q10 maxima 2244.73059 and 3.3557e-6 (X13, M38) | jetsys | swarm/M16/vj.py, imported from the lane |

Flint-heavy checks run in separate processes (tests/engine_checks.py): python-flint keeps its contexts for the life
of a process.  Everything is modulo one prime or numerical: these are regressions of the engines, not proofs."""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from fractions import Fraction

import numpy as np
import pytest

import qslib
from qslib import msolve as M
from qslib.engines.jetsys import JetSys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG_PARENT = os.path.dirname(os.path.dirname(os.path.abspath(qslib.__file__)))
DATA = os.path.join(HERE, "data")
needs_msolve = pytest.mark.skipif(shutil.which("msolve") is None, reason="msolve is not installed")


def repo_root():
    """The repository root (the directory that holds the lane directories); the test is skipped without them."""
    d = HERE
    while not os.path.exists(os.path.join(d, "swarm", "M31", "qexp.py")):
        up = os.path.dirname(d)
        if up == d:
            pytest.skip("the lane directories (swarm/M31, swarm/M35, swarm/M16) are not available for the second engine")
        d = up
    return d


def check(*args, timeout=600):
    """Run one subcommand of tests/engine_checks.py in a fresh process; return (its RESULT fields, whole output)."""
    env = dict(os.environ, PYTHONPATH=PKG_PARENT, PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, os.path.join(HERE, "engine_checks.py"), *[str(a) for a in args]],
                       env=env, capture_output=True, text=True, timeout=timeout)
    assert r.returncode == 0, (r.stdout[-600:], r.stderr[-1200:])
    line = [ln for ln in r.stdout.split("\n") if ln.startswith("RESULT ")][-1]
    return dict(kv.split("=", 1) for kv in line.split()[1:] if "=" in kv), r.stdout


# ---------------------------------------------------------------------------------------------------------------------
# axis-type point: M35's engine in the library, M31's engine from its lane
# ---------------------------------------------------------------------------------------------------------------------

@needs_msolve
@pytest.mark.parametrize("h0,g0,s0,deg", [("4", "-9/4", "-3/2", 536), ("1", "6", "1", 535)])
def test_ax_i_stage9_degree_by_two_engines(tmp_path, h0, g0, s0, deg):
    ref, _ = check("ax_i_reference", h0, g0, s0, tmp_path)
    assert ref["status"] == "basis" and int(ref["vdim"]) == deg and ref["raw"] == "19"
    repo_root()                                            # the second engine lives in its lane
    cross, _ = check("ax_i_crosscheck", h0, g0, s0, tmp_path)
    assert cross["status"] == "basis" and int(cross["vdim"]) == deg
    assert ref["variables"] != cross["variables"]          # the two engines even use different unknowns


@needs_msolve
def test_ax_i_stage10_unit_ideal_by_two_engines(tmp_path):
    """(AX)(i) on the slice (1, 6, 1): at stage 10 the ideal is the unit ideal mod 65521 (28 raw conditions)."""
    ref, _ = check("ax_i_reference", "1", "6", "1", tmp_path, 10)
    assert ref["status"] == "unit" and ref["vdim"] == "0" and ref["raw"] == "28"
    repo_root()
    cross, _ = check("ax_i_crosscheck", "1", "6", "1", tmp_path, 10)
    assert cross["status"] == "unit"


@needs_msolve
def test_axp_iib_stage9_pressure_slices(tmp_path):
    generic, _ = check("axp_iib", "1", "6", "1/2", "-1/3", tmp_path)
    assert (generic["base"], generic["s1"], generic["nr3"], generic["ni3"]) == ("basis", "unit", "unit", "unit")
    on_line, _ = check("axp_iib", "1", "-16", "0", "0", tmp_path)                 # 16 hh + g0 = 0: stage 9 is not enough
    assert (on_line["base"], on_line["s1"], on_line["nr3"], on_line["ni3"]) == ("basis", "basis", "basis", "basis")


def test_cartesian_check_of_the_library_copy():
    repo_root()
    res, out = check("cartesian", 1, 8)
    assert "LEVEL-8 CARTESIAN CHECK (seed 1): ALL OK" in out and "FAIL" not in out
    assert res["engine"] == "qslib.engines.pline"


def gb(path, **kw):
    run = M.run_msolve(path, timeout=300, threads=2, **kw)
    assert run.answer.ok, run.answer.reason
    return run.answer


@needs_msolve
def test_axis_small_stages_in_process(tmp_path):
    """Stage 8 (cheap: under a second): s1 is in the radical, nr3 and ni3 are not yet (stage 9 is needed)."""
    from qslib.engines import axis
    s8 = axis.axis_system(8, dict(h0=1, g0=6), vac=True, mode="iib")
    assert s8.n_raw == 10 and len(s8.polys) == 3 and s8.targets == ("s1", "nr3", "ni3") and not s8.guards
    assert [n for n, _, _ in s8.eliminated] == ["s2", "nr4", "s3", "ni4", "nr5", "s4", "ni5"]
    files = axis.write_axis_inputs(s8, tmp_path, "t8")
    assert set(files) == {"base", "s1", "nr3", "ni3"} and files["s1"].variables[0] == "zt"
    assert all(not M.lint_file(f.path).counts for f in files.values())
    assert gb(files["s1"].path).is_unit
    assert not gb(files["nr3"].path).is_unit and not gb(files["ni3"].path).is_unit
    # the elimination does not change the ideal: without it, the same answers
    raw = axis.axis_system(8, dict(h0=1, g0=6), vac=True, mode="iib", elim=False)
    assert len(raw.polys) == 10 and not raw.eliminated
    rfiles = axis.write_axis_inputs(raw, tmp_path, "r8")
    assert gb(rfiles["s1"].path).is_unit and not gb(rfiles["nr3"].path).is_unit
    with pytest.raises(ValueError):
        axis.axis_system(8, dict(h0=1), mode="iii")
    with pytest.raises(ValueError):
        axis.axis_system(8, dict(h1=1))
    with pytest.raises(ValueError):
        axis.axis_system(8, dict(h0="line"))


@needs_msolve
def test_symbolic_parameter_export_specialises_to_the_numeric_slices(tmp_path):
    """K29 of the old knowledge base, commit 1c3e235: a symbolic export, specialised, must agree with the numeric export.  Stage 8, vacuum, (ii-b),
    g0 = 6, h0 symbolic with parameter pivots (guards saturated): after adding h0 - value and eliminating h0, the
    guard variables and any unknown the numeric slice has eliminated, the reduced Groebner basis is that of the
    numeric slice at h0 = value."""
    from qslib.engines import axis
    p = 65521
    sym = axis.axis_system(8, dict(h0="sym", g0=6), p, vac=True, mode="iib", parameter_pivots=True)
    assert sym.params == ("h0",) and sym.polys
    ctx = sym.polys[0].context()
    h0 = ctx.gens()[sym.names.index("h0")]
    used = axis.write_axis_inputs(sym, tmp_path, "sym")["base"]
    sym_unknowns = [v for v in used.variables if v not in used.guard_variables]
    for value in ("1", "5/3"):
        num = axis.axis_system(8, dict(h0=value, g0=6), p, vac=True, mode="iib")
        nfile = axis.write_axis_inputs(num, tmp_path, "num")["base"]
        assert set(nfile.variables) <= set(sym_unknowns)
        order = [v for v in sym_unknowns if v not in nfile.variables] + list(nfile.variables)
        spec = M.write_input(tmp_path / "spec.ms", sym.polys + [h0 - M.exact.mod_p(value, p)], p, order,
                             guards=sym.guards)
        assert spec.variables[-len(nfile.variables):] == nfile.variables
        got = gb(spec.path, elim=len(spec.variables) - len(nfile.variables))
        assert sorted(got.elimination_ideal()) == sorted(gb(nfile.path).basis), value


@needs_msolve
def test_symbolic_h0_stage9_targets_in_the_radical(tmp_path):
    """(AX)(ii-b), vacuum, g0 = 6, h0 symbolic, stage 9, mod 65521: s1, nr3, ni3 are in the radical off the guards
    h0 = 0 and 16 h0 + g0 = 0 (the known exceptional line), which the elimination records by itself."""
    env = dict(os.environ, PYTHONPATH=PKG_PARENT, PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, "-m", "qslib.engines.axis", "--L", "9", "--vac", "1", "--mode", "iib",
                        "--h0=sym", "--g0=6", "--pelim", "1", "--plast", "1", "--tag", "sym", "--out", str(tmp_path)],
                       env=env, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-800:]
    guards = re.findall(r"guard \(parameter pivot\): (.*)", r.stdout)
    p = 65521
    assert sorted(guards) == sorted(["h0", "h0 + %d" % (6 * pow(16, -1, p) % p)])        # h0 and h0 + g0/16
    for t in ("s1", "nr3", "ni3"):
        assert gb(tmp_path / ("sym_%s.ms" % t), mode="g1").is_unit
    base = gb(tmp_path / "sym_base.ms", mode="g1")
    assert not base.is_unit and {"s1^1", "nr3^1", "ni3^1"} <= set(base.leading_monomials())
    assert base.variables[-1] == "h0"                                                    # --plast: parameter last


@needs_msolve
def test_axis_generator_under_the_cluster_driver(tmp_path):
    """End to end as on the cluster: gen_solve.sh runs the library's generator (no PYTHONPATH given), then msolve."""
    driver = os.path.join(os.path.dirname(os.path.abspath(qslib.__file__)), "cluster", "gen_solve.sh")
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "SLURM_JOB_ID", "SLURM_CPUS_PER_TASK")}
    env["PYTHON"] = sys.executable
    gen = "%s -m qslib.engines.axis --L 8 --vac 1 --mode iib --h0=1 --g0=6 --tag t8 --out runs" % sys.executable
    r = subprocess.run(["bash", driver, "-g", gen, "-t", "60", "-j", "2", "--", "runs/t8_base.ms", "runs/t8_s1.ms",
                        "runs/t8_nr3.ms"], cwd=tmp_path, env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stdout[-800:] + r.stderr[-400:]
    assert "runs/t8_s1.ms: UNIT" in r.stdout and "runs/t8_nr3.ms: BASIS" in r.stdout and "runs/t8_base.ms: BASIS" in r.stdout
    assert "targets without answer: 0 of 3" in r.stdout


def test_lin_elim_on_a_toy_system():
    import flint
    from qslib.engines.axis import lin_elim
    p = 65521
    names = ("a", "v", "x", "y")
    ctx = flint.nmod_mpoly_ctx.get(list(names), p, flint.Ordering.degrevlex)
    a, v, x, y = ctx.gens()
    # numeric pivot: 2 v + x y - 1 = 0  ->  v = (1 - x y)/2, substituted fraction-free into v x - 3 and v^2 + y
    polys, subs, guards = lin_elim([2 * v + x * y - 1, v * x - 3, v**2 + y], names, p, protect=("x", "y"))
    assert [s[0] for s in subs] == ["v"] and not guards and len(polys) == 2
    half = pow(2, -1, p)
    vv = (1 - x * y) * half
    want = {str((vv * x - 3) * 2), str((vv**2 + y) * 4)}
    assert {str(f) for f in polys} == want
    # protected variables are not eliminated; without a parameter pivot (a + 1) v - x is left alone
    polys, subs, guards = lin_elim([(a + 1) * v - x, v * x - 1], names, p, protect=("x",), params=("a",))
    assert not subs and not guards and len(polys) == 2
    # with parameter pivots: v = x/(a + 1); the guard a + 1 is recorded and divided out
    polys, subs, guards = lin_elim([(a + 1) * v - x, v * x - 1], names, p, protect=("x",), params=("a",),
                                   parameter_pivots=True)
    assert [s[0] for s in subs] == ["v"] and [str(g) for g in guards] == ["a + 1"]
    assert [str(f) for f in polys] == [str(x**2 - a - 1)]
    assert lin_elim([], names, p) == ([], [], [])


# ---------------------------------------------------------------------------------------------------------------------
# generic points of U: M36's jetsys, with M16's vj from its lane
# ---------------------------------------------------------------------------------------------------------------------

def test_jetsys_ranks_per_level():
    """Self-test of M36 (guide Prop. 4.2): at a normal-form 1-jet the level-n block has kernel n + 5 and cokernel
    (n - 2)^2."""
    S = JetSys(7)
    X = S.zero()
    S.set_normal_form(X, 0.3, -0.7, 0.2, 1.1, 0.4)
    J = S.jacobian(X)
    assert (S.n, S.m) == (len(S.cols), len(S.rowlev))
    for n in range(2, 8):
        An = J[np.ix_(S.rowlev == n, S.collev == n)]
        rk = np.linalg.matrix_rank(An)
        assert An.shape[1] - rk == n + 5 and An.shape[0] - rk == (n - 2) ** 2, n


def test_jetsys_complex_exact_solution():
    """chi = z + zeta^3, u = e_z + zeta^2 (1, i, 0), zeta = x + i y, solves the system exactly (guide Ex. 6.1)."""
    from math import comb
    S = JetSys(7)
    X = S.zero(complex)
    X[S.ic[(0, 0, 1)]] = 1
    X[S.iu[2][(0, 0, 0)]] = 1
    for j in range(4):
        X[S.ic[(3 - j, j, 0)]] += comb(3, j) * 1j ** j
    for j in range(3):
        cf = comb(2, j) * 1j ** j
        X[S.iu[0][(2 - j, j, 0)]] += cf
        X[S.iu[1][(2 - j, j, 0)]] += 1j * cf
    assert np.abs(S.residual(X)).max() == 0
    X[S.ic[(2, 1, 0)]] += 1e-3                              # a wrong coefficient is seen
    assert np.abs(S.residual(X)).max() > 1e-4


def test_jetsys_on_the_certified_real_jet_of_M36():
    """The real stage-9 jet with strain and W != 0 of lane M36 (runs/real_jet9_a.json, 62 decimals): the exact
    residual of the stored decimals over all 765 equations is 1.6e-59."""
    d = json.load(open(os.path.join(DATA, "m36_real_jet9_a.json")))
    S = JetSys(9)
    assert (S.n, S.m) == (714, 765)
    X = [Fraction(0)] * S.n
    for k, v in d["chi"].items():
        X[S.ic[tuple(int(t) for t in k.split(","))]] = Fraction(v)
    for c in range(3):
        for k, v in d["u"][c].items():
            X[S.iu[c][tuple(int(t) for t in k.split(","))]] = Fraction(v)
    res = max(abs(v) for v in S.residual_exact(X))
    assert 0 < res < 1e-58 and abs(float(res) - 1.6e-59) < 0.05e-59
    Xf = np.array([float(v) for v in X])
    assert np.abs(S.residual(Xf)).max() < 1e-11                           # the float64 evaluation agrees
    assert np.array_equal(S.residual_exact([int(round(v * 7)) for v in Xf], p=65521),
                          [int(v) % 65521 for v in S.residual_exact([int(round(v * 7)) for v in Xf])])
    Xf[S.ic[(2, 1, 0)]] += 1e-6
    assert np.abs(S.residual(Xf)).max() > 1e-7                            # and a perturbed jet is rejected


def test_known_jets_of_X3_and_X12_through_vj_and_jetsys():
    """As swarm/M38/v2_known_jets.py: the certified stage-9 centres of X3 and X12, stored in the layout of M16's vj,
    solve the stage-9 equations of BOTH engines; the first obstruction q10 = [Laplace(u.grad|grad chi|^2)]_6 has the
    maxima found by X13 (2244.73059 and 3.3557e-6)."""
    spec = importlib.util.spec_from_file_location("m16_vj_for_qslib_tests", os.path.join(repo_root(), "swarm", "M16", "vj.py"))
    vj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vj)
    st, S = vj.Stage(9), JetSys(9)
    mons = st.R.mons
    for fn, q10_expected in (("x3_certcenter_decimal.json", 2244.73059), ("x12_optimized_certificate_center.json", 3.3557324e-6)):
        Xv = np.array([float(c) for c in json.load(open(os.path.join(DATA, fn)))["coefficients"]])

        def to_jetsys(Xv):
            chi, u = st.fields(Xv)
            Xj = np.zeros(S.n)
            for i, m in enumerate(mons):
                if 1 <= sum(m) <= 9:
                    Xj[S.ic[m]] = chi[i]
                for c in range(3):
                    if sum(m) <= 8:
                        Xj[S.iu[c][m]] = u[c][i]
            return chi, u, Xj

        chi, u, Xj = to_jetsys(Xv)
        scale = np.abs(Xj).max()
        assert np.abs(st.residual(Xv)).max() < 1e-11 * scale**2          # M16's engine
        assert np.abs(S.residual(Xj)).max() < 1e-11 * scale**2           # M36's engine (the library copy)
        R = st.R                                                         # q10 by direct arithmetic in M16's ring
        g = [R.d(chi, k) for k in range(3)]
        F = sum(R.mul(gk, gk) for gk in g)
        uF = sum(R.mul(u[k], R.d(F, k)) for k in range(3))
        Phi = sum(R.d(R.d(uF, k), k) for k in range(3))
        q10 = max(abs(Phi[i]) for i, m in enumerate(mons) if sum(m) == 6)
        assert abs(q10 / q10_expected - 1) < 1e-6
        assert max(abs(Phi[i]) for i, m in enumerate(mons) if sum(m) <= 5) < 1e-9 * max(1.0, q10)
        # both engines reject a perturbed jet, by comparable amounts
        Xp = Xv.copy()
        Xp[len(Xp) // 2] += 1e-4 * scale
        rv, rj = np.abs(st.residual(Xp)).max(), np.abs(S.residual(to_jetsys(Xp)[2])).max()
        assert rv > 1e-7 and rj > 1e-7 and 1e-2 < rv / rj < 1e2


def test_axis_command_line_without_conditions_exits_3(tmp_path):
    """A generator that writes nothing must not end with exit status 0 (no answer is not success)."""
    r = subprocess.run([sys.executable, "-m", "qslib.engines.axis", "--L", "5", "--vac", "1", "--mode", "iib",
                        "--h0=1", "--g0=6", "--maxlevel", "0", "--tag", "t", "--out", str(tmp_path)],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 3 and "no condition left" in r.stdout and not list(tmp_path.iterdir())
