"""Exact new-family fifth coefficients and interval obstruction at its sole real fourth point."""
from pressure_ellipse_class import EngineEllipse
from engine_g0_5 import EngineG05
from flint import arb,ctx,fmpq_mpoly
import sympy as s,json,time,sys
from pathlib import Path

class EngineDouble5(EngineEllipse):
    def __init__(self):super().__init__(frequency=True,D_one=True,fifth=True)
    def red(self,p):
        while True:
            old=p;p=super().red(p)
            p=divmod(p,self.g['nu']-2*self.g['om'])[1]
            p=divmod(p,self.g['nui']-self.g['omi']/2)[1]
            if p==old:return p
    Bforms=EngineG05.Bforms
    Tinv4=EngineG05.Tinv4
    setB=EngineG05.setB

OUT=Path('swarm/X31/runs');t0=time.monotonic()
E=EngineDouble5();audit='--audit' in sys.argv
if audit:
    chosen={key:fmpq_mpoly(expr,E.ctx) for key,expr in json.loads((OUT/'pressure_fifth_exact_coefficients.json').read_text()).items()}
else:
    E.setB();E.first_order()
    for n in [2,3,4,5]:
        c,q=E.level(n)
        print('level',n,'terms',[len(v) for v in c],len(q),'seconds',time.monotonic()-t0,flush=True)
    chosen={'C52_k4':E.collect(c[2]).get((4,0),E.zero),
            'C53_k3w':E.collect(c[3]).get((3,1),E.zero),
            'C54_k4':E.collect(c[4]).get((4,0),E.zero),
            'Q5_k4':E.collect(q).get((4,0),E.zero)}
new=['g50','g41','g32','g23','g14','g05','j4','I6']
for key,p in chosen.items():
    assert all(p.degrees()[E.idx[n]]<=0 for n in new)
    print('selected',key,'terms',len(p),flush=True)
if not audit:
    (OUT/'pressure_fifth_exact_coefficients.json').write_text(json.dumps({k:str(p) for k,p in chosen.items()},indent=2))

ctx.dps=100
point=json.loads((OUT/'pressure_fourth_candidate_cert.json').read_text())
av,rv,xv=[arb(point['center'][n])+arb(0,arb(point['radius'])) for n in ['A','r','x']]
ov=xv.sqrt();jv=rv*ov;nv=2*ov
A,J,om,nu=s.symbols('A J om nu')
def evaluate_expr(expr,variables,values):
    num,den=s.fraction(s.cancel(expr))
    def poly(p):
        ans=arb(0)
        for powers,c in s.Poly(p,*variables).terms():
            term=arb(int(c.p))/int(c.q)
            for val,k in zip(values,powers):
                if k:term*=val**k
            ans+=term
        return ans
    return poly(num)/poly(den)
vals={'A':av,'om':ov,'omi':1/ov,'nu':nv,'nui':1/nv,'D':arb(1),
      'I2':jv+ov*av,'c03':arb(0),'c21':arb(0)}
d3=json.loads((OUT/'pressure_frequency_solutions.json').read_text())
d4=json.loads((OUT/'pressure_frequency_double.json').read_text())
for group in ['Q2','Q3']:
    for name,expr in d3[group].items():
        vals[name]=evaluate_expr(s.sympify(expr),(A,J,om,nu),(av,jv,ov,nv))
for name,expr in d4['solutions'].items():
    vals[name]=evaluate_expr(s.sympify(expr),(A,J,om),(av,jv,ov))
result={}
for key,p in chosen.items():
    ans=arb(0)
    for powers,c in p.to_dict().items():
        term=arb(int(c.p))/int(c.q)
        for name,power in zip(E.names,powers):
            if power:term*=vals[name]**int(power)
        ans+=term
    assert ans>0 or ans<0
    result[key]=str(ans)
print('intervals',json.dumps(result),flush=True)
(OUT/('pressure_fifth_exact_audit_certificate.json' if audit else 'pressure_fifth_exact_certificate.json')).write_text(json.dumps({'values':result,'box_source':'pressure_fourth_candidate_cert.json','certified':True,'seconds':time.monotonic()-t0},indent=2)+'\n')
print('CERTIFIED_NEW_FAMILY_FIFTH_ORDER_OBSTRUCTION',time.monotonic()-t0,flush=True)
