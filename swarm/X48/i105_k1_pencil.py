# Last updated 2026-11-27 10:42 by X48
"""Quadratic K1 pencil in the extension fields of the two quartic factors."""
import argparse
from functools import lru_cache
from itertools import combinations
import pickle

from flint import nmod_poly
from i105_exact import P,FREE,Laurent,SCRATCH,data,g_coefficient
from i105_order2 import (load_normal,normalized_direction,rank_minors,evaluate_series,
                         row_operations)


def red(c):
    return int(c.p)*pow(int(c.q),-1,P)%P


class QuadraticPolynomial:
    """A polynomial in b over F_p[H]/(H² + linear H + constant)."""

    def __init__(self,ring,u,v):
        self.ring=ring
        self.u,self.v=u,v

    def __bool__(self):
        return bool(self.u or self.v)

    def __add__(self,other):
        if isinstance(other,int):
            if not other:
                return self
            other=self.ring.constant(other)
        return QuadraticPolynomial(self.ring,self.u+other.u,self.v+other.v)

    __radd__=__add__

    def __neg__(self):
        return QuadraticPolynomial(self.ring,-self.u,-self.v)

    def __sub__(self,other):
        return self+-other

    def __mul__(self,other):
        if isinstance(other,int):
            return QuadraticPolynomial(self.ring,self.u*other,self.v*other)
        mixed=self.v*other.v
        return QuadraticPolynomial(self.ring,
            self.u*other.u-self.ring.base0*mixed,
            self.u*other.v+self.v*other.u-self.ring.base1*mixed)

    __rmul__=__mul__

    def __pow__(self,exponent):
        result=self.ring.one
        base=self
        while exponent:
            if exponent%2:
                result*=base
            base*=base
            exponent//=2
        return result

    def degree(self):
        return max(self.u.degree(),self.v.degree())

    def coefficient(self,j):
        return int(self.u[j]),int(self.v[j])

    def divmod(self,other):
        degree=other.degree()
        inverse=self.ring.inv(self.ring.element(*other.coefficient(degree)))
        q,r=self.ring.zero,self
        while r.degree()>=degree:
            previous=r.degree()
            shift=previous-degree
            coeff=self.ring.element(*r.coefficient(previous))*inverse
            term=coeff*self.ring.variable**shift
            q+=term
            r-=term*other
            assert r.degree()<previous,(previous,other.coefficient(degree),inverse.coefficient(0),
                                       r.coefficient(previous))
        return q,r

    def __truediv__(self,other):
        q,r=self.divmod(other)
        assert not r
        return q

    def gcd(self,other):
        a,b=self,other
        while b:
            a,b=b,a.divmod(b)[1]
        if a:
            a*=self.ring.inv(self.ring.element(*a.coefficient(a.degree())))
        return a


