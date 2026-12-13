"""Pull higher constraints to the x-dominant polar chart."""
from x_odes import X,envx,coeff,sy,group
from speed import raw
from finite import weights
from collections import defaultdict

def parts(r,F):
    for name,f in F.items():
        tab={}
        for m,c in f.to_dict().items():
            i=m[r.idx["x"]]
            n=0
            for z in ("P","T"):
                for j in range(13):
                    k=m[r.idx[z+str(j)]]
                    i+=j*k
                    n+=k
            tab[i,n]=tab.get((i,n),0)+1
        print(name,len(f),"x",max(z[0] for z in tab),"total",max(sum(z) for z in tab),"d",max(z[0] for z in tab if z[1]<2),flush=True)
def main():
    r,F=raw(4)
    parts(r,F)
if __name__=='__main__':main()

def project(N=4,names=('C43','C42','Q4')):
    r,F=raw(4)
    v=X()
    g=v.g
    e,l,b,s,t,k,ki,n,I,a=[g[j] for j in "e l b s t k ki nu I2 a".split()]
    h0=(-10*I/3+6*n*ki**2)*e*l
    rholam=1+2*n*ki**2*t*e*l**2+n*n*(e*l)**2*(1-ki**4)
    V=a-(b+s+v.K0-l*t)*t
    wt=v.weights
    M=N+4
    # retain terms of nominal weight up to M, after clearing e^2 l^2
    def trim(x,deg=M):return v.red(v.cut(x,deg,wt))
    # jets may start at degree one
    v.field={j:trim(y) for j,y in v.field.items()}
    jets={}
    for name,f in (('P',v.one),('T',t)):
        for i in range(9):
            jets[r.idx[name+str(i)]]=f
            if i<8:f=trim(v.D(f)+(i*rholam+V)*f)
            if i in (4,7):print(name,i+1,len(f),flush=True)
    slots={j:v.idx[s] for j,s in enumerate(r.names) if s in v.idx}
    from functools import lru_cache
    graded={j:group(v,y,**wt) for j,y in jets.items()}
    @lru_cache(maxsize=None)
    def prod(key,deg):
        if deg<0:return v.zero
        if not key:return v.one if deg==0 else v.zero
        j=key[-1]
        f=v.zero
        for d,y in graded[j].items():
            if d<=deg:f+=prod(key[:-1],deg-d)*y
        return v.red(f)
    def pull(name):
        d={'C43':7,'C42':8,'Q4':10,'Q3':6,'C32':4}[name]
        out=v.zero
        store=defaultdict(dict)
        for mon,c in F[name].to_dict().items():
            key=[]
            new=[0]*len(v.names)
            i=mon[r.idx['x']]
            for j,u in enumerate(mon):
                if not u or j==r.idx['x']:continue
                if j in jets:
                    key.extend([j]*int(u))
                    i+=int(r.names[j][1:])*u
                else:new[slots[j]]=u
            E=d+2-i-len(key)
            L=d-i
            assert E>=0 and L>=0
            new[v.idx['l']]=L
            new[v.idx['e']]=E
            if E+L>M:continue
            if E+L+sum(r.names[j][1:]!="0" for j in key)>M:continue
            z=store[tuple(key)]
            m=tuple(new)
            z[m]=z.get(m,0)+c
        print(name,"blocks",len(store),flush=True)
        for key,sub in store.items():
            y=v.ctx.from_dict(sub)
            for a0,u in group(v,y,**wt).items():
                for d0 in range(M-a0+1):
                    z=prod(key,d0)
                    if z:out+=v.red(u*z)
        print(name,"size",len(out),flush=True)
        h,z=divmod(out,e*e*l*l)
        print(name,"rem",len(z),str(z)[:200],flush=True)
        assert not z
        return trim(h*g["w"],N)
    work={name:pull(name) for name in names}
    v.solve(N)
    for key,f in work.items():
        h=v.map(v.plug(f,'a',v.solution,N,wt),b=b+h0)
        print(key,"total",len(h),flush=True)
        for i,u in sorted(v.pieces(h).items()):
            print(key,i,len(u),flush=True)
            for j,y in sorted(group(v,u,b=4,s=7,l=2,k=2,ki=-2).items()):
                print("m/2",j,sy.factor(coeff(v,y,envx())),flush=True)
    return v
