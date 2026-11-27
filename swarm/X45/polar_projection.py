# Last updated 2026-11-27 00:55 by X45
"""Early KP wall equations as an affine system in fourth- and third-jet entries."""
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights
from audit import LANE, P
import sys

a,_=weights.read_input(LANE/'scratch/wall/PK1.ms')
ns=a.variables
ctx=nmod_mpoly_ctx.get(ns,P,Ordering.degrevlex)
v=dict(zip(ns,ctx.gens()))
fs=sorted([ctx.from_dict(f) for f in a.polys[:-2]],key=len)
ia,ib=(ns.index(n) for n in ('e4_2','e3_1'))
u,vb=v['e4_2'],v['e3_1']
def atzero(f,j):
    return ctx.from_dict({m:c for m,c in f.to_dict().items() if not m[j]})
aff=[]
for f in fs:
    if f.degrees()[ia]<=1 and f.degrees()[ib]<=1:
        c=atzero(atzero(f,ia),ib)
        aa=atzero(f.derivative(ia),ib)
        bb=atzero(f.derivative(ib),ia)
        ab=f.derivative(ia).derivative(ib)
        assert f==c+aa*u+bb*vb+ab*u*vb
        print('early row',len(f),[(len(g),g.total_degree()) for g in (c,aa,bb,ab)],flush=True)
        aff.append((c,aa,bb,ab))
guard=ctx.from_dict(a.polys[-1]).derivative(ns.index('zg1'))
for c,aa,bb,ab in aff:
    for name,f in [('u',aa),('b',bb),('ub',ab)]:
        if f:
            print(name,len(f),'factors',[(str(g) if len(g)<12 else len(g),j) for g,j in f.factor()[1]],
                  'kappa divisor',not divmod(f,guard)[1],flush=True)

# Successive pivots are respectively kappa and hs*kappa, both units on R2.
from qslib import msolve
import pickle

h,s=v['ph'],v['ps']
z=guard*pow(int(guard.leading_coefficient()),-1,P)
keep=[ns.index(n) for n in ('ph','ps')]
def strip(f):
    if not f:
        return f
    exps=[min(m[j] for m in f.monoms()) if j in keep else 0 for j in range(len(ns))]
    f=f/ctx.from_dict({tuple(exps):1})
    while f:
        q,r=divmod(f,z)
        if r:
            break
        f=q
    return f

def eliminate(rows,i):
    f,*rest=rows
    pivot=f.derivative(i)
    assert len(strip(pivot))==1 and strip(pivot).is_constant()
    print('unit pivot',ns[i],pivot,flush=True)
    top=-atzero(f,i)
    def subst(x):
        co={}
        deg=x.degrees()[i]
        if deg<=0:
            return x
        for m,c in x.to_dict().items():
            j=m[i]
            co.setdefault(j,{})[m[:i]+(0,)+m[i+1:]]=c
        return strip(sum(ctx.from_dict(f)*top**j*pivot**(deg-j) for j,f in co.items()))
    return [g for x in rest if (g:=subst(x))]

res=eliminate(eliminate(fs,ib),ia)
print('structural R2 projection terms, degrees',[(len(g),g.total_degree()) for g in res],flush=True)
for g in res[:4]:
    print('row',g.degrees(),'factors',[(str(q) if len(q)<14 else len(q),j) for q,j in g.factor()[1]],flush=True)
used=('e3_2','e3_3','e4_4','ph','ps')
path=LANE/'scratch'/'wall_polar_3jet.ms'
inp=msolve.write_input(path,res,P,used,guards=[h*s*z])
print('input',inp.sha256,inp.nbytes,flush=True)
with (LANE/'scratch'/'r2_proj.pkl').open('wb') as cache:
    pickle.dump((ns,[f.to_dict() for f in res],z.to_dict()),cache)
if '--test' in sys.argv:
    ans=msolve.run_msolve(path,mode='g1',linalg=44,threads=4,timeout=42,max_rss_gb=2.6)
    print('direct projected test',ans.summary(),ans.input_sha256,flush=True)
