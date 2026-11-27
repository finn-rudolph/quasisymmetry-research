# Last updated 2026-11-27 01:00 by X45
"""Compute the e5_1 polar direction after the augmented rank-14 stage-nine solve."""
import sys
import pickle
from audit import load, parts, PIVOTS, LAST, LANE
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import _coeffs_in
names,ctx,rows,om=load()
v,F,kap,p3,p5,dk,dl,cf=parts(names,ctx,rows,om)
g,h,s=(v[n] for n in ('pg','ph','ps'))
j5=names.index('e5_1')
lowcol=lambda f: f.derivative(j5)
assert all(not lowcol(f.derivative(j)) for f in F for j,n in enumerate(names)
           if n.startswith(("e6_","e7_","e8_","e9_")))
assert all(f.degrees()[j5]<=1 for f in F+list(rows.values()))
print("F is affine in e5_1, with no product of e5_1 and a high coordinate, for all g.",flush=True)
labs=[lab for lab,_ in PIVOTS]+[LAST,(8,(1,2,1))]
labs+=sorted(set(k for k in rows if k[0]<10)-set(labs))
cols=[n for _,n in PIVOTS]
a,b,c,d=(v[f'e3_{j}'] for j in range(4))
X=h*b+5*h*c-18*s*a-d
table=[]
for lab in labs:
    f=rows[lab]
    table.append([cf(f.derivative(names.index(n))) for n in cols]+
        [ctx.constant(int(lab==LAST)),cf(dl(f),1),cf(lowcol(f))])
for f,alpha in zip(F,(0,0,1200,-4800*(h+2*s),-400*cf(om))):
    delta=kap*dk(f)-30*g*dl(f)
    table.append([cf(f.derivative(names.index(n))) for n in cols]+
        [cf(dk(f),1)/30,-(cf(delta,2)+alpha*X)/30,cf(lowcol(f))])
assert all(not f.derivative(j5) for row in table for f in row)
den=ctx.constant(1)
for j in range(14):
    m=table[j][j]
    assert m
    if j==13:
        U=-table[j][14]/m
        assert U==-kap/30
        print('U slope',U.factor(),flush=True)
    for i in range(j+1,len(table)):
        for k in range(j+1,15):
            table[i][k],rem=divmod(m*table[i][k]-table[i][j]*table[j][k],den)
            assert not rem
    den=m

ids=[names.index(n) for n in ('ph','ps')]
def strip_units(f):
    if not f:
        return f
    exps=[min(e[j] for e in f.monoms()) if j in ids else 0 for j in range(len(names))]
    return f/ctx.from_dict({tuple(exps):1})
# Substitution over the two parameter units using four triangular level <=6 equations.
targets=('e3_0','e4_3','e4_0','e4_1')
small=[cf(f) for (n,_),f in rows.items() if n<=6]
stage=[row[-1] or ctx.constant(0) for row in table[14:]]
for name in targets:
    i=names.index(name)
    found=next((f for f in small if f.degrees()[i]==1 and len(strip_units(f.derivative(i)))==1
                and strip_units(f.derivative(i)).is_constant()),None)
    if found is None:
        continue
    small.remove(found)
    pv=found.derivative(i)
    top=-(found-v[name]*pv)
    def subst(f):
        d=f.degrees()[i]
        if d<0:
            return f
        if not d:
            return f
        c=_coeffs_in(f,i,ctx)
        return strip_units(sum(a*pv**(d-k)*top**k for k,a in c.items()))
    stage=list(map(subst,stage))
    small=list(map(subst,small))
    print('early pivot',name,pv,flush=True)
for lab,f in zip(labs[14:]+['F1','F2','F3','F4','H'],stage):
    fac=f.factor()[1] if f else []
    print(lab,[(str(a) if len(a)<17 else (len(a),a.total_degree()),j) for a,j in fac],flush=True)

critical=[f for lab,f in zip(labs[14:]+['F1','F2','F3','F4','H'],stage)
          if lab in [(9,(0,4,1)), 'F3', 'F4']]
assert len(critical)==3
print('critical slopes use',sorted({n for f in critical for n,k in zip(names,f.degrees()) if k>0}))
with (LANE/'scratch/low_pole_slopes.pkl').open('wb') as file:
    pickle.dump((names,[f.to_dict() for f in critical]),file)
