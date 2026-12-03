"""Shape bidegrees of the g^49 coefficient of a fixed 69-square Macaulay minor."""
from collections import defaultdict
from math import lcm
from time import monotonic
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpz_mpoly_ctx,fmpz_mat,fmpq_mat,nmod_mat,nmod_poly,fmpq

def endpoint(eqs,sources,offset,ii,cols,p,exact_grid,high=False,benchmark=0,reference=0):
    size=len(cols)
    syms=[defaultdict(dict) for _ in eqs]
    for fi,(_,_,ff) in enumerate(eqs):
        for (ell,h,v,s,t,g),c in ff.terms():
            syms[fi][(int(h),int(v),int(s),int(g))][(int(ell),int(t))]=c
    ctx=fmpz_mpoly_ctx.get(('ell','t'))
    polys=[ctx.constant(0)];lookup={():0}
    layers=[np.zeros((size,size),dtype=np.int32) for _ in range(1 if high else 2)]
    scale=1
    for i,r in enumerate(ii):
        fi,i0,j0,k0=sources[r]
        polys0=[]
        for off,layer in enumerate(layers):
            for j,(h,v,s) in enumerate(cols):
                f=syms[fi].get((h-i0,v-j0,s-k0,int(offset[i,j])+off),{})
                polys0.append((layer,j,f))
        di=lcm(*(int(c.q) for _,_,f in polys0 for c in f.values()))
        assert di%p
        scale=(scale*di)%p
        for layer,j,f in polys0:
            key=tuple(sorted((m,int(c*di)) for m,c in f.items()))
            if key not in lookup:
                lookup[key]=len(polys);polys.append(ctx.from_dict(dict(key)))
            layer[i,j]=lookup[key]
    print('integer entry polynomials',len(polys),flush=True)
    # Every term in the first derivative contains one C1 entry and a (size-1)-minor of C0.
    bs=[]
    for dim in (0,1,2):
        degrees=[max((sum(m) if dim==2 else m[dim] for m,c in poly.terms()),default=-10000)
                 for poly in polys]
        blocks=[np.array(degrees,dtype=np.int32)[aa] for aa in layers]
        d0=blocks[0]
        if high:
            ix,jx=linear_sum_assignment(d0,maximize=True)
            bs.append(int(sum(d0[ix,jx])));continue
        d1=blocks[1];upper=-10000
        for i,j in np.argwhere(d1>=0):
            co=np.delete(np.delete(d0,i,0),j,1)
            ix,jx=linear_sum_assignment(co,maximize=True)
            upper=max(upper,int(d1[i,j]+sum(co[ix,jx])))
        bs.append(upper)
    print('universal derivative degree bounds ell,t,total',bs,flush=True)
    # Derivative as a rank-one adjugate contraction. A modulus-singular pivot uses another pivot.
    def mod_derivative(e,t):
        values=[int(poly(e,t))%p for poly in polys]
        blocks=[np.array(values,dtype=np.int64)[layer] for layer in layers]
        a=blocks[0];A=nmod_mat(a.tolist(),p)
        if high:return int(A.det())
        b=blocks[1]
        uz,ur=A.nullspace()
        if ur>=2:return 0
        assert ur==1
        vz,vr=A.transpose().nullspace();assert vr==1
        u=np.array([int(uz[j,0]) for j in range(size)],dtype=np.int64)
        v=np.array([int(vz[j,0]) for j in range(size)],dtype=np.int64)
        i=int(np.nonzero(v)[0][0]);j=int(np.nonzero(u)[0][0])
        minor=nmod_mat(np.delete(np.delete(a,i,0),j,1).tolist(),p).det()
        return ((-1)**(i+j)*int(minor)*int(v@(b@u%p))*pow(int(v[i]*u[j]),-1,p))%p
    assert mod_derivative(3,1)==scale*reference%p
    def differences(ys):
        co=[]
        while ys:
            co.append(ys[0]);ys=[(b-a)%p for a,b in zip(ys,ys[1:])]
        return co
    modular_degrees=[]
    for dim,B in enumerate(bs):
        arg=(lambda x:(x,1)) if dim==0 else ((lambda x:(3,x)) if dim==1 else (lambda x:(3+2*x,1+3*x)))
        ys=[mod_derivative(*arg(x)) for x in range(B+1)]
        co=differences(ys)
        modular_degrees.append(max(i for i,v in enumerate(co) if v))
        print('modular axis',dim,'actual degree',modular_degrees[-1],'universal bound',B,flush=True)
    def exact_eval(e,t):
        values=[int(poly(e,t)) for poly in polys]
        a=fmpz_mat([[values[j] for j in row] for row in layers[0]])
        if high:return a.det()
        z,r=a.nullspace()
        if r>=2:return 0
        assert r==1
        u=fmpz_mat(size,1,[z[i,0] for i in range(size)])
        j=next(j for j in range(size) if u[j,0])
        b=fmpz_mat([[values[jj] for jj in row] for row in layers[1]])
        bu=b*u
        for i in range(size):a[i,j]=bu[i,0]
        out,rem=divmod(a.det(),u[j,0]);assert not rem
        return out
    if benchmark:
        start=monotonic()
        for j in range(benchmark):
            e,t=12+(j%18),6+(7*j%59)
            assert int(exact_eval(e,t))%p==mod_derivative(e,t)
        print('exact benchmark points',benchmark,'seconds',round(monotonic()-start,3),flush=True)
    if exact_grid:
        be,bt,_=bs
        tables=[]
        for t in range(bt+1):
            es=[exact_eval(e,t) for e in range(be+1)]
            ds=[]
            while es:
                ds.append(es[0]);es=[b-a for a,b in zip(es,es[1:])]
            tables.append(ds)
        degrees=[0,0,0]
        for i,col in enumerate(zip(*tables)):
            es=list(col);j=0
            while es:
                if es[0]:
                    degrees=[max(degrees[0],i),max(degrees[1],j),max(degrees[2],i+j)]
                es=[b-a for a,b in zip(es,es[1:])];j+=1
        print('exact universal shape degrees ell,t,total',degrees,flush=True)
        # The tensor-product forward differences are the coefficients in the
        # binomial basis. The highest nonzero total degree in this basis
        # equals the ordinary total degree.
        assert degrees[2]==modular_degrees[2], 'chosen mixed line drops total degree'
        print('PASS: the mixed line preserves the exact characteristic-zero total degree of the nonzero shape polynomial.',flush=True)
