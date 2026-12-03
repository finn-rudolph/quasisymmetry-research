"""Highest exact differential layers of the raw rows with Tz bounded."""
from collections import defaultdict
from functools import lru_cache
import sys
from pathlib import Path
from flint import fmpq as Q, fmpq_mpoly_ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from alt1_faces import PARAMS,raw

ROWS=("C3","L4_W11","W30","W31","H30","H31","H40","H41")

class Harmonics:
    def __init__(self, order):
        self.order=order
        names=["x","b"]+[f"l{j}" for j in range(7)]+[f"z{j}" for j in range(7)]+sorted(PARAMS)
        self.ring=C=fmpq_mpoly_ctx.get(tuple(names))
        self.g=g=dict(zip(names,C.gens()))
        self.zero=zero=C.constant(0)
        x,b,l,z=(g[k] for k in ("x","b","l0","z0"))
        efield={names.index(k+str(j)):g[k+str(j+1)] for k in ("l","z") for j in range(6)}
        self.q=qmap={}
        for stem,sgn in (("Q",1),("Qb",-1)):
            q=[zero for i in range(order+1)]
            q[0]=sgn*z/4
            q[1]=(2*x-l)/4
            if order>=3:q[3]=sgn*b/4
            for j in range(7):
                qmap[stem+str(j)]=q
                if j==6:break
                nxt=[zero for i in range(order+1)]
                for i,y in enumerate(q):
                    if not y:continue
                    nxt[i]-=sgn*z*y
                    if i+3<=order:nxt[i+3]+=sgn*b*y
                    if i+1<=order:
                        Ey=sum((y.derivative(n)*rhs for n,rhs in efield.items()),zero)
                        nxt[i+1]+=((j+1-i)*y-Ey)*l/2+(g["hF"]-x*x)*y.derivative(0)
                    if i+2<=order:nxt[i+2]+=b*z*y.derivative(0)
                q=nxt

    def mul(self,p,q):
        return [sum((p[j]*q[i-j] for j in range(i+1) if p[j] and q[i-j]),self.zero)
                for i in range(self.order+1)]

    def row(self,name):
        rows=raw(name)
        def degree(key):
            return key[0]+sum((int(v.lstrip("Qb"))+1)*e for v,e in key[3] if v.startswith("Q"))
        top=max(map(degree,rows))
        grouped=defaultdict(lambda:self.zero)
        for key,c in rows.items():
            shift=top-degree(key)
            if shift>self.order:continue
            k,xp,bp,mon=key
            factor=Q(c.numerator,c.denominator)*self.g["x"]**xp*self.g["b"]**bp
            jets=[]
            for v,e in mon:
                if v=="I":factor*=(-1)**(e//2)
                elif v in PARAMS:factor*=self.g[v]**e
                else:jets.extend([v]*e)
            grouped[shift,tuple(sorted(jets))]+=factor
        @lru_cache(None)
        def prod(keys):
            if not keys:return [self.ring.constant(1)]+[self.zero]*self.order
            return self.mul(prod(keys[:-1]),self.q[keys[-1]])
        out=[self.zero for i in range(self.order+1)]
        for (shift,keys),p in grouped.items():
            for j,v in enumerate(prod(keys)[:self.order+1-shift]):
                out[j+shift]+=p*v
        prod.cache_clear()
        return top,out

if __name__=="__main__":
    h=Harmonics(int(sys.argv[1]) if len(sys.argv)>1 else 5)
    for n in ROWS:
        top,row=h.row(n)
        print(n,"nominal",top,"sizes",[len(f) for f in row],flush=True)
    print("EXIT 0")
