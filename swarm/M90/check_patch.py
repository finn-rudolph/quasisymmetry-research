# Last updated 2026-11-24 19:54 by M90 (Claude Opus 5.5)
"""Check swarm/M90/gen_solve.patch without git or `patch`: copy qslib/ (as it is in the working tree) to a temporary
directory, apply the patch there (swarm/M90/apply_check.py), run the patched tests/test_cluster_driver.py against the
patched gen_solve.sh, and parse a header of the patched driver with swarm/ORCH/cluster_out.py.
usage (repository root): swarm/sw run M90 swarm/M90/check_patch.py          prints PATCH_OK at the end, or fails"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "swarm", "M90"))
import apply_check  # noqa: E402

tmp = tempfile.mkdtemp(prefix="m90_patch_")
try:
    shutil.copytree(os.path.join(ROOT, "qslib"), os.path.join(tmp, "qslib"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    with open(os.path.join(ROOT, "swarm", "M90", "gen_solve.patch")) as fh:
        patched = apply_check.apply(fh.read(), lambda f: open(os.path.join(ROOT, f)).read())
    for f, text in patched.items():
        with open(os.path.join(tmp, f), "w") as fh:
            fh.write(text)
        print("patched", f)
    # the driver tests, with the patched qslib imported (pytest's pythonpath setting would put ROOT first)
    code = ("import sys, os; sys.path.insert(0, %r); os.chdir(%r); import qslib, qslib.msolve; "
            "assert qslib.__file__.startswith(%r); import pytest; "
            "sys.exit(pytest.main(['-q', '-p', 'no:cacheprovider', 'qslib/tests/test_cluster_driver.py']))"
            % (tmp, tmp, tmp))
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=300)
    print(r.stdout.strip().split("\n")[-1])
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    # the header of the patched driver, read by the orchestrator's parser
    work = os.path.join(tmp, "run")
    os.mkdir(work)
    with open(os.path.join(work, "a.ms"), "w") as fh:
        fh.write("x,y\n65521\n1*x^2+65517,\n1*y+65519\n")
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env["PYTHON"] = sys.executable
    r = subprocess.run(["bash", os.path.join(tmp, "qslib", "cluster", "gen_solve.sh"), "-t", "20", "--", "a.ms"],
                       cwd=work, env=env, capture_output=True, text=True, timeout=120)
    print(r.stdout.split("\n")[0])
    sys.path.insert(0, os.path.join(ROOT, "swarm", "ORCH"))
    import cluster_out
    gs = cluster_out.parse_gen_solve(r.stdout)
    assert r.returncode == 0 and gs.host and gs.ended and [t.status for t in gs.targets] == ["BASIS"], gs
    assert cluster_out.RE_GS_HOST.match(r.stdout.split("\n")[0]).group(4).count(" ") == 1
    print("PATCH_OK")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
