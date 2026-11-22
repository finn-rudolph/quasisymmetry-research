# Last updated 2026-11-21 20:25 by X40
"""Inspect a stored M25 crossing ideal by exact Singular FGLM; no msolve.

Usage: swarm/sw run X40 swarm/X40/cover_check.py
One point, one prime. Outputs and source remain in X40.
"""
from pathlib import Path
import subprocess
import hashlib
import time

root = Path('swarm/X40')
src = root / 'prior/t1_a0_L9_3_5_7_p65521.ms'
lines = src.read_text().strip().splitlines()
names, prime = lines[0], int(lines[1])
polys = ',\n'.join(s.rstrip(',') for s in lines[2:])
stamp = subprocess.check_output(['date', '+%Y-%m-%d %H:%M'], text=True).strip()
script = f'''// Last updated {stamp} by X40
ring r={prime},({names}),dp;
option(redSB);
ideal I={polys};
ideal G=std(I);
print("CROSS_DIM "+string(dim(G))+" LENGTH "+string(vdim(G)));
ring s={prime},({names}),lp;
ideal H=fglm(r,G);
print("LEX_COUNT "+string(size(H)));
int i;
for(i=1;i<=size(H);i++) {{ print("LEX_DEGREES "+string(deg(H[i]))+" TERMS "+string(size(H[i]))); }}
poly f=H[1];
print("FIRST_VARS "+string(variables(f)));
int shape=1;
poly z=var(nvars(s));
int j;
matrix Sh[4][4];
for(i=2;i<=size(H);i++) {{
  for(j=1;j<=4;j++) {{
    Sh[i-1,j]=diff(H[i],var(j));
    if(deg(Sh[i-1,j])>0) {{ shape=0; }}
  }}
}}
if(det(Sh)==0) {{ shape=0; }}
print("SHAPE_LINEAR "+string(shape));
ideal Icheck=imap(r,I);
print("INPUT_REMAINDER_SIZE "+string(size(reduce(Icheck,H))));
print("FAULT_REMAINDER "+string(reduce(Icheck[1]+1,H)));
list ff=factorize(f);
for(i=2;i<=size(ff[1]);i++) {{ print("FACTOR "+string(deg(ff[1][i]))+" MULT "+string(ff[2][i])); }}
print("SQUAREFREE_GCD "+string(gcd(f,diff(f,var(nvars(s))))));
for(i=2;i<=size(ff[1]);i++) {{
  if(deg(ff[1][i])==1) {{
    ideal P=std(H+ideal(ff[1][i]));
    print("RATIONAL_POINT"); print(P);
  }}
}}
quit;
'''
path = root / 'work/cover_check.sing'
path.write_text(script)
print('INPUT', src, 'SHA256', hashlib.sha256(src.read_bytes()).hexdigest(), flush=True)
t0 = time.monotonic()
try:
    run = subprocess.run(['Singular', '-q', str(path)], text=True, capture_output=True, timeout=180)
    print(run.stdout)
    print(run.stderr)
    assert run.returncode == 0 and '?' not in run.stdout, 'Singular error'
except subprocess.TimeoutExpired as exc:
    print('TIMEOUT', exc.stdout, exc.stderr)
    raise
print('SECONDS', round(time.monotonic()-t0, 3))
