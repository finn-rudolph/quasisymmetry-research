"""Normalize nu-sign parity and export all quadratic augmented minors.
No second-order pivot divisor is removed; guard only x*w*(w-1), x=nu^2.
"""
import sympy as s,pickle,json,time,itertools
from sympy.polys.rings import ring
start=time.time();raw=pickle.load(open('swarm/X28/runs/circular_parametric_obstruction.pkl','rb'))
nu,P,z,x,w=s.symbols('nu P z x w')

def norm_row(exprs):
    ee=[s.cancel(e.subs(z,nu*w)) for e in exprs]
    dd=s.lcm([s.denom(e) for e in ee])
    pp=[s.Poly(s.cancel(e*dd),nu,P,w) for e in ee]
    powers=[mon[0] for po in pp for mon,c in po.terms() if c]
    shift=min(powers)
    assert all((p-shift)%2==0 for p in powers),(shift,set(powers))
    out=[]
    for po in pp:
        out.append(s.Add(*(c*x**((a-shift)//2)*P**b*w**cdeg for (a,b,cdeg),c in po.terms())))
    return out,dd,shift
Frow,denF,shiftF=norm_row([raw['F']]);F=Frow[0]
assert shiftF==3,shiftF
mat=[];meta=[]
for i,line in enumerate(raw['matrix']):
    row,den,shift=norm_row([line[0],nu*line[1],line[2]])
    mat.append(row);meta.append({'row':i,'clearing_denominator':str(den),'nu_power_removed':shift})
    print('normalized row',i,'ops',[s.count_ops(e) for e in row],'shift',shift,'time',time.time()-start,flush=True)
R,X,PP,W=ring('x,P,w',s.QQ)
M=[[R.from_expr(e) for e in row] for row in mat]
f=R.from_expr(F)
guard=X*W*(W-1)
def remove_units(p):
    for unit in (X,W,W-1):
        while p:
            q,r=p.div(unit)
            if r:break
            p=q
    if p:
        _,p=p.primitive()
        if p.LC<0:p=-p
    return p
f=remove_units(f)
minors=[];indices=[]
for ids in itertools.combinations(range(6),3):
    a,b,c=[M[i] for i in ids]
    d=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
    d=remove_units(d)
    indices.append(ids);minors.append(d)
    print('minor',ids,'monomials',len(d),'degrees',d.degrees(),'time',time.time()-start,flush=True)
obj={'parameters':['x','P','w'],'definitions':{'x':'nu**2','w':'z/nu','second_torsion':'t2=nu*T2'},'guard':'x*w*(w-1)','F':str(f.as_expr()),'rows':raw['labels'],'matrix':[[str(e) for e in row] for row in mat],'row_scalings':meta,'minors':[{'rows':list(ids),'polynomial':str(d.as_expr())} for ids,d in zip(indices,minors)]}
text=json.dumps(obj,indent=2);assert len(text)<2000000,len(text)
with open('swarm/X28/runs/circular_parametric_normalized.json','w') as fp:fp.write(text)
print('normalized JSON bytes',len(text),flush=True)
polys=[f]+[d for d in minors if d]
sing='ring r=0,(sat,x,P,w),dp;\nideal I='+',\n'.join(str(d.as_expr()).replace('**','^') for d in polys)+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=std(I);\nsize(G);\nG;\nquit;\n'
assert len(sing)<2000000,len(sing)
with open('swarm/X28/runs/circular_parametric_normalized.sing','w') as fp:fp.write(sing)
with open('swarm/X28/runs/circular_parametric_normalized.pkl','wb') as fp:pickle.dump({'F':f.as_expr(),'matrix':mat,'minors':[d.as_expr() for d in minors],'indices':indices,'meta':meta},fp)
print('Singular bytes',len(sing),'COMPLETE',time.time()-start,flush=True)
