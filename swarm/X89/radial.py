"""Rank-two implicit algebra in the a=1 chart of the radial position degeneration."""
import argparse
from collections import defaultdict
from functools import cache
from itertools import combinations

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

from generators import DEGREES, STATE_DEGREES, data, own


class Radial:
    def __init__(self, degree, weights, case, symbolic=(), position=(1,3,5), indices=range(24),
                 reparam=False):
        self.degree=degree
        self.wz,self.wh=weights
        self.ring=fmpq_mpoly_ctx.get(("z","h",*symbolic))
        self.zero=self.ring.constant(0)
        self.one=self.ring.constant(1)
        self.z,self.h,*par=self.ring.gens()
        self.par=dict(zip(symbolic,par))
        self.F={}
        vals=dict.fromkeys(own.PROF,0)
        vals.update(case)
        image={p:self.par.get(p,self.one*vals[p]) for p in own.PROF}
        if reparam:
            def parameter(p):
                return self.par.get(p,self.one*case.get(p,0))
            image["omF"]=4+parameter("g")
            image["lFG"]=(parameter("k")-image["omF"]*image["omG"])/2
            image["mFGG"]=parameter("b")-image["omF"]*image["lGG"]
        images=[image[p] for p in own.PROF]
        @cache
        def prof_value(prof):
            val=self.one
            for b,k in zip(images,prof):
                if k:
                    val*=b**k
            return val
        @cache
        def unit(T,C,D):
            return fmpq(position[0])**T*fmpq(position[1])**C*fmpq(position[2])**D
        for i in indices:
            terms=defaultdict(lambda:defaultdict(fmpq))
            for (T,C,D,a,u,v,e,*prof),co in data(i):
                vd=a+u+v+2*e
                hz=DEGREES[i]-vd
                zz=STATE_DEGREES[i]-(T+C+D)-vd
                if self.wz*zz+self.wh*hz>degree:
                    continue
                val=prof_value(tuple(prof))
                if val:
                    coeff=co*unit(T,C,D)
                    line=terms[u,v,e]
                    for m,q in val.terms():
                        line[zz,hz,*m[2:]]+=coeff*q
            self.F[i]={m:self.ring.from_dict(line) for m,line in terms.items() if any(line.values())}
        self.pivots,self.inv=self.jacobian()

    def cut(self,p,n):
        return self.ring.from_dict({m:c for m,c in p.terms() if self.wz*m[0]+self.wh*m[1]<=n})

    def jacobian(self):
        # Columns in k[x]/(x^2): P_v, P_e, and P(x,-x,x)/x^2.
        # The last is the derivative with respect to the right-hand side of x^2=s0+s1*x.
        rows={}
        for i,f in self.F.items():
            mat=[[fmpq(0),fmpq(0)] for _ in range(3)]
            for (u,v,e),coeff in f.items():
                q=coeff.to_dict().get((0,)*self.ring.nvars(),0)
                sign=(-1)**v
                d=u+v+e
                if 1<=d<=2:
                    mat[0][d-1]-=sign*v*q
                    mat[1][d-1]+=sign*e*q
                if 2<=d<=3:
                    mat[2][d-2]+=sign*q
            rows[i]=mat
        preference=[i for i in (0,3,6,9,12,15,18,21,*range(24)) if i in rows]
        for ids in combinations(dict.fromkeys(preference),3):
            mat0=fmpq_mat([[p[0] for p in rows[i]] for i in ids])
            if mat0.det():
                mat1=fmpq_mat([[p[1] for p in rows[i]] for i in ids])
                inv=mat0.inv()
                return ids,(inv,-inv*mat1*inv)
        raise ValueError("no rank-three pivot")

    def evaluate(self,values,n,indices):
        v,e,s=values
        unity=(self.one,self.zero)
        x=(self.zero,self.one)
        def multiply(f,g):
            a,b=f
            c,d=g
            bd=self.cut(b*d,n)
            return self.cut(a*c+bd*s[0],n),self.cut(a*d+b*c+bd*s[1],n)
        @cache
        def mon(u,j,k):
            if u:
                return multiply(mon(u-1,j,k),x)
            if j:
                return multiply(mon(0,j-1,k),v)
            if k:
                return multiply(mon(0,0,k-1),e)
            return unity
        result={}
        for i in indices:
            A=B=self.zero
            for ex,co in self.F[i].items():
                c=self.cut(co,n)
                if c:
                    g=mon(*ex)
                    A+=g[0]*c
                    B+=g[1]*c
            result[i]=self.cut(A,n),self.cut(B,n)
        return result

    def solve(self):
        values=[(self.zero,-self.one),(self.zero,self.one),(self.zero,self.zero)]
        m0,m1=self.inv
        for n in range(1,self.degree+1):
            r=self.evaluate(values,n,self.pivots)
            assert all(self.cut(c,n-1)==0 for pair in r.values() for c in pair)
            a,b=zip(*(r[i] for i in self.pivots))
            for j in range(3):
                v,w=values[j]
                for k in range(3):
                    v-=a[k]*m0[j,k]
                    w-=b[k]*m0[j,k]+a[k]*m1[j,k]
                values[j]=v,w
        rem=self.evaluate(values,self.degree,self.F)
        for i in self.pivots:
            assert not any(rem[i])
        for f,g in rem.values():
            assert all(m[1]>0 for p in (f,g) for m,c in p.terms())
        return values,{i:(a//self.h,b//self.h) for i,(a,b) in rem.items() if i not in self.pivots}


def sample(name):
    if name=="zero":
        return {"omF":4}
    if name=="g":
        return {"omF":5}
    if name=="l":
        return {"omF":4,"lFG":1}
    return {p:(4 if p=="omF" and name in ("mp1","omF4") else
               -2*(own.PROF.index("omG")+1) if p=="lFG" and name=="mp1" else
               j+1) for j,p in enumerate(own.PROF)}


def front(poly):
    terms=sorted({m[:2] for m,c in poly.terms()})
    result=[]
    for m in terms:
        if not result or m[1]<result[-1][1]:
            result.append(m)
    return result


def diagnostic(r,values,rem):
    A,B=values[2]
    print("pivot rows",r.pivots,"quadratic x^2=s0+s1*x; fronts",front(A),front(B))
    for i,(a,b) in rem.items():
        print(i,"A",front(a),"B",front(b))
    for i,(a,b) in rem.items():
        norm=a*a+a*b*B-b*b*A
        print(i,"norm",front(norm))
    i=next(iter(rem))
    a,b=rem[i]
    for j,(c,d) in rem.items():
        if j!=i:
            print((i,j),"minor",front(a*d-b*c))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("case",choices=["zero","g","l","rand","mp1","omF4"])
    ap.add_argument("--degree",type=int,default=12)
    ap.add_argument("--weights",nargs=2,type=int,default=(1,1))
    ap.add_argument("--symbolic",nargs="*",default=[])
    args=ap.parse_args()
    r=Radial(args.degree,args.weights,sample(args.case),args.symbolic)
    vals,rem=r.solve()
    diagnostic(r,vals,rem)