class SeriesRing:
    def __init__(self,coefficients):
        self.base0,self.base1,monic=coefficients
        assert monic==1
        self.prime=P
        self.ctx=self
        self.zero,self.one=self.constant(0),self.constant(1)
        self.variable=QuadraticPolynomial(self,nmod_poly([0,1],P),nmod_poly([],P))

    def norm(self,f):
        return f

    def constant(self,c):
        return self.element(c,0)

    def element(self,u,v):
        return QuadraticPolynomial(self,nmod_poly([u],P),nmod_poly([v],P))

    def inv(self,f):
        assert f.degree()==0
        u,v=f.coefficient(0)
        conjugate=u-self.base1*v
        factor=pow((u*conjugate+self.base0*v*v)%P,-1,P)
        return self.element(conjugate*factor%P,-v*factor%P)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbit",type=int,choices=[0,1])
    parser.add_argument("--spot",action="store_true")
    args=parser.parse_args()
    if args.spot and args.orbit is None:
        parser.error("--spot requires --orbit")
    chart=Laurent(FREE)
    names,graph,normal,M,pivots,rows,cols,*_=load_normal(chart)
    R,_=normalized_direction()
    minors={}
    for ii,d in rank_minors(M,rows,cols,chart).items():
        f,rem=chart.divide(d,R)
        assert not rem
        minors[ii]=f
    src,_,polys,*_=data()
    with (SCRATCH/"i105_k1_chart.pkl").open("rb") as obj:
        H,v=pickle.load(obj)
    F=nmod_poly(list(map(red,H)),P)
    jc=[names.index(n) for n in normal]
    pg=names.index("pg")
    jetc=[(j,g_coefficient(f,0,src).derivative(j)) for f in polys for j in jc]
    for orbit,(fac,_) in enumerate(F.factor()[1]):
        if args.orbit is not None and orbit!=args.orbit:
            continue
        ring=SeriesRing([int(c) for c in fac.coeffs()])
        val=[]
        for f in v:
            if f is None:
                val.append(ring.variable)
            else:
                values=nmod_poly([red(c) for c in f],P)%fac
                val.append(ring.element(int(values[0]),int(values[1])))

        @lru_cache(maxsize=None)
        def power(j,e):
            return val[j]**e

        def at(f):
            w=ring.zero
            for m,c in f.to_dict().items():
                x=ring.constant(red(c))
                for j,e in enumerate(m):
                    if e:
                        x*=power(j,e)
                w+=x
            return w

        X=[at(f) for f in graph]
        C=[[*(at(M[i][j]) for j in cols),-at(M[i][-1])] for i in rows]
        zeros=[ring.zero]*len(names)
        raw=[evaluate_series(f,ring,X,zeros,0)[0] if f else ring.zero for _,f in jetc]
        J=[raw[len(jc)*i:len(jc)*(i+1)] for i in range(len(polys))]
        print("factor",[int(c) for c in fac.coeffs()],"first derivatives evaluated",flush=True)
        minor2=[]
        for i,j in combinations(range(len(rows)),2):
            for k in range(3):
                v0=C[i][k]*C[j][3]-C[i][3]*C[j][k]
                if v0:
                    minor2.append((i,j,k,v0))
        minor2.sort(key=lambda x:x[-1].degree())
        uncovered=None
        for i,j,k,d in minor2:
            if uncovered is not None and uncovered.gcd(d).degree()==uncovered.degree():
                continue
            complement=[l for l in range(3) if l!=k]
            def ker(l):
                res=[ring.zero]*4
                res[l]=d
                res[k]=-C[i][l]*C[j][3]+C[i][3]*C[j][l]
                res[3]=-C[i][k]*C[j][l]+C[i][l]*C[j][k]
                assert not res[3]
                assert all(not sum(a*b for a,b in zip(row,res)) for row in C)
                return res
            u0,u1=map(ker,complement)

            def quadratic(v0,check=False):
                full={l:a for l,a in zip(cols,v0[:3])}
                for n,l in reversed(pivots):
                    full[l]=at(M[n][-1])*v0[3]-sum(at(M[n][j])*a for j,a in full.items())
                Y=[ring.zero]*len(names)
                for i,c0 in full.items():
                    Y[jc[i]]=c0
                Y[pg]=v0[3]
                r=[]
                if check:
                    base0,base1=map(int,fac.coeffs()[:2])
                    zero,one=(0,0),(1,0)

                    def plus(a,b):
                        return ((a[0]+b[0])%P,(a[1]+b[1])%P)

                    def prod(a,b):
                        u,v=a
                        w,z=b
                        return ((u*w-base0*v*z)%P,(u*z+v*w-base1*v*z)%P)

                    def prod3(a,b):
                        return (prod(a[0],b[0]),plus(prod(a[0],b[1]),prod(a[1],b[0])),
                                plus(plus(prod(a[0],b[2]),prod(a[1],b[1])),prod(a[2],b[0])))

                    x0=[f.coefficient(0) for f in X]
                    y0=[f.coefficient(0) for f in Y]

                    @lru_cache(maxsize=None)
                    def power_in_time(j,e):
                        if not e:
                            return one,zero,zero
                        return prod3(power_in_time(j,e-1),(x0[j],y0[j],zero))

                for i,f in enumerate(polys):
                    if i==32:
                        r.append(ring.zero)
                    else:
                        p0,p1,p2=evaluate_series(f,ring,X,Y,2)
                        assert not p0 and not p1
                        r.append(p2)
                        if check:
                            acc=(zero,zero,zero)
                            for m,c0 in f.to_dict().items():
                                term=((red(c0),0),zero,zero)
                                for j,e in enumerate(m):
                                    if e:
                                        term=prod3(term,power_in_time(j,e))
                                acc=tuple(plus(a,b) for a,b in zip(acc,term))
                            assert acc==(zero,zero,p2.coefficient(0))
                if check:
                    power_in_time.cache_clear()
                    print("direct truncated univariate time calculation agrees at b=0",flush=True)
                return [r0 for i,r0 in enumerate(row_operations(r,J,pivots,ring)) if i in rows]

            Q0=quadratic(u0,check=args.spot)
            if args.spot:
                return
            Q1=quadratic(u1)
            Q01=quadratic([a+b for a,b in zip(u0,u1)])
            L=[]
            for m in rows:
                ids=(rows[i],rows[j],m)
                if len(set(ids))<3:
                    L.append(ring.zero)
                    continue
                sign=(-1)**sum(a>b for l,a in enumerate(ids) for b in ids[l+1:])
                q0=minors.get(tuple(sorted(ids)))
                L.append(sign*at(q0) if q0 else ring.zero)
            A=[[r[k],r[3],l0,x,z-x-y,y] for r,l0,x,y,z in zip(C,L,Q0,Q1,Q01)]

            @lru_cache(maxsize=None)
            def det(ii,j=0):
                if not ii:
                    return ring.one
                return sum(((-1)**k*A[i][j]*det(ii[:k]+ii[k+1:],j+1)
                            for k,i in enumerate(ii) if A[i][j]),ring.zero)

            gd=ring.zero
            for inds in combinations(range(len(A)),6):
                gd=gd.gcd(det(inds))
                if gd.degree()==0:
                    break
            det.cache_clear()
            assert gd
            raw=gd.degree()
            while (g:=gd.gcd(d)).degree()>0:
                gd/=g
            print("rows",rows[i],rows[j],"column",normal[cols[k]],"pivot degree",d.degree(),
                  "6-minor gcd",raw,"guarded failure",gd.degree(),flush=True)
            exceptions=gd*d
            uncovered=exceptions if uncovered is None else uncovered.gcd(exceptions)
            if uncovered.degree()==0:
                break
        print("uncovered degree",uncovered.degree(),flush=True)
        assert uncovered.degree()==0


if __name__=="__main__":
    main()
