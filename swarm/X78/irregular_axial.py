"""Small parameters n=1/x and L=tx when the center has maximal pole order."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq,fmpq_mpoly_ctx
from irregular_jets import NAMES,exact_rows,deriv,x as jx,s as js
from irregular_cone import Jet

VARS=("s","y","z","b",*NAMES[NAMES.index("y10")+1:])
C=fmpq_mpoly_ctx.get(VARS); V=dict(zip(VARS,C.gens()))
s,y,z,b=[V[k] for k in VARS[:4]]
zero=C.constant(0); one=C.constant(1);V["omF"]=C.constant(4)
class Axial(Jet):
    def E(self,f,A,B,weight=0):
        out=defaultdict(lambda:zero)
        def push(m,l,c):
            if self.okay(m,l) and c:out[m,l]+=c
        for (m,l),v in f.items():
            d=m-l-weight
            push(m,l,(d-2*l)*v+z*v.derivative(1))
            push(m+1,l,2*l*s*v)
            push(m+2,l,-V["hF"]*d*v)
            push(m+3,l+1,-2*b*y*d*v)
            push(m+4,l+2,b*b*d*v)
            for (i,j),a in A.items():push(i+m,j+l,a*v.derivative(0))
            for (i,j),a in B.items():push(i+m,j+l,a*v.derivative(2))
        return {p:v for p,v in out.items() if v}
    def mul(self,f,g):
        out=defaultdict(lambda:zero)
        for (i,j),a in f.items():
            for (k,l),bb in g.items():
                if self.okay(i+k,j+l):out[i+k,j+l]+=a*bb
        return {p:v for p,v in out.items() if v}
    def eval(self,rows,A,B):
        env={}
        for key,f in (("s",A),("y",{(0,0):z})):
            for i in range(1,8):
                env[key+str(i)]=f
                f=self.E(f,A,B,i)
        @lru_cache(None)
        def product(factors):
            if not factors:return {(0,0):one}
            return self.mul(env[factors[0]],product(factors[1:]))
        results=[]
        for row,offset in rows:
            groups=defaultdict(lambda:zero)
            for e,co in row.terms():
                n=int(e[0]);m=n+offset-int(e[1]);v=C.constant(co); factors=[]
                for name,pwr in zip(NAMES[2:],e[2:]):
                    if not pwr:continue
                    pwr=int(pwr)
                    if name in env:
                        factors.extend([name]*pwr);m-=int(name[1:])*pwr
                    else:v*=V[name]**pwr
                groups[m,n,tuple(factors)]+=v
            out=defaultdict(lambda:zero)
            for (m,n,facs),co in groups.items():
                if not co:continue
                assert m>=0,(m,n,facs,co)
                if not self.okay(m,n):continue
                for (i,j),a in product(facs).items():
                    if self.okay(m+i,n+j):out[m+i,n+j]+=a*co
            results.append({p:v for p,v in out.items() if v})
        return results

def main():
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    eng=Axial((1,1))
    A,B=eng.solve(c,w)
    print("A0",A.get((0,0)),"B0",B.get((0,0)),flush=True)
    pp,mm=eng.eval([(pol,3),(mix,3)],A,B)
    assert (0,0) not in pp
    hh=V["hF"]*V["omG"]
    assert pp[(1,0)]==-8*s-6*hh and pp[(0,1)]==-720*s-480*hh
    assert A[(0,0)]==-3*s-2*hh
    print("P leading n and L coefficients",pp[(1,0)],pp[(0,1)],flush=True)
    print("EXIT 0")

if __name__=="__main__":main()
