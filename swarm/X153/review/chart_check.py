"""Compare the compact charts by restriction back to the open set.
Recompute the N boundary equation from ordinary jets, without signed jets.
Check signed regularity bounds and G faces separately.
"""
from pathlib import Path
from flint import fmpq_mpoly
from compact import Chart
from horizon import Horizon
from pole7 import build
from Gscaled import Face
from polar import derive


def check_charts():
    r,polar = derive()
    for tag in (None,'x','u','v','a','b'):
        q = Horizon(tag) if tag in ('u','x') else Chart(tag)
        g = q.g
        x,u,v,a,b,s,c,n,ni,k,ki,ig,rho = (g[t] for t in 'x u v a b s c n ni z m K H'.split())
        unit = {} if tag is None else {tag:q.one}
        x,u,v,a,b = [unit.get(j,g[j]) for j in 'xuvab']
        norm = u*u+v*v
        def red(f):
            for r0 in (k*ki-1,ig*norm-1,rho*c-1,n*ni-1):
                f=divmod(f,r0)[1]
            return f
        mp = dict(g, p=rho*u,T=rho*v,x=rho*x,a=rho*a,b=rho*b,b1=rho*rho*s,
                  G=norm*rho*rho,gi=ig*c*c,nu=n,k=k,ki=ki,**q.pdict)
        def scale(f):
            assert all(j in mp or e<=0 for j,e in zip(r.names,f.degrees()))
            return red(f.compose(*(mp.get(j,q.zero) for j in r.names)))
        flow = dict(x=x*x+2*c*n*v*ki**2+n*n*c*c*(1-ki**4),
                    u=a*u-b*v,v=a*v+b*u,b=s,
                    a=scale(polar['A'])*c**2,s=scale(polar['B'])*c**3)
        rate = flow.pop(tag) if tag else q.zero
        flow['c'] = q.zero
        for j in flow:
            flow[j] -= (2 if j=='s' else 1)*rate*g[j]
        R = c**6*k*k*ig*scale(polar['R'])
        for end in range(1+int(tag in ('u','x'))):
            expected = dict(flow,R=R)
            if end:
                q.extend()
                test = dict(q.F, R=q.Q)
                Y = k*k*ig*c*c
                pole = g['Pi']*ni*c*k*k*Y
                sub = dict(m=ki**2,y=Y,K=pole)
                expected.update(m=2*(x-u)*ki**2,y=2*(u-x-a)*Y,
                                K=(4*(u-x)-2*a-rate)*pole)
            else:
                test = dict(q.field,R=q.R)
                sub = dict(z=n*c*ki**2,m=ig*c*c,y=k*k)
                expected.update(z=(2*(x-u)-rate)*sub['z'],m=-2*a*sub['m'],y=2*(u-x)*sub['y'])
            assert test.keys()==expected.keys()
            for j in test:
                f = test[j].compose(*(sub.get(t,g[t]) for t in q.names))
                h = red(f-expected[j])
                assert not h, (tag,end,j,len(h),str(h)[:300])
            print('open pullback',tag,'horizon' if end else 'compact','PASS',flush=True)


def ordinary_boundary(r,N):
    # Use k^2 = Y p^2(1+v^2), v=T/p. The leading polynomial equality
    # verified here on the dense chart gives the identity at v=+-i once
    # regularity is known. Signed regularity is checked separately.
    q = Horizon('u').extend()
    g = q.g
    x,v,a,b,Y = (g[t] for t in 'x v a b y'.split())
    norm = 1+v*v
    lam = a-b*v
    # Normalized derivatives p^(-1-i)D^i(p,T)
    env = dict(g,nu=g['n'],P0=q.one,T0=v, **q.pdict)
    for label in 'PT':
        for i in range(5):
            h = env[f'{label}{i}']
            env[f'{label}{i+1}']=q.D(h)+(i+1)*lam*h
    out=q.zero
    count=0
    for mon,coef in N.to_dict().items():
        d = {j:int(m) for j,m in zip(r.names,mon) if m}
        power = d.pop('k',0)-d.pop('ki',0)
        weight = power+d.get('x',0)+sum((1+i)*d.get(f'{l}{i}',0) for i in range(13) for l in 'PT')
        assert weight<=7 and power%2==0
        if weight<7:
            continue
        assert power>=0
        count+=1
        h = coef*(norm*Y)**(power//2)
        for nm,m in d.items():
            h *= env[nm]**m
        out += h
    stored=fmpq_mpoly(Path('swarm/X153/n_form.txt').read_text().strip(),q.ctx)
    assert not q.red(out-norm*q.map(stored,H=q.combo))
    print('N simultaneous top',count,'raw terms ->',len(stored),'boundary terms PASS',flush=True)


def signed(r,F):
    # Convert P,T -> R,q after the independent arclength comparison.
    # Keep k and profile coefficients, avoid X151.signed and n_face.
    from flint import fmpq_mpoly_ctx
    names=['J']+[u+str(i) for u in 'Rq' for i in range(7)]+[j for j in r.names if j[:1] not in 'PT']
    ctx = fmpq_mpoly_ctx.get(names)
    g = dict(zip(names,ctx.gens()))
    j = g['J']
    mp = dict(g)
    for i in range(7):
        z,y=g[f'R{i}'],g[f'q{i}']
        mp[f'P{i}']=(z+y)/2
        mp[f'T{i}']=(z-y)*(-j)/2
    cache = Face()
    cache.cached()
    g.update(pp=2-4*g['b20']+2*g['b02']-g['pp'],
             Z=(g['I2']**2-3*j*g['b11'])*g['ki']**2)
    for l,h in enumerate(('Q','C','M','N'),start=2):
        assert all(nm in mp or k<=0 for nm,k in zip(r.names,F[h].degrees()))
        f=divmod(F[h].compose(*(mp.get(nm,ctx.constant(0)) for nm in r.names)),j*j+1)[1]
        lead={}
        for mon,coef in f.to_dict().items():
            d={nm:int(e) for nm,e in zip(names,mon) if e}
            b=sum(d.get(f'q{i}',0) for i in range(7))
            a=sum(d.get(f'R{i}',0) for i in range(7))
            w=d.get('x',0)+sum(i*d.get(f'{u}{i}',0) for u in 'Rq' for i in range(7))
            e=l-w-a+b
            assert w<=l and e>=0
            if h=='N':
                assert e+2>=2*b+max(0,d.get('k',0)-d.get('ki',0))
            if e==0:
                m=list(mon)
                m[names.index('k')] += 2*b
                lead[tuple(m)]=coef
        out=ctx.from_dict(lead)
        if h!='M':
            out *= g['ki']**2
        if h=='C':
            out *= -j
        # Restore the original constants on the stored polynomials.
        image=cache.F[h].compose(*(g['pp'] if nm=='d' else g.get(nm,ctx.constant(0)) for nm in cache.names))
        out-=image
        for rule in [g['k']*g['ki']-1,j*j+1,g['nu']*g['ni']-1]:
            out=divmod(out,rule)[1]
        assert not out, h
        print('both signed bounds and G top',h,'PASS',flush=True)
    print('isotropic N regularity PASS',flush=True)


if __name__=='__main__':
    check_charts()
    r,F=build()
    ordinary_boundary(r,F['N'])
    signed(r,F)
