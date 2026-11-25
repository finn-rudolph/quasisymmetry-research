# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee of M90: swarm/M90/gen_solve.patch checked with `git apply` (not the lane's own applier) on copies.
1. working-tree qslib + patch: the patched tests/test_cluster_driver.py with the COPY's qslib imported (8 tests);
2. the trap: the same patched test with the repository's qslib first fails (it then runs the unpatched driver);
3. HEAD's qslib + patch (the wrong deployment order): the header shows argparse's usage line;
4. both headers through swarm/ORCH/cluster_out.py.
usage (repository root): swarm/sw run M90 swarm/M90/review/ref_patch.py"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
PATCH = os.path.join(ROOT, "swarm", "M90", "gen_solve.patch")
tmp = tempfile.mkdtemp(prefix="ref90_")
hide = lambda s: s.replace(tmp, "<tmp>").replace(os.path.expanduser("~"), "~")
try:
    new, old = os.path.join(tmp, "new"), os.path.join(tmp, "old")
    shutil.copytree(os.path.join(ROOT, "qslib"), os.path.join(new, "qslib"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    os.makedirs(old)
    subprocess.run("git -C %s archive HEAD qslib | tar -x -C %s" % (ROOT, old), shell=True, check=True)
    for d in (new, old):
        r = subprocess.run(["git", "apply", "-v", PATCH], cwd=d, capture_output=True, text=True)
        print("git apply in %s: rc %d" % (hide(d), r.returncode))
        assert r.returncode == 0, r.stderr
    code = ("import sys, os; sys.path.insert(0, %r); os.chdir(%r); import qslib; assert qslib.__file__.startswith(%r);"
            " import pytest; rc = pytest.main(['-q', '-p', 'no:cacheprovider', 'qslib/tests/test_cluster_driver.py']);"
            " import test_cluster_driver as T; print('driver tested:', T.DRIVER.startswith(%r)); sys.exit(rc)"
            % (new, new, new, new))
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=300)
    print("1. patched tests, copy's qslib:", r.stdout.strip().split("\n")[-2:], "rc", r.returncode)
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                        os.path.join(new, "qslib/tests/test_cluster_driver.py")], cwd=ROOT, capture_output=True,
                       text=True, timeout=300)
    print("2. the trap (repository's qslib first):", hide(r.stdout.strip().split("\n")[-1]), "rc", r.returncode)
    work = os.path.join(tmp, "work")
    os.makedirs(work)
    with open(os.path.join(work, "a.ms"), "w") as fh:
        fh.write("x,y\n65521\n1*x^2+65517,\n1*y+65519\n")
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    env["PYTHON"] = sys.executable
    sys.path.insert(0, os.path.join(ROOT, "swarm", "ORCH"))
    import cluster_out
    for label, d in (("3a. working-tree qslib + patch", new), ("3b. HEAD's qslib + patch", old)):
        r = subprocess.run(["bash", os.path.join(d, "qslib/cluster/gen_solve.sh"), "-t", "20", "--", "a.ms"],
                           cwd=work, env=env, capture_output=True, text=True, timeout=120)
        gs = cluster_out.parse_gen_solve(r.stdout)
        head = r.stdout.split("\n")[0]
        m = cluster_out.RE_GS_HOST.match(head)
        print("%s: rc %d; header 'msolve %s'; cluster_out: host %s, ended %s, targets %s, notes %s"
              % (label, r.returncode, hide(m.group(4)) if m else None, bool(gs.host), gs.ended,
                 [t.status for t in gs.targets], gs.notes))
        print("   block line:", [hide(ln) for ln in r.stdout.split("\n") if ln.startswith("   msolve:")])
    usage = subprocess.run(["bash", os.path.join(new, "qslib/cluster/gen_solve.sh"), "-h"], capture_output=True,
                           text=True).stdout.rstrip().split("\n")[-1]
    print("4. usage() ends with:", usage)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
