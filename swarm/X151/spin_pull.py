"""Algebraic pullback on the forced sinusoid over QQ by python-flint."""
from spin_quad import *
from flint import fmpq_mpoly_ctx,fmpq
from zero_norm import coeff
from top_inf import load
from jet import group
class Ring:
    def __init__(self,rr,rg):
        self.names=names=["t","v","m","W","H","E","d","b","c","Ci","A","B","u"]+rg.names[rg.idx["b20"]:]
        self.idx={j:i for i,j in enumerate(names)}
        self.ctx=C=fmpq_mpoly_ctx.get(names)
        self.g=g=dict(zip(names,C.gens()))
        self.zero=C.constant(0)
        self.one=C.constant(1)
        y,V,M=g["t"],g["v"],g["m"]
        self.q=y*(1-y)+M
        self.D0=y*(y-V)-V*M
        self.a2=M**2*V*(V-1)
        self.r=fmpq(int(rr.p),int(rr.q))
        self.pmap(rg)
    def jet(self,y,d,odd):
        # derivative of y w^odd /D0^d, divided by n
        u=y.derivative(0)*self.D0-y*d*self.D0.derivative(0)
        if odd:u=u*self.q+y*self.D0*self.q.derivative(0)/2
        return self.r*u
    def pmap(self,rg):
        g=self.g
        y,V,M=g["t"],g["v"],g["m"]
        a=self.r
        X=y-V
        P=(1+a)*X+a*V/2
        Z=(a*(self.q+X*self.q.derivative(0)/2)-(y-V+(1-2*V)*M))*self.D0/2+self.a2-X*self.q*a*self.D0.derivative(0)/2
        dmap=dict(ki=(self.one,1,0,0,0),k=(self.one,-1,0,0,0),nu=(self.one,0,0,1,0),ni=(self.one,0,0,-1,0))
        # k and ki powers handled specially. fields: num,D0^(-e),a^a1,n^e1,odd
        dmap.update(x=(X,1,0,1,1),I2=(g["W"],0,0,-1,0),I4=(g["B"],0,0,-1,0),j2=(g["H"],0,0,1,0))
        b,e,d0=g["b"],g["E"],g["d"]
        for j,z in dict(b20=b,b02=b+e,pp=2-2*b+2*e-d0,b11=self.zero,c03=g["c21"]).items():dmap[j]=(z,0,0,0,0)
        for i in range(9):
            dmap[f'P{i}']=(P,1+i,0,1+i,(1+i)%2)
            dmap[f'T{i}']=(Z,1+i,-1,1+i,i%2)
            P=self.jet(P,i+1,(i+1)%2)
            Z=self.jet(Z,i+1,i%2)
        self.dmap=[dmap[x] if x in dmap else (g.get(x),0,0,0,0) for x in rg.names]
        self.rg=rg
    def pull(self,f):
        # Substitute over a common D0, a^2 and c denominator, n^2=a c.
        table={}
        for mon,val in f.to_dict().items():
            eD=ea=en=odd=0
            z=self.one*val
            for i,j in enumerate(mon):
                if not j:continue
                name=self.rg.names[i]
                if name in ("k","ki"):
                    assert j%2==0
                    y=j//2*(1 if name=="ki" else -1)
                    eD+=y
                    ea+=y
                    continue
                f0,k,a,num,l=self.dmap[i]
                assert f0 is not None,(name,i)
                z*=f0**j
                if not z:break
                eD+=k*j
                ea+=a*j
                en+=num*j
                odd+=l*j
            if not z:continue
            h=en//2
            ea+=h
            z*=self.q**(odd//2)
            key=(odd%2,en%2,ea%2)
            row=table.setdefault(key,{})
            idx=(eD,ea//2,h)
            row[idx]=row.get(idx,self.zero)+z
        result={}
        for key,row in table.items():
            xmax=max(w[0] for w in row)
            ymin=min(w[1] for w in row)
            zmin=min(w[2] for w in row)
            z=sum((u*self.D0**(xmax-x)*self.a2**(y-ymin)*self.g["c"]**(w-zmin) for (x,y,w),u in row.items()),self.zero)
            if z:
                while True:
                    u,h=divmod(z,self.D0)
                    if h:break
                    z=u
                    xmax-=1
                print('part',key,'shift',xmax,ymin,zmin,'length',len(z),flush=True)
                result[key]=(xmax,ymin,zmin,z)
        return result
    def sym(self,part,j):
        su,w0,H=sub(j)
        su.update({s.Symbol("H"):H})
        if j<2:
            gg=su[c]/16
            h0=s.Symbol("c12")+(58*gg**2+8*gg+1)/6
        else:h0=s.Symbol("c12")+(rat(7,2) if j==2 else rat(1849,16384))
        su[s.Symbol("c30")]=h0
        su0={str(k):y for k,y in su.items()}
        su0["b"]=su0["b"].subs(W,w0) if w0 is not None else su0["b"]
        if w0 is not None:
            su0["W"]=w0
            su0["H"]=s.sympify(H).subs(W,w0)
        d0,a0,c0,z=part
        su0={k:s.cancel(w) for k,w in su0.items()}
        LF=4*self.g["v"]-1 if j==0 else self.one
        LS=4*v-1 if j==0 else s.S.One
        deft={}; repl=dict(self.g)
        for key,w in su0.items():
            for e in range(4):
                num,den=s.cancel(w*LS**e).as_numer_denom()
                if den.is_number:break
            assert den.is_number
            p=s.Poly(num,*[s.Symbol(x) for x in self.names])
            repl[key]=self.ctx.from_dict({u:fmpq(int(s.Rational(y/den).p),int(s.Rational(y/den).q)) for u,y in p.terms()})
            deft[key]=e
        blocks=group(self,z,**deft)
        dmax=max(blocks)
        p=sum((q.compose(*[repl[x] for x in self.names])*LF**(dmax-key) for key,q in blocks.items()),self.zero)
        out={}
        for k,h in group(self,p,t=1).items():
            f=coeff(self,h.subs(dict(t=1)),{})
            if f:out[k]=s.factor(f/LS**dmax)
        return out
def do(j,tags=("Q","C"),src=None,show=1):
    a,F=load(0) if src is None else src
    r=Ring(params(j),a)
    result={}
    for name in tags:
        parts=r.pull(F[name])
        for tag,u in parts.items():
            print('pull',name,tag,flush=True)
            raw=r.sym(u,j)
            result[name,tag]=raw
            print("rows",[(k,len(str(f))) for k,f in raw.items()],flush=True)
            if not show:continue
            for k,y in raw.items():print(k,str(y)[:260],flush=True)
    return result
if __name__=='__main__':
    import sys
    do(int(sys.argv[1]),tuple(sys.argv[2:]) or ("Q","C"))
