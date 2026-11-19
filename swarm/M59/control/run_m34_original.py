# Last updated 2026-11-19 17:55 by M59
"""Run one of M34's ORIGINAL scripts (swarm/M34/ax0_par.py, swarm/M34/ax0_adapted.py), unmodified, with the working
directory set to swarm/M59/work/m34run (symlinks to swarm/X29, X13, M22, M35 and to the files of swarm/M34, and an empty
swarm/M34/runs there), so that its output (relative path swarm/M34/runs/...) lands in M59's scratch, not in M34's lane.
usage: run_m34_original.py SCRIPT.py [args of the script]"""
import os, sys, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(os.path.dirname(HERE), 'work', 'm34run')
script = sys.argv[1]
os.chdir(W)
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name='__main__')
