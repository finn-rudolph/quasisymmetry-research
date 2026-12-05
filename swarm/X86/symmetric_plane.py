"""Transfer rate equations to the sum and product of their two roots."""
from flint import fmpq_mpoly_ctx
from functools import lru_cache
from itertools import combinations


class Symmetric:
    def __init__(self):
        self.B=fmpq_mpoly_ctx.get(("s","p"))
        self.s,self.p=self.B.gens();self.zero=self.B.constant(0);self.one=self.B.constant(1)
    @lru_cache(None)
    def powers(self,n):
        if n==0:return 2*self.one,self.zero
        if n==1:return self.s,self.one
        a,b=self.powers(n-1);c,d=self.powers(n-2)
        return self.s*a-self.p*c,self.s*b-self.p*d
    def parts(self,f):
        values={tuple(map(int,e)):v for e,v in f.terms()}
        A,B=self.zero,self.zero
        for i,j in {tuple(sorted(e,reverse=True)) for e in values}:
            v=values.get((i,j),0)
            if i==j:A+=v*self.p**i;continue
            w=values.get((j,i),0)
            L,M=self.powers(i-j)
            A+=((v+w)*self.p**j*L)/2
            B+=((v-w)*self.p**j*M)/2
        return A,B
    def system(self,forms,guard):
        raw=guard.context()
        r,h=raw.gens()
        guard=guard.gcd(guard.compose(h,r,ctx=raw))
        guard=guard//guard.gcd(guard.derivative("r")).gcd(guard.derivative("h"))
        ag,bg=self.parts(guard)
        disc=self.s**2-4*self.p
        assert not ag or not bg
        guard=ag if ag else disc*bg
        eq=[];mixed=[]
        for name,f in forms.items():
            a,b=self.parts(f)
            assert a.compose(r+h,r*h,ctx=raw)+(r-h)*b.compose(r+h,r*h,ctx=raw)==f
            print(name,"sum/product parts",len(a),len(b),flush=True)
            if b:mixed.append((a,b));eq.append(a*a-disc*b*b)
            elif a:eq.append(a)
        for (a,b),(c,d) in combinations(mixed,2):
            eq.extend([a*d-b*c,a*c-disc*b*d])
        out=[]
        for f in eq:
            if not f:continue
            while True:
                t=f.gcd(guard)
                if t.is_constant():break
                f=f//t
            f=f/f.leading_coefficient()
            if not any(f==g for g in out):out.append(f)
        return out,guard
