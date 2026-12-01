"""Run a command inside a directory (sw run starts in the repo root), with one BLAS thread
as in the lane's reproduce.py.
Usage: swarm/sw run X61 swarm/X61/review/indir.py <dir> <script.py> [args]"""
import os, subprocess, sys
d = sys.argv[1]
os.chdir(d)
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
sys.exit(subprocess.run([sys.executable, *sys.argv[2:]], env=env).returncode)
