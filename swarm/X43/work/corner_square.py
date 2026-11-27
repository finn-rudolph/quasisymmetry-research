# Last updated 2026-11-27 02:13 by X43
"""Probe modular order two at the rt corner with theta=T and Z in the maximal ideal."""
from pathlib import Path
import sys

from qslib import msolve
from inputs import config, make, digest
from contract import contract

src, dest = map(Path, sys.argv[1:3])
weight = int(sys.argv[3])
dest.mkdir(exist_ok=True, parents=True)
config['rtT'] = (2, ['Z'])
make(src, dest, ['rtT'], [weight], False)
target = dest / f'rtT_cert_g{weight}.ms'
run = msolve.run_msolve(str(target), mode='g2', linalg=2, threads=2, timeout=130, max_rss_gb=2.5)
print('SQUARE', digest(target), run.summary(), flush=True)
if not run.answer.ok:
    sys.exit(3)
if not contract(target,'T^2',['h0','g0'],70,2.3,''):
    sys.exit(3)
