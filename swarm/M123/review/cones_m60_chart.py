"""M123 referee, CONES addendum (1 Dec): is cone_M60's cost a property of its chart?

cone_M60 writes the plane through the origin spanned by (3, -7, 2) and (5, 2, 11) (normal (-81, -23, 41):
41 s = 81 h + 23 g) as (h, g, s, eps) = (3+5a, -7+2a, 2+11a, c), so h, g and s all depend on a, and h enters M119's
numerators with degree up to 24. The same plane off h0 = 0 is (41, 41a, 81+23a, c) (scale by 41/h0), with h constant
like cone_v0 = (1, 4-4a, a, c), which finished in 186-188 GB on the cluster.

This compares msolve (-g 1 -l 44, guards at weight 4, as on the cluster) on the eps = 1 slices (c = 1) of the three
families, at 65521, on the workstation: a proxy for the a-degree effect, not a measurement of the planes.

usage: swarm/sw run M123 swarm/M123/review/cones_m60_chart.py RESIDUALS OUTDIR [THREADS] [TIMEOUT]
"""
import os
import subprocess
import sys

from qslib import msolve as qm

R, OUT = sys.argv[1], sys.argv[2]
THREADS = int(sys.argv[3]) if len(sys.argv) > 3 else 2
TIMEOUT = float(sys.argv[4]) if len(sys.argv) > 4 else 900
P = 65521
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))

SLICES = [   # tag, h, g, s, guards
    ('v0_c1', '1', '4-4*a', 'a', '1-a,a'),
    ('M60h41_c1', '41', '41*a', '81+23*a', 'a,81+23*a'),
    ('M60orig_c1', '3+5*a', '(-7)+2*a', '2+11*a', '3+5*a,(-7)+2*a,2+11*a'),
]
for tag, h, g, s, guards in SLICES:
    f = os.path.join(OUT, f'{tag}_p{P}.ms')
    fz = os.path.join(OUT, f'{tag}_p{P}_zg4.ms')
    r = subprocess.run([sys.executable, os.path.join(HERE, 'export_ms.py'), R, 'a', h, g, s, '1', f, str(P),
                        '--guards', guards], capture_output=True, text=True, check=True)
    print(r.stdout.strip(), flush=True)
    subprocess.run([sys.executable, '-B', '-m', 'qslib.msolve', 'reweight', f, fz, '--guards', '4'],
                   capture_output=True, text=True, check=True)
    run = qm.run_msolve(fz, fz + '.answer', timeout=TIMEOUT, mode='g1', threads=THREADS, linalg=44,
                        log_path=fz + '.log', max_rss_gb=2.7)
    print(f'{tag}: ({h}, {g}, {s}, 1), guards {guards}, {os.path.getsize(fz)} bytes: {run.summary()}', flush=True)
