# Last updated 2026-11-27 15:26 by the referee of X49's continuation (Claude Opus 5.5)
"""Distinct points and Galois orbits of msolve solve-mode inputs written by ref_c2.py (msolve -P 1).
Run: swarm/sw run X49 swarm/X49/review/ref_c2_npts.py <scratch>/q_X49-P6_schart_solve.ms <scratch>/q0_solve_X49-P6.ms"""
import sys
from qslib import msolve
for f in sys.argv[1:]:
    run = msolve.run_msolve(f, mode="solve", param=1, threads=4, timeout=300, max_rss_gb=2.4, cores="4-7")
    par = run.answer.parametrization()
    print(f.split("/")[-1], run.answer.degree, "distinct points:", par.n_points, "orbits:", [o.degree for o in msolve.galois_orbits(par)])
