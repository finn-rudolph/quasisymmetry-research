"""Equivalent one-auxiliary-variable quadratic system via global first-row pivot.
Only guard x*w*(w-1); h=T2-w*k2, t2=nu*T2.
"""
import sympy as s,pickle,json,time
from sympy.polys.rings import ring
start=time.time();d=pickle.load(open('swarm/X28/runs/circular_parametric_normalized.pkl','rb'))
x,P,w,h=s.symbols('x P w h');M=d['matrix'];F=d['F'];A0,B0,C0=M[0]
pivot=s.factor(A0+w*B0);assert s.expand(pivot-48*(w-1))==0,pivot
D=s.QQ.poly_ring(x,w,h);Fp=s.Poly(F,P,domain=D)
assert s.factor(Fp.LC())==9*w**3
R,X,PP,W,H=ring('x,P,w,h',s.QQ)
def clean(expr):
    p=R.from_expr(expr)
    for unit in (X,W,W-1):
        while p:
            quotient,remainder=p.div(unit)
            if remainder:break
            p=quotient
    if p:
        _,p=p.primitive()
        if p.LC<0:p=-p
    return p.as_expr()
polys=[];raw=[]
for i,(A,B,C) in enumerate(M[1:],1):
    anew=A+w*B
    expr=s.expand((pivot*B-anew*B0)*h+pivot*C-anew*C0)
    expr=clean(expr);raw.append(expr)
    reduced=clean(s.Poly(expr,P,domain=D).prem(Fp).as_expr())
    assert s.degree(reduced,h)<=1 and s.degree(reduced,P)<=2
    polys.append(reduced)
    print('row',i,'raw ops',s.count_ops(expr),'reduced ops',s.count_ops(reduced),'time',time.time()-start,flush=True)
obj={'definitions':{'h':'T2-w*k2','k2':'-(B0*h+C0)/(48*(w-1))','t2':'nu*T2'},'guard':'x*w*(w-1)','pivot':str(pivot),'F':str(F),'raw_equations':[str(e) for e in raw],'pressure_reduced_equations':[str(e) for e in polys]}
txt=json.dumps(obj,indent=2);assert len(txt)<2000000
with open('swarm/X28/runs/circular_parametric_linear_system.json','w') as fp:fp.write(txt)
for suffix,eqs in [('linear',raw),('linear_reduced',polys)]:
    out='ring r=0,(sat,h,P,x,w),dp;\nideal I='+',\n'.join(s.sstr(e).replace('**','^') for e in [F]+eqs)+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=slimgb(I);\nsize(G);\nG;\nquit;\n'
    assert len(out)<2000000
    with open('swarm/X28/runs/circular_parametric_'+suffix+'.sing','w') as fp:fp.write(out)
    print('saved',suffix,'bytes',len(out),flush=True)
# Ten row-zero minors suffice under the same global pivot.
red=json.load(open('swarm/X28/runs/circular_parametric_reduced_pressure.json'))
small=[s.sympify(row['polynomial']) for row in red['rows'] if row['indices'][0]==0]
assert len(small)==10
out='ring r=0,(sat,x,P,w),dp;\nideal I='+',\n'.join(s.sstr(e).replace('**','^') for e in [F]+small)+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=slimgb(I);\nsize(G);\nG;\nquit;\n'
with open('swarm/X28/runs/circular_parametric_ten_minors.sing','w') as fp:fp.write(out)
print('saved ten-minor ideal bytes',len(out),'COMPLETE',time.time()-start,flush=True)
