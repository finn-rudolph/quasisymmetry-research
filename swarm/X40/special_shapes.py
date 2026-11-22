# Last updated 2026-11-21 20:25 by X40
"""Four small crossing-fibre checks for the full-jet smoothness criterion.

Run only when X40's heavy-run slot is free:
  swarm/sw run X40 swarm/X40/special_shapes.py [hs P0 v0 twohs0]

No regular-chart export, saturation or parameter campaign. The field is fixed to
65521; exact finite-field results are CLAIMs about the four specified fibres.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path('swarm/X40')
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from slice import setup, dedupe

POINTS = {
    'hs': (3, 5, 3),
    'P0': (4, 3, -5),
    'v0': (3, -16, 7),
    'twohs0': (3, 5, -6),
}
P = 65521
L = 9
selected = sys.argv[1:] or list(POINTS)
assert set(selected) <= set(POINTS), selected


def stamp():
    return subprocess.check_output(['date', '+%Y-%m-%d %H:%M'], text=True).strip()


for tag in selected:
    start = time.monotonic()
    h, g, s = POINTS[tag]
    print('POINT', tag, 'hgs', (h, g, s), 'prime', P, flush=True)
    eng = setup(P, L, h, 0, g, s, verbose=False)
    for w in range(5, L + 1):
        eng.solve_stage(w)
        eliminated = eng.solve_core_linear()
        eng.conditions = dedupe(eng.conditions, P)
        print('STAGE', w, 'eliminated', eliminated,
              'conditions', len(eng.conditions), flush=True)
    used = set()
    for _, f in eng.conditions:
        used.update(eng.names[i] for i, degree in enumerate(f.degrees()) if degree)
    names = [name for name in eng.names if name in used]
    rows = [str(f) for _, f in eng.conditions]
    print('CORE', eng.core, 'PENDING', eng.pending, 'USED', names, flush=True)
    assert len(names) == 5, 'Different fibre structure: inspect rather than extrapolate'
    assert len(eng.pending) == 6, 'Different number of free top coordinates'
    assert not (set(eng.pending) & used), 'A claimed free top coordinate enters a condition'
    data = {'updated': stamp(), 'agent': 'X40', 'point': [h, g, s], 'p': P,
            'stage': L, 'names': names, 'pending': eng.pending, 'rows': rows}
    data_path = ROOT / 'work' / ('special_' + tag + '.json')
    data_path.write_text(json.dumps(data, indent=2) + '\n')
    print('INPUT', data_path, 'SHA256', hashlib.sha256(data_path.read_bytes()).hexdigest(), flush=True)
    vs = ','.join(names)
    polynomials = ',\n'.join(rows)
    script = f'''// Last updated {stamp()} by X40
ring r={P},({vs}),dp;
option(redSB);
ideal I={polynomials};
ideal G=std(I);
int d=dim(G);
int length=vdim(G);
print("DIM "+string(d)+" LENGTH "+string(length));
if(d!=0) {{ print("NOT_ZERO_DIMENSIONAL"); quit; }}
ring ss={P},({vs}),lp;
ideal H=fglm(r,G);
int n=nvars(ss);
int shape=(size(H)==n);
poly f=H[1];
int i,j;
for(j=1;j<n;j++) {{ if(diff(f,var(j))!=0) {{shape=0;}} }}
if(deg(f)!=length) {{shape=0;}}
matrix Sh[n-1][n-1];
if(size(H)==n) {{
  for(i=2;i<=n;i++) {{
    for(j=1;j<n;j++) {{
      Sh[i-1,j]=diff(H[i],var(j));
      if(deg(Sh[i-1,j])>0) {{shape=0;}}
    }}
  }}
  if(det(Sh)==0) {{shape=0;}}
}}
print("LEX_COUNT "+string(size(H))+" ELIM_DEGREE "+string(deg(f)));
print("SHAPE_LINEAR "+string(shape));
poly sf=gcd(f,diff(f,var(n)));
print("SQUAREFREE_GCD "+string(sf));
ideal Icheck=imap(r,I);
int forward=size(reduce(Icheck,H));
print("INPUT_REMAINDER_SIZE "+string(forward));
print("FAULT_REMAINDER "+string(reduce(Icheck[1]+1,H)));
quit;
'''
    path = ROOT / 'work' / ('special_' + tag + '.sing')
    path.write_text(script)
    try:
        run = subprocess.run(['Singular', '-q', str(path)], text=True,
                             capture_output=True, timeout=180)
    except subprocess.TimeoutExpired as exc:
        print('TIMEOUT', tag, exc.stdout, exc.stderr, flush=True)
        raise
    print(run.stdout, flush=True)
    if run.stderr:
        print('STDERR', run.stderr, flush=True)
    assert run.returncode == 0 and '?' not in run.stdout, 'Singular error'
    assert 'SHAPE_LINEAR 1' in run.stdout, 'Shape is not certified'
    assert 'SQUAREFREE_GCD 1' in run.stdout, 'Reducedness is not certified'
    assert 'INPUT_REMAINDER_SIZE 0' in run.stdout, 'Original-to-shape check failed'
    assert 'FAULT_REMAINDER 1' in run.stdout, 'Fault check failed'
    # I subset H and equal finite colength imply I=H. Reducing the degree-535
    # shape rows backwards against a DRL basis is unnecessary and expensive.
    print('CERTIFIED_REDUCED_SHAPE', tag, 'SECONDS', round(time.monotonic()-start, 3), flush=True)
