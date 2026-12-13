"""Both projected early pairs on the section over X=-In."""
from first_p import First
from first_chart import lift,delta
from full import build
from collections import defaultdict
from flint import fmpq_mpoly
from pathlib import Path


def projected(q,p,sign):
    j,w,r,m,u,t,y,n=[q.g[k] for k in 'J H c m u v y n'.split()]
    # I=sign*j, X=n(w-I), C=u, D_*=-Iu.
    p=q.map(p,z=-sign*j*u,H=n*(w-sign*j))
    total=q.zero
    for mon,co in p.to_dict().items():
        e=dict(zip(q.names,mon))
        a=e.pop('u');b=e.pop('H');c=e.pop('c');d=e.pop('m')
        left=max(a-b-d,0)
        assert c>=2*left,(a,b,c,d,e)
        if d+b>a or c>2*left:continue
        f=co*(-j*r)**b*m**(d+left)*(y*(1-t*t))**left
        for k,i in e.items():
            if i:f*=q.g[k]**i
        total+=f
    return q.red(total)


def jets_for(q):
    j,t,a,b,y,n,ni,B,F=[q.g[k] for k in 'J v a b y n ni m c'.split()]
    lam=a-b*t
    jets=dict(P0=q.one,T0=-j*t)
    for i in range(1,6):
        for nm in 'PT':
            h=jets[nm+str(i-1)]
            jets[nm+str(i)]=q.D(h,q.FF)+i*lam*h
    return jets


