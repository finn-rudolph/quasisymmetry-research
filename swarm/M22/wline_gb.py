"""route 4: reduced Groebner basis (msolve -g 2, mod p) of the W-line ideal on a slice; then analysis of the solution
family: are G = B.grad F and W identically zero to the visible order on the variety?  (helical rank-one family test)
Usage: swarm/sw run M22 swarm/M22/wline_gb.py <stage> a,h,k,r,t <prime>"""
import sys, subprocess, random, json
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from wline_model import build, chi_coeffs
from line_model import poly_str, write_ms
from flint import nmod_mpoly_ctx

L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
M = build(L, pars, prime, 'all', False, verbose=False)
C = M.ctx; names = list(M.names)
eqs = [e for e in M.eqs if e]
active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
vs = [names[j] for j in active][::-1]
src = 'swarm/M22/runs/wgb_tmp.ms'
write_ms(src, vs, prime, [poly_str(e, names) for e in eqs])
subprocess.run(['taskset', '-c', '12-15', 'timeout', '120', 'msolve', '-f', src, '-o', src + '.out', '-t', '4', '-g', '2'],
               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
txt = Path(src + '.out').read_text()
body = ''.join(l for l in txt.splitlines() if not l.startswith('#')).strip()
Path(src).unlink(); Path(src + '.out').unlink()
polys = [q.strip() for q in body.lstrip('[').rstrip(':').rstrip(']').split(',') if q.strip()]
print('active', vs[::-1])
print('GB elements', len(polys))
for q in polys[:12]:
    print('   ', q[:400])
