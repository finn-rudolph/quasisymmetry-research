"""Exact real-phase pullback and iterated four-column projection. See regular.md."""
from pull import rows,group,Q,fmpq_mpoly_ctx
from qslib import singular as sg


def go():
    a,f=rows(True)
    def eliminate(f,k,name):
        p=f[k];v=p.derivative(a.idx[name])
        print('pivot',k,v)
        out={}
        for key,z in f.items():
            d=z.derivative(a.idx[name]);assert not d.derivative(a.idx[name])
            assert v and not v.derivative(a.idx[name])
            y=z*v-d*p
            assert y.degrees()[a.idx[name]]<=0
            if y:out[key]=y
        return out
    f=eliminate(f,('C32',5),'c12')
    f=eliminate(f,('C32',4),'I')
    g=a.g
    def scale(v):
        d=v.to_dict()
        i,j,k=[a.idx[s] for s in ['g','D','W']]
        m=max(x[i]+x[j]+x[k] for x in d)
        out={}
        for x,z in d.items():
            t=list(x)
            t[i]=int(m-x[i]-x[j]-x[k])
            out[tuple(t)]=z
        assert len(out)==len(d)
        return a.R.from_dict(out)
    def strip(p):
        if not p:return p
        for s,i in [('v',0),('v',1),('m',0),('m',Q(-1,4)),('g',0)]:
            while not p.subs({s:i}):p=p//(g[s]-i)
        return p


    t=g['t']

    out={}
    for k in ['Q2','C32','Q3']:
        p=scale(sum(t**j*y for (l,j),y in f.items() if k==l))
        p=p.compose(*[(g['g']-g['D'])/2 if s=='D' else g[s] for s in a.names])
        for i in range(8):
            p,x=divmod(p,a.L)
            if not x:continue
            for h,v in group(a,x,dict(t=1)).items():
                w=strip(v.subs(dict(t=1)))
                out[k,i,h]=w
                print(k,i,h,len(w),w.total_degree())
            if not p:break
        assert not p

    def coeff(p,y,i):
        return group(a,p,{y:1}).get(i,a.z).subs({y:1})
    def proj(y,p,data,can=True):
        r=p.degrees()[a.idx[y]]
        v=g[y]
        z=coeff(p,y,r)
        print('proj',y,r,'piv',z.factor(),flush=True)
        assert r==dict(D=1,W=2,g=2)[y]
        e=strip(z) if y=='D' else stripz(z)
        assert e and e.is_constant()
        out={}
        for k,t in data.items():
            while t and t.degrees()[a.idx[y]]>=r:
                d=t.degrees()[a.idx[y]]
                u=coeff(t,y,d)
                t=strip(t*z-u*v**(d-r)*p)
                while t and can and not z.is_constant() and not t%z:t=t//z
            if t:out[k]=t
        return out

    out=proj('D',out['Q2',0,0],out)
    P=out['Q2',0,1]
    v,m,W,u=[g[s] for s in ['v','m','W','g']]
    Z=4*v*m+v-m
    def spec(p):
        d=p.degrees()[a.idx['m']]
        return strip(sum((coeff(p,'m',i)*v**i*(1-4*v)**(d-i) for i in range(d+1)),a.z))
    print('special',spec(P).factor())
    q,r=divmod(spec(P),(4*v-1)*(W+2*v*v))
    assert not r and q and q.is_constant()
    ctx=fmpq_mpoly_ctx.get(('v','g'))
    pol=[]
    for p in out.values():
        if not p:continue
        pp=spec(p).compose(*[(-2*v*v if s=='W' else g[s]) for s in a.names])
        if not pp:continue
        for zz in [4*v-1,v,v-1,u]:
            while not pp%zz:pp=pp//zz
        assert all(not d or s in ('v','g') for s,d in zip(a.names,pp.degrees()))
        x=ctx.from_dict({(t[1],t[4]):d for t,d in pp.to_dict().items()})
        pol.append(x)
        print('special row',x.degrees())
    cmd=sg.ring(0,['v','g'])+'option(redSB);\n'
    cmd+='ideal I='+','.join(str(v) for v in pol)+';\n'
    cmd+='ideal B=std(I);\n'+sg.emit('basis','B')
    res=sg.run(cmd,timeout=15,max_rss_gb=1.5)
    if not res.ok:
        print(res.summary(),res.output[-440:])
        raise SystemExit(3)
    print('Singular',res.version,'sha256',res.script_sha256)
    print('special basis',res.value('basis')[:700])
    assert res.value('basis')=='1'


    def stripz(p):
        if not p:return p
        for z in [Z,24*v-7]:
            while not p%z:p=p//z
        return strip(p)
    out=proj('W',P,out)
    G=out['Q2',1,0]
    out=proj('g',G,out)
    out=proj('W',P,out)
    assert list(out)==[('Q3',3,1),('Q3',3,0),('Q3',4,0)]
    e0={(i,j):p*z for i,p in enumerate(out.values()) for j,z in enumerate([a.one,W,u,W*u])}
    redrows=proj('W',P,proj('g',G,e0))
    ctx=fmpq_mpoly_ctx.get(('v','m'))
    def cv(p):
        assert all(not i or s in ('m','v') for s,i in zip(a.names,p.degrees()))
        return ctx.from_dict({(j[1],j[2]):c for j,c in p.to_dict().items()})
    redrows={k:[cv(coeff(coeff(stripz(p),'g',i),'W',j)) for i in [0,1] for j in [0,1]] for k,p in redrows.items()}
    V,M=ctx.gens()
    units=[V,V-1,4*M+1,M,4*V*M+V-M,24*V-7]
    def trim(p):
        if not p:return p
        for z in units:
            while not p%z:p=p//z
        return p/p.leading_coefficient()
    def det(L):
        if len(L)==1:return L[0][0]
        return sum((-1)**j*v*det([x[:j]+x[j+1:] for x in L[1:]]) for j,v in enumerate(L[0]))
    keys=list(redrows)
    assert keys==[(i,j) for i in range(3) for j in range(4)]
    pol=[]
    for ix in [(0,4,8,1),(0,4,8,5),(0,1,2,3),(4,5,6,7),(8,9,10,11),(0,1,4,5),(1,3,6,8)]:
        p=det([redrows[keys[i]] for i in ix])
        assert p
        p=trim(p)
        pol.append(p)
        print('det',ix,len(p),p.degrees(),flush=True)

    from flint import fmpz, fmpz_poly
    from matfast import interpolate
    def clear(p):
        m=fmpz(1)
        for c in p.to_dict().values():m=m.lcm(c.q)
        return {t:int(c*m) for t,c in p.to_dict().items()}

    def resultant(p,q,k):
        def tab(p):
            h=clear(p)
            d=p.degrees()[k];e=p.degrees()[1-k]
            return [fmpz_poly([h.get((i,j) if k==0 else (j,i),0) for j in range(e+1)]) for i in range(d+1)]
        f,g=tab(p),tab(q)
        D=(len(f)-1)*q.degrees()[1-k]+(len(g)-1)*p.degrees()[1-k]
        def ev(t,b):
            return fmpz_poly([h(b) for h in t])
        def res(b):
            return ev(f,b).resultant(ev(g,b))
        # use fixed-degree Sylvester resultants by avoiding all exceptional evaluations
        n=0
        while any(not f[-1](i) or not g[-1](i) for i in range(n,n+D+5)):n+=1
        v=interpolate([res(i) for i in range(n,n+D+1)])
        w=v(fmpz_poly([-n,1]))
        assert w(n+D+4)==res(n+D+4)
        return w//w.content()

    for j in [0]:
        gcd=None
        for x,y in [(0,1),(0,5),(2,3),(3,4),(4,5),(5,6)]:
            a1=resultant(pol[x],pol[y],j)
            gcd=a1 if gcd is None else gcd.gcd(a1)
            print('resultant',x,y,a1.degree(),'gcd',gcd.degree(),flush=True)
            rem=gcd
            for lin in [fmpz_poly([0,1]),fmpz_poly([1,4])]:
                while rem and not rem%lin:rem=rem//lin
            if rem and rem.degree()==0:break
        print('gcd',[(str(p)[:90],i) for p,i in gcd.factor()[1]],flush=True)
        assert rem and rem.degree()==0



if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