def base(q,r,p):
    # At the generic angle, r^2=ell*y*(1-t^2). Collect weight seven
    # before reducing the common denominator.
    t,y=q.g['v'],q.g['y']
    jets=dict(q.g,**q.pdict)
    jets.update(jets_for(q),h=q.g['ni'],X=-q.g['J']*q.g['n'])
    h=defaultdict(lambda:q.zero)
    for mon,co in p.to_dict().items():
        tab={k:i for k,i in zip(r.names,mon) if i}
        L=tab.pop('k',0)-tab.pop('L',0)
        assert not L%2
        d=7-L-sum((i+1)*tab.get(s+str(i),0) for s in 'PT' for i in range(10))
        assert d>=0
        if d:continue
        f=q.one*co
        for k,i in tab.items():f*=jets[k]**i
        h[L//2]+=q.red(f)
    a=min(h)
    f=sum((z*y**(k-a)*(1-t*t)**(k-a) for k,z in h.items()),q.zero)
    assert a<=0
    val,rem=divmod(q.red(f),y**(-a)*(1-t*t)**(1-a))
    assert not rem,rem
    return val


def direct(q,r,p,sign):
    j,t,a,b,y,n,ni,B,F=[q.g[k] for k in 'J v a b y n ni m c'.split()]
    J=sign*j
    jets=jets_for(q)
    w=q.g['H']
    defs=dict(jets,**q.pdict,X=n*(w-J),h=ni)
    parts=defaultdict(lambda:q.zero)
    check=defaultdict(dict)
    for mon,co in p.to_dict().items():
        tab={k:i for k,i in zip(r.names,mon) if i}
        osc=tab.pop('a',0)
        osc2=tab.pop('b',0)
        g=osc+osc2
        assert g in (1,2)
        L=tab.pop('k',0)-tab.pop('L',0)
        assert not L%2
        l=1-L//2
        d=5-g-sum((i+1)*tab.get(s+str(i),0) for s in 'PT' for i in range(10))
        redo=max(0,-l,g-1)
        assert d>=2*redo
        d-=2*redo;l+=redo
        if d<2 and l<g:
            check[g,d,l][mon]=co
        if d+2*l>2*g:continue
        f=co*(-J)**osc2*(1-t*t)**redo*y**(1-g+redo)
        for k,i in tab.items():
            f*=defs.get(k,q.g.get(k))**i
        parts[g,d,l]+=f
    # The r*C coefficients must lose a factor of Lambda already in free jets.
    jj,nn,aa=r.get('J n a')
    r.rules.insert(0,jj**2+1)
    for key,tbl in check.items():
        assert key in ((1,0,0),(1,1,0))
        assert not r.sub(r.R.from_dict(tbl),X=-sign*jj*nn,b=-sign*jj*aa),key
    r.rules.pop(0)
    total=q.zero
    for (g,d,l),f in sorted(parts.items()):
        f=q.red(f)
        if d<2:
            assert not f.subs(dict(H=0)) or l>=g,(g,d,l,f.subs(dict(H=0)))
        if d==0 and l==0:
            assert g==1 and f.degrees()[q.idx['H']]==1
            total-=j*F*f.derivative(q.idx['H'])
        if d==0 and l==g:total+=B**g*f.subs(dict(H=0))
        if d==2:
            assert g==1 and l==0
            total+=B*y*(1-t*t)*f.subs(dict(H=0))
    return q.red(total)


def chart():
    q,rows,add=lift()
    y,t,a,b,s,U,V,F,B,j=[q.g[k] for k in 'y v a b s u z c m J'.split()]
    loc=dict(x=0,K=0,c=0,m=0)
    preN=q.N0.subs(loc)
    preR=q.R0.subs(loc)
    q.vars='y v a b s u z c m'.split()
    q.FF=fields={k:q.FF[k].subs(loc) for k in q.vars[:5]}
    lam=a-b*t
    fields.update(u=(2-2*a-3*lam)*U-2*t*V,z=(-2*a-3*lam)*V,
                  c=(2-2*a-lam)*F+2*t*B,m=(-2*a-lam)*B)
    for k in ('a','s','R'):
        z=projected(q,add[k],1)
        discrepancy=z-projected(q,add[k],-1)
        if k=='R':
            assert discrepancy==2*j*(t*t-1)*y*B*q.g['b11']
        else:assert not discrepancy
        if discrepancy:print('sign-dependent',k,discrepancy,flush=True)
        print('shifted',k,z,flush=True)
        if k=='R':q.R0=q.R0.subs(loc)+2*U+(8*t-2*b)*V+z
        else:fields[k]+=z
    fields['s']+=V/2
    r,raw=build()
    n=base(q,r,raw['N']-delta(r,raw['N']))
    diff=n.subs(dict(m=0,z=0))-q.N0.subs(loc)
    print('original difference',len(diff),str(diff)[:510],flush=True)
    assert not diff
    p=delta(r,raw['N'],'a b')
    f=direct(q,r,p,1)
    dn=f-direct(q,r,p,-1)
    print('sign-dependence N',dn,flush=True)
    assert dn==2*(lam-2)*discrepancy/15
    q.N0=n+f+4*(lam-2)*U/15+(-112*t+32*(a*t-b))*V/15
    print('N addition',q.N0-q.N0.subs(dict(c=0,m=0,u=0,z=0)),flush=True)
    assert q.N0.subs(dict(c=0,m=0))==preN+4*(lam-2)*U/15+(3*t*a*y+76*t*a-8*t*y-136*t+3*b*y-44*b-36*s)*V/15
    assert q.R0.subs(dict(c=0,m=0))==preR+2*U+(8*t-2*b)*V
    TT=t
    jets=[]
    for i in range(1,4):
        TT=q.D(TT,fields)+i*lam*TT
        jets.append(TT)
    assert q.N0.subs(dict(m=0,z=0))==preN+4*(lam-2)*U/15+2*((4-2*lam)*jets[0]-4*jets[1]+jets[2]).subs(dict(m=0,z=0))*F/15
    print('both earlier projections pass',flush=True)
    # Collect the single profile combination as symbol H.
    prof=dict(b02=q.g['H']+q.g['b20']-j*q.g['b11']-q.one*13/4)
    q.R0=q.map(q.R0,**prof)
    q.N0=q.map(q.N0,**prof)
    omega=t*t*b*y/4-t*a*a-t*a*y/4+t*b*b-2*a*b+2*b-s
    extra=17*t*t*a+10*t*t-6*t*a*b+t*b*y/4-t*b-2*t*s+2*a*a+a*y/4-12*a+4*b*b+10+y*(t*t-1)*q.g['H']
    assert q.R0==preR+2*U+(8*t-2*b)*V+F*(omega-t*B/4)+B*extra+(1-2*t*t)*B**2/4
    assert fields['a']==q.map(rows['a'],c=q.zero,m=q.zero)-B/4
    assert fields['s']==q.map(rows['s'],c=q.zero,m=q.zero)+V/2+B*(3*t*a/4-t*y/16-b/4)
    params={s for p in (q.R0,q.N0) for s,i in zip(q.names,p.degrees()) if i>0 and s not in q.vars}
    print('parameters',params,flush=True)
    for k,p in {**q.FF,'R':q.R0,'N':q.N0}.items():
        print('form',k,p,flush=True)
    assert params<={'H'}
    assert q.R0.derivative(q.idx['H'])==y*(t**2-1)*B
    assert q.N0.derivative(q.idx['H'])==2*(lam-2)*y*(t**2-1)*B/15
    q.H0=q.D(q.N0,fields)+(2*a+5*lam)*q.N0
    print('signed projected chart checked')
    return q


def load():
    """Read the section polynomials in the checked transcript."""
    q=First('u')
    table=Path(__file__).with_name('shift.txt').read_text().splitlines()
    assert table[-1]=='signed projected chart checked'
    q.vars='y v a b s u z c m'.split()
    vals={}
    for line in table:
        if line.startswith('form '):
            _,k,v=line.split(' ',2)
            vals[k]=fmpq_mpoly(v,q.ctx)
    q.N0=vals.pop('N')
    q.R0=vals.pop('R')
    q.FF=vals
    assert list(vals)==q.vars
    t,a,b=[q.g[k] for k in 'v a b'.split()]
    q.H0=q.D(q.N0,vals)+(7*a-5*b*t)*q.N0
    return q


if __name__=='__main__':chart()
