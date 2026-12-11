"""Check the Alt3 accumulator data, expression shape and final comparison separately.

From the checkout root:
  SW_TIMEOUT=2700 LEAN_NUM_THREADS=1 swarm/sw lean X134 lake env python3 ../swarm/X134/cluster/alt3_guards.py

Each example assumes only its segment equation. The complete public proofs independently
supply that equation by composing the checked interval modules.
"""
from pathlib import Path
import re
import subprocess

rows = ['W11', 'R0Xi', 'R3H04', 'R7H40', 'R4H13', 'R6H31', 'R5H22', 'R1W12', 'R2W21']
base = 'M155Alt3FiniteSeries'
scratch = Path('scratch/X134')
scratch.mkdir(parents=True, exist_ok=True)
probe = scratch / 'Alt3End.lean'
for row in rows:
    replay = Path('QS/Proofs') / f'{base}{row}Replay.lean'
    arguments = re.search(r'^  apply acceptSegments (.*)$', replay.read_text(), re.M)[1].split()
    cert, ctx, images, poly, length, window = arguments
    data = 'QS.Data.' + window.split('.')[-2]
    print(f'START {row} {data}', flush=True)
    subprocess.run(['/usr/bin/time', '-f', row + ' data elapsed=%e rss_kib=%M exit=%x',
                    'lake', 'build', data], check=True)
    probe.write_text(f'''module
import {data}
import QS.Proofs.{base}ReplayContext
import QS.Proofs.{base}ReplayPowers
import QS.Lib.CertSeriesPolynomialReplay
open QS.Cert QS.Cert.Place QS.Cert.Place.SeriesReplay
set_option maxRecDepth 32000
example (h : segment {ctx} {images} {poly} 0 {length} ({ctx}.eval (.coeff .zero)) = some {window}) :
    checkSeries .curve {cert} = true := by
  apply acceptSegments {" ".join(arguments)} QS.Cert.Place.{base}ReplayContext.prepared rfl (by decide +kernel) h
  decide +kernel
''')
    subprocess.run(['/usr/bin/time', '-f', row + ' final guard elapsed=%e rss_kib=%M exit=%x',
                    'lean', str(probe)], check=True)
