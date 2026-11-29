"""R13 strategy test T4: degree growth in the fraction-free elimination over Z[rho, gamma] that bounds rank A_O for
M112's stage-15 (ii-a) certificate (astra-AX).  A proxy for the degree of a certificate denominator over the
(rho, gamma)-plane, which decides whether M57's two-parameter shape (explicit bivariate denominators of low degree plus
a local intersection lemma) is feasible.  Builds the parameter_rank input with swarm/M112/review/pipeline.py
(generic-ii-a), compiles pivot_degrees.c (a copy of parameter_rank.c that prints each pivot's degrees), runs it.

usage: swarm/sw run ORCH rounds/R13/strategy/t4_pivot_degrees.py OUTDIR [case]
"""
import subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
outdir = Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
case = sys.argv[2] if len(sys.argv) > 2 else 'ii-a'
inp = outdir / f'parameter_rank_input_{case}.txt'
if not inp.exists():
    subprocess.run([sys.executable, str(ROOT / 'swarm/M112/review/pipeline.py'), f'generic-{case}', str(outdir)], check=True)
exe = outdir / 'pivot_degrees'
subprocess.run(['cc', '-O2', '-fopenmp', str(HERE / 'pivot_degrees.c'), '-lflint', '-lgmp', '-o', str(exe)], check=True)
t = time.time()
with open(inp) as fh:
    r = subprocess.run([str(exe)], stdin=fh, capture_output=True, text=True)
lines = r.stdout.splitlines()
print(f'exit {r.returncode} (0: the rank bound holds), {len(lines)} steps, {time.time() - t:.0f} s', flush=True)
deg = [int(l.split()[7]) for l in lines]
terms = [int(l.split()[13]) for l in lines]
bits = [int(l.split()[15]) for l in lines]
nz = [d for d in deg if d > 0]
print(f'pivots of positive degree: {len(nz)} of {len(deg)}; max total degree {max(deg)}; '
      f'sum of degrees {sum(deg)}; max terms {max(terms)}; max bits {max(bits)}', flush=True)
for k in range(0, len(lines), max(1, len(lines) // 40)):
    print(lines[k])
print(lines[-1])
(outdir / f'pivot_degrees_{case}.txt').write_text(r.stdout)
