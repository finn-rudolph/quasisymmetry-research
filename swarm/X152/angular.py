"""Both phases in the Laurent product chart of Theorem O."""
from flint import fmpq as Q, fmpq_mpoly_ctx
from transfer import raw, reduced, group
from collections import defaultdict

class Chart:
    def __init__(self,rg):
        self.r=rg
        self.names=names='z w g t R D H W O C I J'.split()
        self.idx={s:i for i,s in enumerate(names)}
        self.ctx=self.R=ctx=fmpq_mpoly_ctx.get(names)
        self.g=dict(zip(names,ctx.gens()))
        self.z=ctx.constant(0)
        self.one=ctx.constant(1)
        z,w,g,t,R,d,H,W,pp,c12,I,J=ctx.gens()
        S=R*g*t
        self.J=J
        U=self.U=g*z*z+2*(g+S)*z+(2*S*(z*w+1)+g+t)+2*(t+S)*w+t*w*w
        F=self.F=4*(S*S-g*t)*(z*w-1)**2
        X=-J*(g*z*z+2*S*z+t-t*w*w-2*S*w-g)
        P=J*((g-S)*z-(t-S)*w+g-t)
        Z=self.red((-(g+t)-S*(z+w))*U-X*P)
        f=2*S*(z*w+1)+2*g*z+2*t*w
        assert not self.red(X*X+F-U*(2*f-U))
        assert self.jet(U,0)/2+X==P
        assert not self.red(self.jet(X,1)-X*X-U*U+F-2*Z)
        Wsol=(-17*(g+t)-55+12*S+45*d+6*R)/36
        ppsol=(-17*g*t+2-6*S-9*d+36*Wsol+6*R*(g+t))/18
        for u,v in [(g,t),(t,g)]:
            assert not (6*(2*u-1)*(u+1)*(1+R*v)+(45*u+9)*(d-3*u)+106*u*u-34*u+4-36*(u+1)*Wsol+18*ppsol)
        self.sols=dict(W=Wsol,O=ppsol)
        b02=(d-3*(g+t)/2-pp)/2
        b20=b02+3*(g+t)/2+self.one/2
        C0=(29*(g*g+t*t)+4*(g+t)+1)/6
        a1=lambda u:-2*(-u*u+(2*S-2*d)*u+S)
        a2=lambda u:-u*((2*u-1)*d-u)/2
        env=dict(X=(X,1,1),n=(self.one,0,1),h=(self.one,0,-1),
                 I2=(W,0,-1),I4=(I,0,-1),
                 b=(a1(g)*z+a1(t)*w,0,-1),a=(J*(a1(g)*z-a1(t)*w),0,-1),
                 d=(a2(g)*z*z+a2(t)*w*w,0,-1),c=(J*(a2(g)*z*z-a2(t)*w*w),0,-1))
        for i in range(5):
            env['P'+str(i)]=(P,i+1,i+1)
            env['T'+str(i)]=(Z,i+1,i-1)
            if i<4:
                P=self.jet(P,i+1)
                Z=self.jet(Z,i+1)
        for s,v in dict(pp=pp,b02=b02,b20=b20,b11=3*J*(g-t)/2,
                        c12=c12,c30=c12+C0,c21=J*(29*(g*g-t*t)+4*(g-t))/6,c03=self.z).items():
            env[s]=(v,0,0)
        self.env=env

    def red(self,p):
        return p%(self.J**2+1)

    def jet(self,p,k):
        z,w=self.g['z'],self.g['w']
        der=lambda t:self.J*(z*t.derivative(0)-w*t.derivative(1))
        return self.red(der(p) if not k else self.U*der(p)-k*p*der(self.U))


    def pull(self,p):
        tab=defaultdict(lambda:self.z)
        for m,c in p.to_dict().items():
            v=self.one*c
            a=b=0
            for j,s in zip(m,self.r.names):
                if not j:continue
                j=int(j)
                if s in ('k','L'):
                    assert not j%2
                    d=j//2*(1 if s=='L' else -1)
                    a+=d;b+=2*d
                    continue
                t,x,y=self.env[s]
                v=self.red(v*t**j)
                a+=x*j;b+=y*j
            if v:tab[a,b]+=v
        A=max(x for x,y in tab)
        B=min(y for x,y in tab)
        assert all((y-B)%4==0 for x,y in tab)
        print('bounds',A,B,len(tab),flush=True)
        f=sum((v*self.U**(A-x)*self.F**((y-B)//4) for (x,y),v in tab.items()),self.z)
        print('pull',len(f),flush=True)
        f=self.red(f.compose(*(self.sols.get(s,self.g[s]) for s in self.names)))
        if not f:return {}
        while True:
            q,r=divmod(f,self.U)
            if r:break
            A-=1;f=q
        while True:
            q,r=divmod(f,self.F)
            if r:break
            B+=4;f=q
        if f.degrees()[self.idx['J']]:
            f=self.red(-self.J*f)
        assert not f.degrees()[self.idx['J']]
        print('reduced',len(f),A,B)
        out=defaultdict(dict)
        for m,c in f.to_dict().items():
            e=m[0]-m[1]
            t=list(m);t[0]=t[1]=0
            t[self.idx['H']]+=min(m[0],m[1])
            mm=tuple(t)
            assert mm not in out[e]
            out[e][mm]=c
        return dict(sorted((i,self.ctx.from_dict(d)) for i,d in out.items()))

def data(s='Q'):
    r,f=raw(3)
    c=Chart(r)
    F=reduced(r,f)
    out={}
    for k in s:
        print('build',k,len(F[k]),flush=True)
        for u,v in c.pull(F[k]).items():
            z=v
            for w in ['g','t','H','R']:
                while not z.subs({w:0}):
                    z=z//c.g[w]
            print(k,u,len(v),'terms',len(z),'',flush=True)
            out[k,u]=z
    return c,out

def sym(a,f):
    g,t=a.g['g'],a.g['t']
    u,v=a.g['W'],a.g['O']
    def sub(p,**kwargs):
        return p.compose(*(kwargs.get(s,a.g[s]) for s in a.names))
    def convert(p):
        q=sub(p,t=u-g)%(g*g-u*g+v)
        assert sub(q,W=g+t,O=g*t)==p
        assert not q.degrees()[a.idx['g']]
        return q
    r={}
    for k,i in f:
        if i<0:continue
        p,q=f[k,i],f[k,-i]
        if i:
            o,j=divmod(p-q,g-t)
            assert not j
            r[k,i,1]=convert(o)
        r[k,i,0]=convert((p+q)/2)
    for k,s in [(('C',5,0),'C'),(('C',4,0),'I')]:
        p=r[k]
        z=p.derivative(a.idx[s])
        assert z and z.is_constant()
        print('pivot',k,z)
        d=sub(p,**{s:a.z})
        r={h:sub(x,**{s:-d//z}) for h,x in r.items()}
        assert not r.pop(k)
    return r


def check(a,r,prime=0):
    from qslib import singular as sg
    names='W O D R H'.split()
    for k,p in r.items():
        assert all(not d or s in names for s,d in zip(a.names,p.degrees()))
        print(k,len(p),p.total_degree(),str(p)[:120] if len(p)<20 else '')
    cmd=sg.ring(prime,names)+'option(redSB);\n'
    cmd+='ideal I='+','.join(str(f) for f in r.values())+';\n'
    cmd+='ideal R0=std(I);\n'+sg.emit('basis','R0')
    res=sg.run(cmd,timeout=70,max_rss_gb=1.5)
    if not res.ok:
        print(res.summary(),res.output[-450:])
        raise SystemExit(3)
    print('Singular',res.version,'sha256',res.script_sha256)
    print('basis',res.value('basis')[:500])
    assert res.value('basis')=='1'

def go():
    a,f=data('QC')
    r=sym(a,f)
    check(a,r)

if __name__=='__main__':
    try:go()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
