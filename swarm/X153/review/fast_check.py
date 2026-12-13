"""Independent log calculation. Invert scalar differential factors on
polynomials in w, with no degree cutoff in w. No X151 Laurent engine.
Input is the four rows already checked in rows_check.py.
"""
from compact import fmpq_mpoly_ctx, fmpq
from pole7 import build
from functools import lru_cache

def inverse(f,c):
    # (d/dw+c) u = f, zero integration constant in the resonant case.
    if not c:
        return f.integral(idx['w'])
    u=zero
    while f:
        u+=f/c
        f=-f.derivative('w')/c
    return u


def red(f):
    return divmod(divmod(f,S*S+one/2)[1],n*ni-1)[1]


def coefficients(X,V,U,wanted):
    order=len(X)-1
    def mul(left,right,k):
        return red(sum((a*b for a,b in zip(left,reversed(right[:k+1])) if a and b),zero))
    def euler(xs,factor):
        return [(factor-m)*a-a.derivative('w') for m,a in enumerate(xs)]
    jets={'x':X}
    for label,f in [('P',[a+b for a,b in zip(X,V)]),('T',U)]:
        jets[label+'0']=f
        for i in range(1,6):
            tmp=euler(f,i)
            f=[mul(tmp,V,k) for k in range(order+1)]
            jets[label+str(i)]=f
    @lru_cache(None)
    def prod(key,u):
        if not key:
            return one if u==0 else zero
        return red(sum((a*prod(key[1:],u-j) for j,a in enumerate(jets[key[0]][:u+1]) if a),zero))
    out={}
    out['Ric']=mul(euler(X,1),V,order)-mul(X,X,order)
    if order==2:
        out['Ric']-=n*n
    if order==6:
        out['Ric']+=n*n/16
    if order>=3:
        out['Ric']+=n*U[order-3]/2
    out['Ric']=red(out['Ric'])
    for name in wanted:
        out[name]=red(sum((coeff*prod(key,order-m) for (m,key),coeff in rows[name].items()
                           if m<=order),zero))
    return out


def solve(X,V,U,top):
    # Evaluate with zeros in slot r. Solve each diagonal factor in turn
    # by polynomial integration or finite geometric series.
    for k in range(2,top+1):
        X.append(zero)
        V.append(zero)
        U.append(zero)
        forcing=coefficients(X,V,U,'QC')
        X[k]=inverse(forcing['Ric'],k-1)
        y=X[k]
        for _ in range(2):
            y=(k-1)*y+y.derivative('w')
        V[k]=inverse(inverse(-3*forcing['Q']/8-y,k-1),k-2)
        if k==2:
            V[k]+=Z
        y=-forcing['C']
        for e in (1,3,4):
            y=inverse(y,k-e)
        U[k]=y+{3:R,4:H}.get(k,zero)
        want={2:'N',3:'NM',7:'N',8:'M'}.get(k,'')
        out=coefficients(X,V,U,'QC'+want)
        assert not any(out[j] for j in ('Ric','Q','C')),k
        yield k,out


def prepare(r,F,sub):
    rows.clear()
    for name,weight in zip('QCMN',(4,5,5,7)):
        terms={}
        for mon,coef in F[name].to_dict().items():
            key=[]
            degree=weight
            h=one*coef
            for s,m in zip(r.names,mon):
                if not m:
                    continue
                m=int(m)
                if s in ('k','ki'):
                    assert not m%2
                    power=m if s=='k' else -m
                    degree-=power
                    h*=fmpq(-4)**(power//2)
                elif s=='x' or s[0] in 'PT':
                    key.extend([s]*m)
                    degree-=m*(1 if s=='x' else 1+int(s[1:]))
                else:
                    h*=(sub[s] if s in sub else g[s])**m
            pattern=degree,tuple(key)
            terms[pattern]=red(terms.get(pattern,zero)+h)
        rows[name]={k:h for k,h in terms.items() if h}
        assert min(p[0] for p in rows[name])>=0


if __name__=='__main__':
    r,F=build()
    names='S nu ni A t R H Z d w'.split()+r.names[r.idx['b20']:]
    ctx=fmpq_mpoly_ctx.get(names)
    one,zero=ctx.constant(1),ctx.constant(0)
    idx={s:i for i,s in enumerate(names)}
    g=dict(zip(names,ctx.gens()))
    S,n,ni,A,t,R,H,Z,d,w=ctx.gens()[:10]
    B,C,D=g['b20'],g['b02'],g['b11']
    rows={}
    prepare(r,F,dict(pp=2-4*B+2*C-d))
    X,V,U=[zero,A],[one,H],[zero,t]
    assert not any(coefficients([zero],[one],[zero],'QCMN').values())
    assert coefficients(X,V,U,'N')['N']==-32*H
    V[1]=zero
    for k,out in solve(X,V,U,3):
        if k==2:
            P=n*n*(d/2+3*B-3*C-3*one/4)+3*n*A*D+(d/2+2)*A*A
            assert V[2]==Z+P*w and X[2]==-n*n-A*A and not U[2]
            assert 5*out['N']==32*(P-n*n-2*A*A)
        else:
            assert not U[3].derivative('w').derivative('w')
            assert out['N'].derivative('w').subs({'w':0})==32*A*P/3
    print('general resonances through 3 PASS',flush=True)
    # Impose P=0, A=nS and the real-profile consequences.
    sub=dict(b11=zero,b02=B+(d-7)/12,pp=2-4*B+2*(B+(d-7)/12)-d)
    prepare(r,F,sub)
    X,V,U=[zero,n*S],[one,zero],[zero,t]
    for k,out in solve(X,V,U,3):
        if k==2:
            assert V[2]==Z and not out['N']
    slope=out['M'].derivative('c30')
    assert slope and len(slope)==1
    c30=7*S*(g['c03']-g['c21'])/5+g['c12']-ni*g['j2']/5-d*d/120-d/10+13*one/40
    assert not red(out['M']-slope*(g['c30']-c30))
    sub.update(c30=c30.subs({'S':0}),c03=g['c21'])
    prepare(r,F,sub)
    X,V,U=[zero,n*S],[one,zero],[zero,t]
    for k,out in solve(X,V,U,8):
        if k==3:
            assert U[3].derivative('w').derivative('t')==n*n/4
            assert not out['M']
            assert not any(U[3].derivative('w').derivative(y) for y in ['w','Z','A','R','H'])
            piv=out['N'].derivative('Z')
            assert piv and len(piv)==1
            print('M3 and N3 pivots',slope,piv,flush=True)
            # Z is now a constant. Leave it arbitrary for the quadratic test.
        if k==4:
            assert not U[k].derivative('w').derivative('w')
        if k in (7,8):
            f=out['N' if k==7 else 'M'].subs({'w':0})
            top=ctx.from_dict({m:c for m,c in f.to_dict().items() if m[idx['R']]+m[idx['H']]>=2})
            assert top==(544*S*n*R*R/5-192*R*H/5 if k==7 else 36*S*n*R*R-12*R*H)
            print('quadratic',k,top,'with Z free PASS',flush=True)
    print('fast check PASS')
