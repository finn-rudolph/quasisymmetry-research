# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee's checks of Run.version / provenance (M90 review): memoisation (one probe per binary file), a binary
replaced by a new file (mv) or rewritten in place, display_path with a symlinked $HOME."""
import os
import shutil
import subprocess
import sys
import tempfile

from qslib import msolve as M

fails = []


def check(cond, what):
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        fails.append(what)


d = tempfile.mkdtemp()
real = shutil.which("msolve")
log = os.path.join(d, "probes.txt")


def stub(path, label_help):
    with open(path, "w") as fh:
        fh.write('#!/bin/bash\n[ "$1" = "-V" ] && { echo V >> %s; echo 0.11.0; exit 0; }\n'
                 '[ "$1" = "-h" ] && { echo H >> %s; echo "%s"; exit 0; }\nexec %s "$@"\n'
                 % (log, log, label_help, real))
    os.chmod(path, 0o755)


exe = os.path.join(d, "msolve")
stub(exe, "    --elim-drl   EDRL")          # a 'master'
inp = os.path.join(d, "s.ms")
open(inp, "w").write("x,y\n65521\n1*x^2+65517,\n1*y+65519\n")
runs = [M.run_msolve(inp, timeout=20, executable=exe) for _ in range(3)]
vs = [r.version for r in runs] + [runs[0].version]
n = len(open(log).read().split())
check(vs == ["0.11.0+dev"] * 4 and n == 2, "three runs, four .version reads: %s, probes %d (one -V, one -h)" % (vs, n))
# replaced by mv (new inode) with a 'release' build: old runs say None, a new run says 0.11.0
tmp = os.path.join(d, "new")
stub(tmp, "    -V, --version")
os.replace(tmp, exe)
check(runs[0].version is None, "old run after mv-replacement: version None")
r2 = M.run_msolve(inp, timeout=20, executable=exe)
check(r2.version == "0.11.0", "new run after replacement: %s" % r2.version)
# rewritten in place (same inode): stub with a different help text and length
with open(exe, "a") as fh:
    fh.write("# rewritten\n")
check(r2.version is None, "run before an in-place rewrite: version None")
# run whose binary is reached through a symlink: executable_path is the target
link = os.path.join(d, "msolve_link")
os.symlink(exe, link)
r3 = M.run_msolve(inp, timeout=20, executable=link)
check(r3.executable_path == os.path.realpath(exe), "symlink resolved: %s" % (r3.executable_path == os.path.realpath(exe)))
# display_path when $HOME is a symlink (as on some clusters): realpath(binary) no longer starts with $HOME
realhome = os.path.join(d, "realhome")
os.makedirs(os.path.join(realhome, "opt", "bin"))
homelink = os.path.join(d, "homelink")
os.symlink(realhome, homelink)
b = os.path.join(realhome, "opt", "bin", "msolve")
stub(b, "    -V, --version")
env = dict(os.environ, HOME=homelink, PATH=os.path.join(homelink, "opt", "bin") + os.pathsep + os.environ["PATH"])
out = subprocess.run([sys.executable, "-m", "qslib.msolve", "version"], env=env, capture_output=True, text=True,
                     timeout=60).stdout.strip()
print("   'version' with HOME a symlink:", out.replace(d, "<tmp>"))
check(out.split()[-1].startswith("~"), "display_path hides a symlinked $HOME")
print("FAILURES:", fails)
raise SystemExit(3 if fails else 0)
