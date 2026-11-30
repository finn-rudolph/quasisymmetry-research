"""M121 brief writer: export M119's raw stage-L Cauchy-data system (all equations, only the top-mode eliminations).

Runs swarm/M119/lane/alg_jets.py L --raw-residuals FILE through qslib.singular.run (fail-closed) and stores the
stage rows (one line per stage 5..L, comma-separated polynomials in a{k}k{j}, iiG = 1/g, h, g, s).

Usage: swarm/sw run M121 swarm/M121/brief/gen_raw.py L OUTFILE
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib.singular import run  # noqa: E402

L, out = int(sys.argv[1]), Path(sys.argv[2]).resolve()
if out.exists():
    out.unlink()
script = subprocess.check_output([sys.executable, '-B', str(ROOT / 'swarm/M119/lane/alg_jets.py'), str(L),
                                  '--raw-residuals', str(out)], text=True)
assert script.rstrip().endswith('quit;')
script = script.rstrip()[:-len('quit;')]
r = run(script, timeout=3000, max_rss_gb=4.5)
if not r.ok:
    print('FAIL', r)
    sys.exit(3)
rows = out.read_text().splitlines()
print('stages', list(range(5, L + 1)), 'rows per stage', [len(x.split(',')) for x in rows],
      'bytes', out.stat().st_size)
