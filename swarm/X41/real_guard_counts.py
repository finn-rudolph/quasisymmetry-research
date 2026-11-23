# Last updated 2026-11-22 20:02 by X41 (Codex)
"""Exact Sturm checks on the even-degree conditional minus-six line."""
import json,subprocess,time
from pathlib import Path
from flint import fmpq
import sympy as sp
from nonic_motion import real_count,spec
from shape_check import parsed
H=Path(__file__).resolve().parent
start=time.time();d=json.loads((H/'runs'/'guard_minus6.json').read_text())['polynomials']
R,b=parsed(d['R8']),parsed(d['b']);rows=[]
for hs in ['1/20','1/10','1/8','1/2','1','2']:
    h=fmpq(hs);f=spec(R,h,-6*h);bb=spec(b,h,-6*h)
    assert f.degree()==8 and f.gcd(f.derivative()).degree()==0 and f.gcd(bb).degree()==0
    n=real_count(f);t=sp.Symbol('t')
    ff=sp.Poly.from_list([sp.Rational(str(c)) for c in reversed(f.coeffs())],t)
    assert int(ff.count_roots(-sp.oo,sp.oo))==n
    row={'h':hs,'g':str(-6*h),'degree':8,'real_count':n,'squarefree':True,'graph_unit':True,'elliptic':True}
    rows.append(row);print('MINUS6',row,flush=True)
q=json.loads((H/'runs'/'quadratic_elimination.json').read_text())
f=spec(parsed(q['P']),fmpq(0),fmpq(1));u=spec(parsed(q['U']),fmpq(0),fmpq(1))
assert f.degree()==9 and f.gcd(f.derivative()).degree()==0 and f.gcd(u).degree()==0
rows.append({'h':'0','g':'1','degree':9,'real_count':real_count(f),'squarefree':True,'graph_unit':True,'elliptic':True})
print('HZERO',rows[-1],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'rows':rows,'scope':'Exact real counts on named conditional fibres. No full Sigma10 completeness or all-real-parameter count classification.'}
(H/'runs'/'real_guard_counts.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE seconds',round(time.time()-start,3))
