"""Principal system at kappa=0 for bounded X=-k^2 sigma and S=k k'/nu.

Angular coordinates are u and V=k^2 v. Leading transverse shapes carry
k^(5-6m) nu^(2m-2), tangential shapes k^(8-6m) nu^(2m-3).
"""
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx


def top_rows(maxm=5):
    rc = fmpq_mpoly_ctx.get(["u","V","X","S","F"])
    u,v,x,s,f = rc.gens()
    zero = rc.constant(0)
    spin = -(2*x*s+x*x+1)/2
    xy = {1:(u,v-x*u)}
    zz = {1:zero}

    def angle(p):
        return -v*p.derivative(0)

    def transport(p, weight):
        return s*(weight*p+2*v*p.derivative(1))

    def ds(i):
        a,b = xy[i]
        return transport(a,5-6*i)-spin*b,transport(b,5-6*i)+spin*a

    def field(i):
        a,b = ds(i)
        return a+angle(xy[i][0]),b+angle(xy[i][1])

    def pairs(n):
        return [(i,n-i) for i in xy if n-i in xy]

    def e1(n):
        return sum((j*(a*xy[j][0]+b*xy[j][1]) for i,j in pairs(n) for a,b in [field(i)]),zero)

    def projected(n):
        first = e1(n)
        second = sum((a*angle(xy[j][0])+b*angle(xy[j][1]) for i,j in pairs(n) for a,b in [field(i)]),zero)
        quo,rem = divmod(second-angle(first)/n,v*v)
        assert rem==0
        return quo

    def det(n):
        return sum((xy[i][0].derivative(0)*xy[j][1].derivative(1)
                    -xy[i][1].derivative(0)*xy[j][0].derivative(1) for i,j in pairs(n)),zero)

    def c(p,j,m):
        return rc.from_dict({(0,0,*mon[2:]):co for mon,co in p.to_dict().items() if mon[:2]==(m-1-j,j)})

    assert projected(2) == 0 and det(2) == 1
    out = {}
    for m in range(2,maxm+1):
        z = -e1(m)/m
        products = sum((a*c+b*d for i,j in pairs(m) for a,b in [field(i)] for c,d in [ds(j)]),zero)
        a = (2*transport(z,8-6*m)+angle(z)+products)/2
        xy[m] = (a,zero)
        b = -det(m+1).integral(1)
        zz[m] = z
        xy[m] = (a,b+f*u**m)
        assert det(m+1) == 0
        R = projected(m+1)
        c1 = c(R,1,m)
        lin = -fmpq(m*(m-1),m+1)
        assert c1.derivative(4) == rc.constant(lin)
        fs = -(c1-lin*f)/lin
        xy[m] = (a,b+fs*u**m)
        R = projected(m+1)
        assert c(R,1,m)==0
        out.update({f"C{m}{j}":c(R,j,m) for j in range(2,m)})
        out[f"Q{m}"] = (m-1)*c(R,0,m)
    return out


def main():
    X,S = sp.symbols("X S")
    rows = top_rows()
    ex = {nm:sp.sympify(str(p).replace("^","**"),locals={"X":X,"S":S}) for nm,p in rows.items()}
    for nm,p in ex.items():
        factors = sp.factor_list(p,X,S)
        print(nm, "terms",len(rows[nm]),"factors",[(str(f) if len(str(f))<170 else f"degree {sp.Poly(f,X,S).total_degree()}",d)
                                                      for f,d in factors[1]],flush=True)
    for m in range(2,6):
        block = [p for nm,p in ex.items() if int(nm[1])<=m]
        h = sp.factor(sp.gcd_list(block))
        print(f"through level {m+1} common factor",h,flush=True)
        if m>=3:
            gb = sp.groebner([sp.cancel(p/h) for p in block],S,X)
            print("residual lex basis", [sp.factor(p) for p in gb],flush=True)


if __name__=="__main__":
    main()
