"""High-weight expansion on the free polar chart. D raises weight by at most one."""
from polar import derive,weights,group
from finite import weights as raw_weights
from speed import raw
from collections import defaultdict

class Project:
    def __init__(self,r,N):
        self.r=r
        self.N=N
        self.ds=ds=[{} for _ in range(N+1)]
        for name in ("x","k","ki","p","T","G","gi","a","b","b1"):
            h=weights.get(name,0)+1
            for d,f in group(r,r.derivatives[name],**weights).items():
                assert d<=h
                if h-d<=N:ds[h-d][r.idx[name]]=f
    def D(self,p,i):
        r=self.r
        if not p:return r.zero
        deg=p.degrees()
        return r.red(sum((p.derivative(j)*f for j,f in self.ds[i].items() if deg[j]>0),r.zero))
    def next(self,f):
        return [sum((self.D(f[i-j],j) for j in range(i+1)),self.r.zero) for i in range(self.N+1)]
    def jets(self,t):
        r=self.r
        N=self.N
        self.im=im={}
        for name,y in zip(("P","T"),(r.g['p'],r.g['T'])):
            v=[y]+[r.zero]*N
            for j in range(9):
                im[t.idx[f"{name}{j}"]]=v
                if j<8:v=self.next(v)
                print('jet',name,j,[len(x) for x in v],flush=True) if j==7 else None
        self.t=t
        self.send={j:r.idx[name] for j,name in enumerate(t.names) if name in r.idx}
        self.cache={():[r.one]+[r.zero]*N}
    def product(self,q):
        if q not in self.cache:
            u=self.product(q[:-1])
            v=self.im[q[-1]]
            self.cache[q]=[self.r.red(sum((u[i-j]*v[j] for j in range(i+1)),self.r.zero)) for i in range(self.N+1)]
        return self.cache[q]
    def image(self,f,m):
        r=self.r
        blocks=defaultdict(dict)
        for mon,c in f.to_dict().items():
            key=[]
            idx=[0]*len(r.names)
            for j,e in enumerate(mon):
                if not e:continue
                if j in self.im:key.extend([j]*int(e))
                else:idx[self.send[j]]=e
            h=blocks[tuple(key)]
            h[tuple(idx)]=h.get(tuple(idx),0)+c
        out=[r.zero]*(m+1)
        for key,co in blocks.items():
            coeff=r.ctx.from_dict(co)
            z=self.product(key)
            for i in range(m+1):out[i]+=r.red(coeff*z[i])
        return out
    def graded(self,f):
        r=self.r;N=self.N
        parts=group(self.t,f,**raw_weights(1))
        d=max(parts)
        ans=[r.zero]*(N+1)
        for i in range(N+1):
            if d-i not in parts:continue
            y=self.image(parts[d-i],N-i)
            for j,z in enumerate(y):
                ans[i+j]+=z
        return d,ans

def high(N=2):
    r,F=derive()
    t,fs=raw(4)
    w=Project(r,N)
    w.jets(t)
    out={}
    for name in ['Q2','C32','Q3','C42','C43','Q4']:
        d,part=w.graded(fs[name])
        print(name,d,[len(f) for f in part],flush=True)
        for j,z in enumerate(part):
            if z:
                out[name]=(d-j,z)
                print("top",d-j,z if len(z)<24 else [(s,i) for s,i in zip(r.names,z.degrees()) if i>0],flush=True)
                break
    return r,out
if __name__=='__main__':
    import sys
    high(*map(int,sys.argv[1:]))
