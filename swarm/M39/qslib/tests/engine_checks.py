"""Regression checks of the reference engines, run by tests/test_engines.py in SEPARATE processes (python-flint
keeps its polynomial contexts for the life of a process).  Each subcommand prints one result line `RESULT ...`.

    ax_i_reference  H0 G0 S0 WORKDIR [L]   (AX)(i), vacuum, stage L (default 9), slice (h0, g0, s0), mod 65521:
                                           degree of the ideal, with the library engine (qslib.engines.axis)
    ax_i_crosscheck H0 G0 S0 WORKDIR [L]   the same number with lane M31's engine (swarm/M31/qexp.py, slices.py),
                                           imported from the lane directory: the independent second engine
    axp_iib         H0 G0 P0 L0 WORKDIR    (AX_p)(ii-b), pressure, stage 9, mod 65521: for each target s1, nr3, ni3
                                           whether it is in the radical (unit ideal)
    cartesian       SEED NT                the referee's Cartesian check swarm/M35/review_checks/cart8.py, run
                                           unchanged against the LIBRARY copy of pline / pcross
"""
import os
import sys

P = 65521


def repo_root():
    """The repository root: the first directory above this file that holds swarm/M31/qexp.py."""
    d = os.path.dirname(os.path.abspath(__file__))
    while True:
        if os.path.exists(os.path.join(d, "swarm", "M31", "qexp.py")):
            return d
        up = os.path.dirname(d)
        if up == d:
            raise SystemExit("repository root not found")
        d = up


def degree(path, threads=2):
    from qslib import msolve
    run = msolve.run_msolve(path, timeout=600, mode="g1", threads=threads)
    if not run.answer.ok:
        raise SystemExit("NO ANSWER: %s" % run.answer.reason)
    return run.answer


def ax_i_reference(h0, g0, s0, work, L="9"):
    from qslib.engines import axis
    system = axis.axis_system(int(L), dict(h0=h0, g0=g0, s0=s0), P, vac=True, mode="i")
    files = axis.write_axis_inputs(system, work, "ref")
    ans = degree(files["base"].path)
    print("RESULT status=%s vdim=%s conditions=%d raw=%d variables=%s" % (
        ans.status, ans.vdim(), len(system.polys), system.n_raw, ",".join(ans.variables)))


def ax_i_crosscheck(h0, g0, s0, work, L="9"):
    from qslib import msolve
    sys.path.insert(0, os.path.join(repo_root(), "swarm", "M31"))
    import qexp                                   # lane M31's exact engine (divides by g0)
    import slices                                 # only its pure function passes(); nothing is written there
    assert os.path.dirname(os.path.abspath(qexp.__file__)) == os.path.join(repo_root(), "swarm", "M31")
    E = qexp.QEng(int(L), h0, g0, s0, verbose=False)
    for w in range(5, int(L) + 1):
        E.solve_stage(w)
    by_pass, _elim = slices.passes(E)
    polys = by_pass[int(L)]
    info = msolve.write_input(os.path.join(work, "m31.ms"), polys, P)
    ans = degree(info.path)
    print("RESULT status=%s vdim=%s conditions=%d variables=%s" % (
        ans.status, ans.vdim(), len(polys), ",".join(ans.variables)))


def axp_iib(h0, g0, p0, l0, work):
    from qslib import msolve
    from qslib.engines import axis
    system = axis.axis_system(9, dict(h0=h0, g0=g0, p0=p0, l0=l0), P, vac=False, mode="iib")
    files = axis.write_axis_inputs(system, work, "axp")
    out = []
    for label in ("base",) + system.targets:
        run = msolve.run_msolve(files[label].path, timeout=600, mode="g1", threads=2)
        if not run.answer.ok:
            raise SystemExit("NO ANSWER for %s: %s" % (label, run.answer.reason))
        out.append("%s=%s" % (label, run.answer.status))
    print("RESULT conditions=%d raw=%d absent=%s %s" % (
        len(system.polys), system.n_raw, ",".join(system.absent_targets) or "-", " ".join(out)))


def cartesian(seed, nt):
    import runpy
    from qslib.engines import pcross, pline
    sys.modules["pline"], sys.modules["pcross"] = pline, pcross       # the script's bare imports get the library copies
    script = os.path.join(repo_root(), "swarm", "M35", "review_checks", "cart8.py")
    sys.argv = [script, seed, nt]
    g = runpy.run_path(script, run_name="__main__")
    # the script must have used the library copies, not the lane's files
    assert g["LineSystem"] is pline.LineSystem and g["SerBase"] is pcross.SerBase and g["XS"] is pcross.XS
    print("RESULT ran=%s engine=%s" % (os.path.relpath(script, repo_root()), pline.__name__))


if __name__ == "__main__":
    cmds = dict(ax_i_reference=ax_i_reference, ax_i_crosscheck=ax_i_crosscheck, axp_iib=axp_iib, cartesian=cartesian)
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    cmds[sys.argv[1]](*sys.argv[2:])
