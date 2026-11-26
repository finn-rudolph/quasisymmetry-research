"""Referee of M88: run a bash generator with the project Python as $PYTHON (for swarm/sw run).
Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
usage: runsh.py script.sh args..."""
import os, subprocess, sys, time
env = dict(os.environ, PYTHON=sys.executable)
t0 = time.time()
r = subprocess.run(['bash'] + sys.argv[1:], env=env)
print('runsh: rc=%d seconds=%.1f' % (r.returncode, time.time() - t0), flush=True)
sys.exit(r.returncode)
