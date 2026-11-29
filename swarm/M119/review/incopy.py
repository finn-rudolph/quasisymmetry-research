"""Run a script of the M119 lane inside a working copy of the lane directory (the scripts use relative paths).

usage: swarm/sw run M119 swarm/M119/review/incopy.py <copy dir> <command...>
The command's first word 'python3' is replaced by this interpreter; elapsed wall time is printed at the end.
"""
import os, subprocess, sys, time
d, *cmd = sys.argv[1:]
os.chdir(d)
if cmd[0] == 'python3':
    cmd[0] = sys.executable
t = time.time()
rc = subprocess.run(cmd).returncode
print(f'[incopy] exit {rc}, {time.time() - t:.1f} s', flush=True)
sys.exit(rc)
