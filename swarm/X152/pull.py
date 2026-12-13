"""Polynomial pullback onto the quadratic sinusoid, following X151/spin_pull.py."""
from flint import fmpq_mpoly_ctx,fmpq as Q
from transfer import raw, group
from collections import defaultdict


class Pull:
    def __init__(self,rg,first=False):
        self.names=names=['t','v','m','W','g','I','D','F','A','B','C','H','pp0']+rg.names[rg.idx['b20']:]
        self.idx={s:i for i,s in enumerate(names)}
        self.R=self.ctx=R=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,R.gens()))
        self.z=R.constant(0)
        self.one=R.constant(1)
        t,v,m,W,a,I=self.ctx.gens()[:6]
        q=self.q=t*(1-t)+m
        L=self.L=t*(t-v)-v*m
        a2=self.a2=m**2*v*(v-1)
        D=g['D'] if first else (2*a+1)*(1-v)-(9*a+1)/2
        pp=-(12*(2*a-1)*(a+1)*(1-v)+(45*a+9)*D+106*a*a-34*a+4-36*(a+1)*W)/18
        b02=(D-pp)/2
        C=(58*a*a+8*a+1)/6
        B=-((2*a-1)*D+6*a*a-4*a)/2
        self.sols=dict(D=D,pp0=pp,B=B,C=C)
        # coefficients encoded as numerator times L^-d mu^i n^j zeta^r
        X=t-v
        P=-v/2
        Z=(-q-X*q.derivative(0)/2-(t-v+(1-2*v)*m))*L/2+a2+X*q*L.derivative(0)/2
        env=dict(X=(X,1,0,1,1),n=(self.one,0,0,1,0),h=(self.one,0,0,-1,0),
                 I2=(W,0,0,-1,0),I4=(I,0,0,-1,0),
                 d=(g['B']*((t-self.one/2)**2-(m+self.one/4)/2),0,-1,1,0),
                 c=(-g['B']*(t-self.one/2),0,-1,1,1))
        for i in range(9):
            env['P'+str(i)]=(P,1+i,0,1+i,(1+i)%2)
            env['T'+str(i)]=(Z,1+i,-1,1+i,i%2)
            P=self.jet(P,1+i,(1+i)%2)
            Z=self.jet(Z,1+i,i%2)
        for s in 'a b a3 b3 c3 d3 b11 c21 c03'.split():env[s]=(self.z,0,0,0,0)
        if first:
            H=(2*a+1)*2*(1-v)-2*D-9*a-1
            env['b']=(-8*a*H*(t-self.one/2),0,0,-1,0)
            env['a']=(8*a*H,0,0,-1,1)
        e=g['D'];pp=g['pp0']
        for s,y in dict(pp=pp,b02=(e-pp)/2,b20=(e-pp)/2+3*a+self.one/2,c30=g['c12']+g['C']).items():
            env[s]=(y,0,0,0,0)
        self.r=rg
        self.map=[env.get(s,(g.get(s),0,0,0,0)) for s in rg.names]

    def jet(self,p,d,odd):
        f=p.derivative(0)*self.L-d*p*self.L.derivative(0)
        return -(f*self.q+p*self.L*self.q.derivative(0)/2 if odd else f)

    def pull(self,f):
        tab=defaultdict(dict)
        for mon,val in f.to_dict().items():
            d=b=c=o=0
            p=val*self.one
            for i,j in enumerate(mon):
                if not j:continue
                s=self.r.names[i]
                if s in ('k','L'):
                    assert j%2==0
                    x=j//2*(1 if s=='L' else -1)
                    d+=x;b+=x
                else:
                    y,h,w,t,r=self.map[i]
                    assert y is not None,(s,i)
                    p*=y**j
                    if not p:break
                    d+=j*h;b+=j*w;c+=j*t;o+=j*r
            if not p:continue
            u=c//2;b+=u
            p*=self.q**(o//2)
            sig=(o%2,c%2,b%2)
            key=(d,b//2,u)
            tab[sig][key]=tab[sig].get(key,self.z)+p
        out={}
        for sig,values in tab.items():
            x=max(s[0] for s in values)
            y=min(s[1] for s in values)
            z=min(s[2] for s in values)
            p=sum((v*self.L**(x-j)*self.a2**(k-y)*(16*self.g['g'])**(m-z) for (j,k,m),v in values.items()),self.z)
            if not p:continue
            p=p.compose(*(self.sols.get(s,self.g[s]) for s in self.names))
            if not p:continue
            while True:
                u,v=divmod(p,self.L)
                if v:break
                p=u;x-=1
            out[sig]=(x,y,z,p)
        return out


def rows(first=False):
    r,F=raw(3)
    if first:
        from transfer import reduced
        V=reduced(r,F)
        F=dict(Q2=V['Q'],C32=V['C'],Q3=V['M'])
    a=Pull(r,first)
    out={}
    for k in ('Q2','C32','Q3'):
        d=a.pull(F[k])
        assert len(d)==1
        key,(x,y,z,p)=next(iter(d.items()))
        print(k,'parities',key,'denominator shifts',x,y,z,'terms',len(p))
        for i,v in group(a,p,dict(t=1)).items():
            out[k,i]=v.subs(dict(t=1))
    return a,out


def solve(a,f,eqn,var):
    # Only m,g,v,v-1 are units here. Cross-multiply exactly.
    z=f[eqn]
    i=a.idx[var]
    p=z.derivative(i)
    assert p and not p.derivative(i)
    print('pivot',eqn,var,p)
    out={}
    for k,x in f.items():
        u=x.derivative(i)
        assert not u.derivative(i)
        y=x*p-u*z if u else x
        if not y:continue
        if u:
            for s,h in [('m',0),('v',0),('g',0),('v',1)]:
                while not y.subs({s:h}):
                    y=y//(a.g[s]-h)
        assert y.degrees()[i]<=0
        out[k]=y
    return out


def go():
    from qslib import singular as sg
    a,f=rows()
    f=solve(a,f,('C32',5),'c12')
    f=solve(a,f,('C32',4),'I')
    names=['W','m','v','g']
    for p in f.values():
        assert all(t in names or e<=0 for t,e in zip(a.names,p.degrees()))
    print('input',[(k,len(v)) for k,v in f.items()])
    cmd=sg.ring(0,names)+'option(redSB);\n'
    cmd+='ideal I='+','.join(str(u) for u in f.values())+';\n'
    cmd+='ideal R=std(I);\n'+sg.emit('basis','R')
    cmd+=sg.emit('check','reduce(g*(4*m+1),R)')
    res=sg.run(cmd,timeout=90,max_rss_gb=1.5)
    if not res.ok:
        print(res.summary(),res.output[-450:])
        raise SystemExit(3)
    print('Singular',res.version,'sha256',res.script_sha256)
    print('basis',res.value('basis'))
    print('remainder of g(4m+1)',res.value('check'))
    assert res.value('check')=='0'


if __name__=='__main__':
    try:
        go()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
