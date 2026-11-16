"""Independent general-jet audit and fourth-order obstruction at rational new point."""
import sys
sys.path.insert(0,'swarm/M23')
from engine_p import EngineP
from pressure_ellipse_class import EngineEllipse
from flint import fmpq
import sympy as s
import time,json
from pathlib import Path

POINT={'A':2,'om':2,'omi':fmpq(1,2),'nu':1,'nui':1,'D':1,'I2':-2,
       'b20':fmpq(5,4),'b02':fmpq(-1,4),'b11':0,'pp':-4,
       'c30':fmpq(-5,48),'c12':fmpq(-31,16),'c21':0,'c03':0,
       'j2':-15,'I4':fmpq(-77,4)}
class EnginePoint(EngineEllipse):
    def __init__(self):
        super().__init__(frequency=True,D_one=True)
    def red(self,p):
        while True:
            old=p
            p=super().red(p).subs(POINT)
            if p==old:return p

t0=time.monotonic()
E=EnginePoint();E.setB();E.first_order()
assert E.terminal(2)==0
_,q2=E.level(2);c3,q3=E.level(3)
assert q2==0 and c3[2]==0 and q3==0
print('SPECIALIZED_ENGINE_EXACT_THIRD_ORDER_PASS',flush=True)

# Independent restriction of M23's general (kappa,P,T)-jet engine.
G=EngineP();G.setB();G.first_order();_,Gq2=G.level(2);Gc3,Gq3=G.level(3)
k,L,w=[E.g[n] for n in ['k0','L','k1']]
P=[E.red(w*L/2)];T=[E.red(2-L*L)]
for _ in range(G.kmax):
    P.append(E.dphi(P[-1]));T.append(E.dphi(T[-1]))
mapping={n:E.g[n] for n in G.names if n in E.g}
mapping.update({f'P{i}':P[i] for i in range(G.kmax+1)})
mapping.update({f'T{i}':T[i] for i in range(G.kmax+1)})
def restrict(poly):
    poly=G.subs(poly,{k:v for k,v in POINT.items() if k in G.g})
    out=E.zero
    for exponents,c in poly.to_dict().items():
        term=E.one*c
        for n,power in zip(G.names,exponents):
            if power:term=E.red(term*mapping[n]**int(power))
        out+=term
    return E.red(out)
for name,p in [('Q2',Gq2),('C3',Gc3[2]),('Q3',Gq3)]:
    assert restrict(p)==0
    print('GENERAL_JET_ENGINE_EXACT_'+name+'_PASS',flush=True)

c4,q4=E.level(4)
z={n:s.Symbol(n) for n in E.names}
rows=[];labels=[]
for name,poly in [('C42',c4[2]),('C43',c4[3]),('Q4',q4)]:
    for key,p in sorted(E.collect(poly).items()):
        expr=s.sympify(str(p),locals=z)
        if expr:
            labels.append((name,key));rows.append(expr)
vs=[z[n] for n in ['e40','e31','e22','e13','e04','pp2']]
M,b=s.linear_eq_to_matrix(rows,vs)
print('FOURTH_ORDER_RANKS',M.rank(),M.row_join(b).rank(),'rows',len(rows),flush=True)
assert M.row_join(b).rank()>M.rank()
cert=None
for null in M.T.nullspace():
    obstruction=(null.T*b)[0]
    if obstruction:
        cert={'weights':[str(x) for x in null],'obstruction':str(obstruction),
              'labels':labels,'rows':[str(x) for x in rows],'unknowns':[str(x) for x in vs]}
        assert null.T*M==s.zeros(1,len(vs))
        print('EXACT_FOURTH_ORDER_OBSTRUCTION',obstruction,flush=True)
        break
assert cert
Path('swarm/X31/runs/pressure_point_fourth_certificate.json').write_text(json.dumps(cert,indent=2))
print('seconds',time.monotonic()-t0,flush=True)
