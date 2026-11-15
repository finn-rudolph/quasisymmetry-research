"""Independent sparse replay of unrestricted nonzero-mode certificates."""
import ast
import json
from pathlib import Path
import sympy as s

c, la = s.symbols('c la')
N = 4
columns = [(k,i,d-i) for k in range(3) for d in range(N+1) for i in range(d+1)]
columns.sort(key=lambda t:(-t[1]-t[2],t[0],-t[1]))
rows = [(eq,d-j,j) for eq in range(4) for d in range(N) for j in range(d+1)]
row_index = {entry:i for i,entry in enumerate(rows)}
P = lambda expr:s.Poly(expr,c,la,domain=s.QQ)
zero=P(0)
M={}

def mul(a,b):
    out={}
    for (i,j),av in a.items():
        for (k,l),bv in b.items():
            out[(i+k,j+l)]=out.get((i+k,j+l),0)+av*bv
    return out

def scale(a,t):
    return {ij:t*v for ij,v in a.items()}

def term(eq,field,coef,deriv=None):
    for col,(k,i,j) in enumerate(columns):
        if k!=field: continue
        power=[i,j]; dfactor=1
        if deriv is not None:
            dfactor=power[deriv]
            if dfactor==0:continue
            power[deriv]-=1
        for (u,v),value in coef.items():
            ii,jj=power[0]+u,power[1]+v
            if ii+jj>=N:continue
            pos=(row_index[(eq,ii,jj)],col)
            M[pos]=M.get(pos,zero)+P(dfactor*value)

one={(0,0):1};R={(0,0):1,(1,0):1}
q={(1,0):8,(2,0):12,(3,0):4,(0,2):2*c,(1,2):2*c}
r={(0,1):2*c,(1,1):4*c,(2,1):2*c}
Rq,Rr=mul(R,q),mul(R,r)
# Components a,b,w. Cylindrical equations multiplied by R, I=1.
term(0,0,R,0);term(0,2,R,1);term(0,0,one);term(0,1,scale(one,la))
term(1,0,scale(Rr,2),0);term(1,1,R,0);term(1,1,scale(one,-1))
term(1,0,scale(one,la));term(1,0,scale(Rq,-1),1);term(1,2,scale(Rq,-1),0)
term(2,1,Rr,0);term(2,1,scale(r,-1));term(2,0,scale(r,la))
term(2,0,scale(one,2));term(2,1,scale(one,2*la));term(2,1,scale(Rq,-1),1)
term(2,2,scale(q,-la))
term(3,0,Rr,1);term(3,2,Rr,0);term(3,1,R,1);term(3,2,scale(one,la))
term(3,2,scale(Rq,-2),1)
assert len(rows)==40 and len(columns)==45
base=Path(__file__).parent/'runs'

def replay(name,key):
    data=json.loads((base/name).read_text())
    assert data['degree']==N
    assert data['rows']==[list(t) for t in rows]
    assert data['columns']==[list(t) for t in columns]
    checked=[]
    for cert in data['certificates']:
        weights=[P(s.sympify(w,locals={'c':c,'la':la})) for w in cert['weights']]
        assert len(weights)==40
        values=cert[key]
        if isinstance(values,dict):
            expected={ast.literal_eval(k):P(s.sympify(v,locals={'c':c,'la':la}))
                      for k,v in values.items()}
        else:
            expected={(k,0,0):P(s.sympify(v,locals={'c':c,'la':la})) for k,v in enumerate(values)}
        sums=[zero for _ in columns]
        for (row,col),coef in M.items():sums[col]+=weights[row]*coef
        for col,entry in enumerate(columns):assert sums[col]==expected.get(entry,zero)
        checked.append(expected)
    return checked

full=replay('nonzero_modes_D4_p-1.json','value_coefficients')
assert len(full)==3
Q=full[0][(0,0,0)]
assert full[1][(1,0,0)]==P(la)*Q and full[2][(2,0,0)]==P(la)*Q
Qla=s.Poly(Q.as_expr(),la,domain=s.QQ.poly_ring(c))
Pla=Qla.exquo(s.Poly(la**2+1,la,domain=s.QQ.poly_ring(c)))
assert Pla.degree()==12
assert all(power[0]%2==0 for power,coefficient in Pla.terms())
assert s.factor(2415919104*Pla.nth(12))==-16*(c-4)**2
assert s.simplify(2415919104*Pla.nth(10).subs(c,4))==-1
normal=replay('nonzero_normal_D4.json','value_row')
assert len(normal)==4
assert normal[0]=={(0,0,0):P(2),(1,0,0):P(2*la),(2,0,0):P(0)}

answer={'shape':[40,45],'assembly':'independent expanded cylindrical monomial shifts',
        'full_certificates':len(full),'normal_certificates':len(normal),
        'total_column_identities_verified':45*(len(full)+len(normal)),
        'P_degree_in_lambda_squared':6,
        'scaled_P_top_coefficient':str(-16*(c-4)**2),
        'scaled_P_next_coefficient_at_c4':-1,
        'parity_restriction':False,'rank_recomputed':False}
(base/'nonzero_modes_independent_audit.json').write_text(json.dumps(answer,indent=2)+'\n')
print(json.dumps(answer,sort_keys=True),flush=True)
