"""Real non-Killing angular exponent and nonzero diagonal strain, arbitrary normalized geometry."""
import argparse
from fractions import Fraction as Q
from math import comb
from round_shear import HERE
import sys
sys.path.insert(0,str(HERE.parent/'X79'/'inverse'))
sys.path.insert(0,str(HERE.parent/'X79'/'modes'))
from jordan import Poly,mon,setup,poisson,power,compose,inverse_radius
from jordan_null import integrate,aux
from flint import nmod_mat

def frame(m,ell,b,w,L,u):
    Poly.scalar=staticmethod(Q);Poly.degree=m
    j=m-2
    w2=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    src=-power(w2,j//2)
    if m%2:src*=mon(2,1)
    h1=Poly({(m-i,i):Q((-1)**(i//2)*comb(m,i)) for i in range(0,m+1,2)})
    h2=Poly({(m-i,i):Q((-1)**(i//2)*comb(m,i)) for i in range(1,m+1,2)})
    tops=[h1,h2,Poly(),poisson(m,src)]
    def act(f):return 2*((f.dx().dx()-f.dy().dy())*u+2*w*f.dx().dy())
    col=[act(f) for f in tops]
    col[2]=mon((m-1)*(L+m*b),j)+mon((m-1)*j,j-1,1)
    n=j+1
    rows=[[f.get((j-i,i),Q(0)) for f in col]+[Q(i==k) for k in range(n)] for i in range(n)]
    piv=[]
    for k in range(4):
        i=len(piv);j0=next((r for r in range(i,n) if rows[r][k]),None)
        if j0 is None:continue
        rows[i],rows[j0]=rows[j0],rows[i]
        den=rows[i][k];rows[i]=[c/den for c in rows[i]]
        for r in range(n):
            if r==i:continue
            s=rows[r][k]
            if s:rows[r]=[a-s*b for a,b in zip(rows[r],rows[i])]
        piv.append(k)
    return tops,rows,piv

def build(n,p,ell,b,g,L,w,check=True,u=1):
    params=[Q(v) for v in (ell,b,g,L,w)]
    ell,b,g,L,w=params
    u=Q(u)
    assert ell>b*b and g>0
    frames={m:frame(m,ell,b,w,L,u) for m in range(3,n+1)}
    free=[(m,k) for m,(_,_,pv) in frames.items() for k in range(4) if k not in pv]
    labels=['f','e','h','p']
    names=[labels[k]+str(m) for m,k in free]
    weights=[m-2 for m,k in free]
    cast,gens=setup(names,p)
    controls=dict(zip(free,gens))
    Poly.scalar=staticmethod(cast);Poly.degree=n
    G,lam,wr=map(cast,(g,L,w))
    weight=g*L**2
    A0=u/(1+weight)
    axis_product=((L+2*b)*w+(ell-1)*u)/(1+weight)
    start_y=g*L*axis_product
    W=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    A=mon(A0)+mon(u,1)+mon(start_y,0,1)
    Z=mon(2*w-start_y,1)-mon(u,0,1)
    g,L,weight=G,lam,cast(weight)
    offset=mon(axis_product)
    S=[cast(0)]*n;V=S.copy();S[0]=cast(-ell-1)
    out=[]
    for m,(tops,rows,piv) in frames.items():
        Poly.degree=m;j=m-2
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        def closure():
            T,U,N=aux(W,A,Z)
            return (T.dy()-U.dx()+U*Ri*(1+weight)-N.dy()*(g*L)+Z.dx()*Ri*L
                    -(Z*L+offset)*Ri*Ri*(2+weight)).hom(j)
        T,U,N=aux(W,A,Z)
        A+=integrate(A*Ri*(1+weight)-T*(g*L)+R*N.dx()*G,
                     (Z*L+offset)*Ri*(g*L)-U*(g*L)+R*N.dy()*G,m-1)
        Z+=(-A.dx()-N*G).hom(j).int_y()
        q,r=W.dx(),W.dy()
        sq=(q*q+r*r)*G
        W+=poisson(m,(Ri*q-compose(S,W)*(1+sq)-compose(V,W)*(R*R-1-sq)).hom(j))
        before=closure()
        res=[before.get((j-i,i),cast(0)) for i in range(j+1)]
        ans=[controls.get((m,k),cast(0)) for k in range(4)]
        rhs=[-sum((v*cast(z) for v,z in zip(res,row[4:]) if z),cast(0)) for row in rows]
        for i,k in enumerate(piv):
            ans[k]=rhs[i]-sum((a*cast(z) for t,(a,z) in enumerate(zip(ans,rows[i][:4])) if t not in piv and z),cast(0))
        for k in (0,1,3):
            for (i,l),v in tops[k].items():W+=mon(ans[k]*cast(v),i,l)
        Z+=mon(ans[2],m-1);(V if m%2 else S)[j//2]=ans[3]
        F=closure()
        if check:
            q,r=W.dx(),W.dy();sq=(q*q+r*r)*G
            assert not (W.dx().dx()+W.dy().dy()-Ri*q+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).hom(j)
            T,U,N=aux(W,A,Z)
            # The chosen A integration sets the full y derivative and the free x slice.
            assert not (A.dy()-(Z*L+offset)*Ri*(g*L)+U*(g*L)-R*N.dy()*G).hom(j)
            assert not (A.dx()-A*Ri*(1+weight)+T*(g*L)-R*N.dx()*G).hom(j).get((j,0))
            assert not (Z.dy()+A.dx()+N*G).hom(j)
        res=[F.get((j-i,i),cast(0)) for i in range(j+1)]
        for i,row in enumerate(rows):
            val=sum((v*cast(z) for v,z in zip(res,row[4:]) if z),cast(0))
            if i<len(piv):assert not val
            else:
                assert val==-rhs[i]
                if val:out.append((m,val))
    return names,weights,out

def monomials(d,weights):
    if not weights:return [()]
    return [(i,)+rest for i in range(d//weights[0]+1) for rest in monomials(d-i*weights[0],weights[1:])]

def macaulay(rows,weights,p,D,observed=False,defect=0):
    mons=monomials(D,weights);index={e:i for i,e in enumerate(mons)}
    allrows=[]
    for m,f in rows:
        degree=max(sum(x*y for x,y in zip(e,weights)) for e in f.monoms()) if observed else m-2
        for shift in monomials(D-degree,weights):
            allrows.append({index[tuple(a+b for a,b in zip(e,shift))]:int(c) for e,c in f.terms()})
    M=nmod_mat(len(allrows)+1,len(mons),p)
    for i,row in enumerate(allrows):
        for j,c in row.items():M[i,j]=c
    r=M.rank()
    M[len(allrows),index[(0,)*len(weights)]]=1
    print('D',D,'rows',len(allrows),'columns',len(mons),'rank',r,'augmented',M.rank(),flush=True)
    return r==len(mons)-defect and M.rank()==r

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--point',default='3,1,2,1,0',help='ell,b,g,L,w')
    ap.add_argument('--degrees',default='');ap.add_argument('--observed',action='store_true')
    a=ap.parse_args()
    nm,weights,rows=build(a.n,a.prime,*a.point.split(','))
    print('point',a.point,'free',nm,'weights',weights,flush=True)
    print('rows',[(m,len(f),max(sum(x*y for x,y in zip(e,weights)) for e in f.monoms())) for m,f in rows],flush=True)
    for D in (int(v) for v in a.degrees.split(',') if v):
        if macaulay(rows,weights,a.prime,D,a.observed):break
    print('PASS')
