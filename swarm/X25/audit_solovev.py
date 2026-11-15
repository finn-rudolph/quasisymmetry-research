"""Independent whole-Jacobian assembly and symbolic seed audit; X25 only."""
import json
from pathlib import Path
import numpy as np
import sympy as s
from flint import nmod_mat
from solovev_certificate import seed,jacobian
from independent_assembly import MHS,certificate

R,z,a,c,r0,I=s.symbols('R z a c r0 I',nonzero=True,real=True)
psi=a*(R**2-r0**2)**2+c*R**2*z**2
BR,BP,BZ=2*c*R*z,I/R,-4*a*(R**2-r0**2)-2*c*z**2
p=-(8*a+2*c)*psi
assert s.simplify(s.diff(R*BR,R)/R+s.diff(BZ,z))==0
JR,JP,JZ=-s.diff(BP,z),s.diff(BR,z)-s.diff(BZ,R),s.diff(R*BP,R)/R
assert s.simplify(JP-(8*a+2*c)*R)==0 and JR==0 and JZ==0
assert s.simplify(JP*BZ-JZ*BP-s.diff(p,R))==0
assert s.simplify(JZ*BR-JR*BZ)==0
assert s.simplify(JR*BP-JP*BR-s.diff(p,z))==0
F=BR**2+BP**2+BZ**2;G=s.expand(BR*s.diff(F,R)+BZ*s.diff(F,z))
cross=s.diff(F,z)*s.diff(G,R)-s.diff(F,R)*s.diff(G,z)
at={a:1,c:2,r0:1,I:1,R:1,z:s.Rational(1,2)}
assert s.simplify(G.subs(at))==20
assert s.simplify(cross.subs(at))==-560
records=[]
for prime in [40009,40031]:
    old,x=seed(9,prime);new=MHS(9,prime);xx=new.pack_seed(old,x)
    residual,A=new.evaluate(xx);assert not np.any(residual)
    B=jacobian(old,x,cleared=True)
    ci={(name,k,old.R.mons[m] if name in ('p','B') else m):j for j,(name,lev,k,m) in enumerate(old.cols)}
    ri={(name,k,old.R.mons[m]):j for j,(name,lev,k,m) in enumerate(old.rows)}
    cols=[ci[key] for key in new.columns]
    rows=[]
    for name,k,d in [('E1',0,7),('E1',1,7),('E1',2,7),('E2',0,7),('Q',0,7),('E3',0,8)]:
        rows.extend(ri[name,k,m] for m in new.R.mons if sum(m)<=d)
    assert np.array_equal(A,B[np.ix_(rows,cols)])
    rec=certificate(A,prime);assert rec['rank']==673
    rec.update(prime=prime,L=9,all_matrix_entries_agree=True,entries_checked=int(A.size),all_seed_rows_zero=True)
    records.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k not in ('rows','columns')}),flush=True)
Path('swarm/X25/runs/independent_solovev_audit.json').write_text(json.dumps(records,indent=2)+'\n')
print('SYMBOLIC FORCE BALANCE AND EXACT GUARDS PASSED; ALL JACOBIAN ENTRIES AGREE AT BOTH PRIMES',flush=True)
