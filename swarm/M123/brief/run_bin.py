"""M123 brief writer: run one compiled helper under swarm/sw run (its exit status is passed on).
usage: swarm/sw run M123 swarm/M123/brief/run_bin.py BIN [ARGS ...]"""
import subprocess, sys, time
t = time.time()
rc = subprocess.run(sys.argv[1:]).returncode
print(f'[run_bin] exit {rc}, {time.time() - t:.1f} s', flush=True)
sys.exit(rc)
