"""M190: replay plain Lean exports with lean4lean only; wall time, CPU time, peak RSS and full output.

Adapted from M191's swarm/M191/replay/kernels.py (branch M191): the same environment (PATH starting with the
absolute toolchain bin directory, LEAN_ABORT_ON_PANIC=1) and the same command `lean4lean --import <abs path>`,
restricted to lean4lean, with a per-export time limit and the complete output kept.

usage (from the repository root):
  swarm/sw run M190 swarm/M190/replay_l4l.py <export.ndjson> [<export.ndjson> ...]
"""
import hashlib
import os
import signal
import subprocess
import sys
import time

LIMIT = int(os.environ.get("M190_L4L_LIMIT", "1800"))
bindir = os.path.abspath("lean-pressure/.lake/toolchain/bin")
env = dict(os.environ, PATH=bindir + os.pathsep + os.environ.get("PATH", ""), LEAN_ABORT_ON_PANIC="1")
bad = 0
for arg in sys.argv[1:]:
    exp = os.path.abspath(arg)
    digest = hashlib.sha256(open(exp, "rb").read()).hexdigest()
    print("export %s, %d bytes, sha256 %s" % (os.path.basename(exp), os.path.getsize(exp), digest), flush=True)
    # /usr/bin/time reports this run's own wall time, CPU time and peak RSS
    cmd = ["/usr/bin/time", "-f", "TIME wall %e s, cpu %U+%S s, peak RSS %M KB",
           os.path.join(bindir, "lean4lean"), "--import", exp]
    t0 = time.time()
    p = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         start_new_session=True)
    try:
        out, _ = p.communicate(timeout=LIMIT)
        timed_out = False
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)  # our own process group: /usr/bin/time and lean4lean
        out, _ = p.communicate()
        timed_out = True
    rc = p.returncode
    wall = time.time() - t0
    text = out.decode(errors="replace").strip()
    lines = text.splitlines()
    print("  lean4lean exit %s%s  wall %.2f s  output %d lines" % (
        rc, " (TIMEOUT %d s)" % LIMIT if timed_out else "", wall, len(lines)), flush=True)
    for line in lines[:40]:
        print("  | " + line[:200])
    if len(lines) > 40:
        print("  | ... (%d more lines)" % (len(lines) - 40))
    bad += rc != 0 or timed_out
print("lean4lean accepts every export" if bad == 0 else "%d export(s) not accepted" % bad)
sys.exit(0 if bad == 0 else 1)
