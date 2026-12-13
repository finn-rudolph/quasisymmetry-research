"""Referee check of the transported fast resonance. Use the Cartesian rows
from pullback.py and direct coefficient products at k^2=-4/z^2.
Also check the signed boundary source by ordinary real jets."""
from pullback import rows,terms
from flint import fmpq, fmpq_mpoly_ctx
from functools import lru_cache
from collections import defaultdict
from tilt import boundary

def fast(r,F):
    names='S n h E t Z R H C D'.split()+r.names[r.idx['b20']:]
    ctx=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ctx.gens()))
    S,n,h,E,t,Z,R,H,C,D=ctx.gens()[:10]
    zero=ctx.constant(0)
    one=ctx.constant(1)
    def red(f):
        return divmod(divmod(f,S*S+one/2)[1],n*h-1)[1]
    B=g['b20']
    g.update(c03=zero,j2=zero,j4=zero,b11=zero,c21=zero,b02=B+E,
             c30=g['c12']-6*E**2/5-13*E/5-47*one/60,pp=-5-2*B-10*E)
    pol={}
    for scale,key in zip((4,5,5,7),'QCMN'):
        tab=defaultdict(lambda:zero)
        for m,cf in terms(r,F[key]):
            w=m.pop('k',0)-m.pop('L',0)
            assert not w%2
            k0=scale-w
            coeff=one*cf*fmpq(-4)**(w//2)
            jets=[]
            for j,i in m.items():
                if j[0] in 'PT' or j in ('X','c','d'):
                    jets.extend([j]*i)
                    k0-=i*(1+int(j[1:]) if j[0] in 'PT' else int(j=='X'))
                else:coeff*=g[j]**i
            assert k0>=0
            tab[k0,tuple(jets)]+=coeff
        pol[key]=[(o,j,red(x)) for (o,j),x in tab.items() if x]

    def coeffs(i,X,V,U,c,d,want):
        J={'X':X,'c':c,'d':d}
        for slot,v in [('P',[l+m for l,m in zip(V,X)]),('T',U)]:
            for a in range(6):
                J[slot+str(a)]=v
                if a<5:
                    v=[red(sum(((a+1-k)*v[k]*V[m-k] for k in range(m+1)),zero)) for m in range(i+1)]
        @lru_cache(None)
        def prod(keys,m):
            if not keys:return one if m==0 else zero
            return red(sum((x*prod(keys[1:],m-k) for k,x in enumerate(J[keys[0]][:m+1]) if x),zero))
        return {key:red(sum((x*prod(j,i-o) for o,j,x in pol[key] if o<=i),zero)) for key in want}
    def expand(t1,z2,top):
        X=[zero,n*S]
        V=[one,zero]
        U=[zero,t1]
        c=[C]; d=[D]
        ans={}
        for i in range(2,top+1):
            # Integrate transport by equating coefficients in V c' and V d'.
            j=i-1
            c.append(red((2*n*d[j-1]-sum((k*c[k]*V[j-k] for k in range(1,j)),zero))/j))
            d.append(red((-2*n*c[j-1]-sum((k*d[k]*V[j-k] for k in range(1,j)),zero))/j))
            ric=sum(((1-k)*V[i-k]*X[k]-X[k]*X[i-k] for k in range(1,i)),zero)
            if i==2:ric-=n*n
            if i==6:ric+=n*n/16
            if i>=3:ric+=n*U[i-3]/2
            X.append(red(ric/(i-1)))
            U.append(zero);V.append(zero)
            e=coeffs(i,X,V,U,c,d,'QC')
            V[i]=z2 if i==2 else red(-3*e['Q']/(8*(i-1)*(i-2)))
            U[i]={3:R,4:H}[i] if i in (3,4) else red(-e['C']/((i-1)*(i-3)*(i-4)))
            ans[i]=coeffs(i,X,V,U,c,d,'QCMN')
            assert not ans[i]['Q']
            if i not in (3,4):assert not ans[i]['C']
        return ans
    p=expand(t,Z,3)[3]
    assert not p['M'] and p['C'].derivative('t')==n**2/2
    T=red(t-2*h**2*p['C'])
    N=red(p['N'].compose(*(T if j=='t' else g[j] if j in ('Z','R','H') else q for j,q in zip(names,ctx.gens()))))
    assert N.derivative('Z')==32*n*S/3
    Z2=red(Z+3*S*h*N/16)
    assert red(Z2-Z2.subs(dict(C=0,D=0)))==S*h*C/5-h*D/10
    eq=expand(T,Z2,6)
    assert not any(eq[3].values())
    z=red(eq[5]['N']-8*(eq[6]['M']+n*S*eq[5]['M'])/5)
    part=z-z.subs(dict(C=0,D=0,R=0,H=0))
    print('Log-free combination',part)
    assert part==-n**2*(C+S*D)/50
    print('Orders three, five and six with free R,H,C,D PASS')

def bounded(r,F):
    q=boundary()
    t,Y,a,b,j,V,U=[q.g[k] for k in 'v y a b J z u'.split()]
    lam=a-b*t
    env=dict(q.g,**q.pdict)
    env.update(X=q.zero,h=q.g['ni'],n=q.g['n'])
    for k,v in [('P',q.one),('T',-j*t)]:
        for i in range(6):
            env[k+str(i)]=v
            if i<5:v=q.red(q.D(v,q.FF)+(1+i)*lam*v)
    S=1-t*t
    h=q.zero
    for m,c0 in terms(r,r.sub(F['N'],c=r.z,d=r.z)):
        dp=m.pop('k',0)-m.pop('L',0)
        w=dp+m.get('X',0)+sum(i*(int(k[1:])+1) for k,i in m.items() if k[0] in 'PT')
        assert w<=7
        if w<7:continue
        assert dp>=0 and not dp%2
        val=(S*Y)**(dp//2)*c0
        for k,i in m.items():val*=env[k]**i
        h+=val
    # Explicit degree-two contribution, after collecting the K terms.
    inc=(4*(lam-2)*U+(-112*t+32*(a*t-b))*V)/15
    assert not q.red(h-S*(q.N0-inc))
    print('Ordinary jets of N on signed section with changed s field PASS')

if __name__=='__main__':
    try:
        r,F=rows()
        fast(r,F)
        bounded(r,F)
    except Exception:
        import traceback,sys
        traceback.print_exc()
        sys.exit(3)
