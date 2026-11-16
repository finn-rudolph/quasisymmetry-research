"""Fifth-order numerical consistency at the certified new fourth-order point.

All coefficients are computed as exact rationals at rounded 50/70-digit
parameters; hence the limiting algebraic-point conclusion is numerical.
"""
import sys,json,time
from pathlib import Path
import sympy as s
import mpmath as mp
from flint import fmpq
from pressure_ellipse_class import EngineEllipse
from engine_g0_5 import EngineG05

digits=int(sys.argv[1]) if len(sys.argv)>1 else 50
mp.mp.dps=digits+25;OUT=Path('swarm/X31/runs')
point=json.loads((OUT/'pressure_fourth_candidate_cert.json').read_text())['center']
av,rv,xv=[mp.mpf(point[n]) for n in ['A','r','x']]
ov=mp.sqrt(xv);jv=rv*ov;nv=2*ov
A,J,om,nu=s.symbols('A J om nu')
profiles={}
d3=json.loads((OUT/'pressure_frequency_solutions.json').read_text())
d4=json.loads((OUT/'pressure_frequency_double.json').read_text())
for group in ['Q2','Q3']:
    for name,expr in d3[group].items():
        profiles[name]=s.lambdify((A,J,om,nu),s.sympify(expr),'mpmath')(av,jv,ov,nv)
for name,expr in d4['solutions'].items():
    profiles[name]=s.lambdify((A,J,om),s.sympify(expr),'mpmath')(av,jv,ov)
profiles.update(A=av,om=ov,nu=nv,I2=jv+ov*av,D=mp.mpf(1),c21=mp.mpf(0),c03=mp.mpf(0))
def rational(val):
    q=s.Rational(mp.nstr(val,digits));return fmpq(int(q.p),int(q.q))
values={name:rational(val) for name,val in profiles.items()}
values['nu']=2*values['om'];values['nui']=1/values['nu'];values['omi']=1/values['om']

class EnginePoint5(EngineEllipse):
    def __init__(self):super().__init__(frequency=True,D_one=True,fifth=True)
    def red(self,p):
        while True:
            old=p
            p=super().red(p).subs(values)
            if p==old:return p
    Bforms=EngineG05.Bforms
    Tinv4=EngineG05.Tinv4
    setB=EngineG05.setB

t0=time.monotonic();E=EnginePoint5();E.setB();E.first_order()
conditions={}
for n in [2,3,4,5]:
    c,q=E.level(n)
    conditions[n]=[(f'C{n}{i}',c[i]) for i in range(2,n)]+[(f'Q{n}',q)]
    print('level',n,'terms',[len(p) for name,p in conditions[n]],'seconds',time.monotonic()-t0,flush=True)
new=['g50','g41','g32','g23','g14','g05','j4','I6']
def mpq(v):return mp.mpf(int(v.p))/int(v.q)
for n in [2,3,4]:
    err=mp.mpf(0)
    for name,p in conditions[n]:
        for coeff in E.collect(p).values():
            err=max(err,max((abs(mpq(c)) for m,c in coeff.to_dict().items()),default=mp.mpf(0)))
    print('lower max coefficient',n,mp.nstr(err,10),flush=True)
rows=[];labels=[]
for name,p in conditions[5]:
    for key,coeff in sorted(E.collect(p).items()):
        row=[mp.mpf(0)]*9
        for powers,c in coeff.to_dict().items():
            nonzero=[(nm,powers[E.idx[nm]]) for nm in new if powers[E.idx[nm]]]
            assert sum(powers)==sum(v for _,v in nonzero)
            assert not nonzero or len(nonzero)==1 and nonzero[0][1]==1
            slot=new.index(nonzero[0][0]) if nonzero else 8
            row[slot]+=mpq(c)
        rows.append(row);labels.append([name,*key])
M=mp.matrix([r[:-1] for r in rows]);rhs=mp.matrix([-r[-1] for r in rows])
profile_free=[{'label':label,'constant':mp.nstr(row[-1],30)} for label,row in zip(labels,rows)
              if all(v==0 for v in row[:-1]) and abs(row[-1])>mp.mpf('1e-20')]
print('profile-free fifth rows',json.dumps(profile_free),flush=True)
U,S,V=mp.svd_r(M);cut=max(S)*mp.mpf(10)**(-digits//2)
rank=sum(v>cut for v in S)
y=U.T*rhs;z=mp.matrix(8,1)
for i in range(8):z[i]=y[i]/S[i] if S[i]>cut else 0
solution=V.T*z;res=M*solution-rhs
result={'digits':digits,'rows':len(rows),'rank':rank,'rhs_norm':mp.nstr(mp.norm(rhs),30),
        'residual_norm':mp.nstr(mp.norm(res),30),'singular_values':[mp.nstr(v,15) for v in S],
        'profile_free_rows':profile_free,'seconds':time.monotonic()-t0,
        'evidence':'numerical at rounded high-precision certified point'}
print(json.dumps(result),flush=True)
(OUT/f'pressure_new_fifth_{digits}.json').write_text(json.dumps(result,indent=2)+'\n')
