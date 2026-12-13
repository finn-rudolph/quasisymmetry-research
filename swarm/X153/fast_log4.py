"""Indicial test at the fast fixed point allowing logarithmic coefficients."""
from compact import *
from infty_series import Infinity, lru_cache
from pole7 import build
class Log(Infinity):
    def jets(self,N):
        P,T,V,X=[self.red(x+y) for x,y in zip(self.X,self.V)],self.U,self.V,self.X
        env=[X]
        for f in (P,T):
            for i in range(9):
                env.append(f)
                if i<8:f=[self.su(V[j-t]*(f[t]*(i+1-t)-f[t].derivative(self.idx["W"])) for t in range(j+1)) for j in range(N+1)]
        @lru_cache(maxsize=None)
        def prod(key,j):
            if not key:return self.one if not j else self.zero
            return self.su(prod(key[:-1],j-i)*env[key[-1]][i] for i in range(j+1) if env[key[-1]][i])
        def val(h,k):
            return self.su(f*prod(key,k-d) for (key,d),f in h.items() if k>=d)
        return prod,val
    def evaluate(self,N,chosen=None):
        out=super().evaluate(N,chosen)
        out["Ric"]-=self.su(self.V[N-i]*self.X[i].derivative(self.idx["W"]) for i in range(N+1))
        return out
    def eval(self,X,V,U):
        self.X.append(X);self.V.append(V);self.U.append(U)
        f=self.evaluate(len(self.U)-1)
        for k,h in f.items():print('order',len(self.U)-1,k,len(h),h if len(h)<56 else '-',flush=True)
        return f
def fast():
    r=Log(3,2,build(True))
    g=r.g
    X,V,U,t,A,P,Z,R,H,W,Y,J=[g[k] for k in "X V U t A P Z R H W Y J".split()]
    r.norm()
    f=r.eval(A,P,t)
    assert f['N']==-32*P
    r.replace({'P':r.zero})
    f=r.eval(X,Z+P*W,U)
    for k,v in [('Ric','X'),('Q','P'),('C','U')]:
        if not f[k].derivative(r.idx[v]):continue
        val=r.pivot(f[k],v)
        print('solved',v,val,flush=True)
        f=r.plug(f,{v:val})
        r.replace({v:val})
    print('order 2 remaining',[(k,h) for k,h in f.items() if h],flush=True)
    ff=r.eval(X+W*P,V+W*Y,R+W*H+W**2*J)
    for key,k in [("Ric","P"),("Ric","X"),("Q","Y"),("Q","V"),("C","J"),("C","H")]:
        u=ff[key];p=r.parts_log(u) if False else r.g["W"]
        h=u.derivative(r.idx["W"]) if k in ["P","Y","J"] else u.subs(dict(W=0))
        if h.derivative(r.idx[k]):
            val=r.pivot(h,k);ff=r.plug(ff,{k:val});r.replace({k:val})
            print("lifted",k,len(val),flush=True)
    for key,h in ff.items():
        if h:print("restr",key,len(h),h if len(h)<65 else ("log",h.derivative(r.idx["W"])),flush=True)
    return r
if __name__=='__main__':fast()
