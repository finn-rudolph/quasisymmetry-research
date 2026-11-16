"""Real-domain reduction using t=A^2, y=A I2^2, z=nu/(A I2).

The new H equation is linear in t; its constant term is strictly negative
for y>0. Thus its t coefficient cannot vanish on the requested real class.
"""
import sympy as s,json
A,x,r,t,y,z=s.symbols('A x r t y z')
d=json.load(open('swarm/X31/runs/fifth_reduced.json'))['polynomials']
F,D,H,J=[s.sympify(d[n]) for n in ('F','D','H','J')]
H=s.cancel(-H/(A*x))
out=[]
for f,div in [(F,1),(D,1/A),(H,1),(J,1/A)]:
    p=s.Poly(s.expand((f/div).subs({x:y/A,r:A*z})),A)
    q=0
    for (e,),c in p.terms():
        assert e%2==0
        q+=c*t**(e//2)
    out.append(s.expand(q))
F,D,H,J=out
ht=s.expand(H).coeff(t);h0=H.subs(t,0)
assert s.expand(h0+4*(2*y+3*(z*y)**2-3*z*y+3))==0
print('H_t =',s.factor(ht),'H_0 =',s.factor(h0),flush=True)
res=[]
for name,f in [('F',F),('D',D),('J',J)]:
    rr=s.factor(s.resultant(H,f,t))
    print('resultant',name,rr,flush=True)
    res.append(rr)
json.dump({'variables':['t','y','z'],'F':str(F),'D':str(D),'H':str(H),'J':str(J),'ht':str(ht),'h0':str(h0),'resultants':[str(f) for f in res]},open('swarm/X31/runs/fifth_scale.json','w'),indent=2)
sat=s.Symbol('sat')
ideal=res+[sat*y*z*ht-1]
def sing(p):return str(s.expand(p)).replace('**','^')
for prime in (0,32003,65521):
    txt=f'ring R={prime},(sat,y,z),dp;\nideal I='+','.join(sing(f) for f in ideal)+';\noption(redSB);\nideal G=std(I);\nG;\nquit;\n'
    open(f'swarm/X31/runs/fifth_scaled_{prime}.sing','w').write(txt)
