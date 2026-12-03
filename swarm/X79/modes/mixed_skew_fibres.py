"""Exact fibres of the finite projection on the generic skew round Jordan chart."""

from flint import fmpq_poly, fmpq, nmod_poly
from mixed_reduced import skew_generic,universal

# In K=Q[g]/q(g), a polynomial in the remaining variable is a list of K-elements.
def trim(a):
    while a and not a[-1]:a.pop()
    return a

def divmod_in_field(a,b,q):
    rem=a.copy();quo=[q*0 for _ in range(max(0,len(a)-len(b)+1))]
    gcd,inv,_=b[-1].xgcd(q)
    assert gcd.degree()==0
    inv=inv/gcd[0]
    while len(rem)>=len(b):
        n=len(rem)-len(b);c=rem[-1]*inv%q;quo[n]=c
        for j,v in enumerate(b):rem[n+j]-=c*v%q
        trim(rem)
    return trim(quo),rem

def gcd_in_field(a,b,q):
    while b:
        _,c=divmod_in_field(a,b,q);a,b=b,c
    if not a:return []
    gc,iv,_=a[-1].xgcd(q);assert gc.degree()==0
    return [v*iv%q/gc[0] for v in a]

def remove_units(poly,units,q):
    for unit in units:
        while len(poly)>1:
            if len(unit)==2 and unit[1]==1:
                v,rem=divmod_in_field(poly,unit,q)
                if rem:break
                poly=v
                continue
            gc=gcd_in_field(poly,unit,q)
            if len(gc)<=1:break
            poly,rem=divmod_in_field(poly,gc,q)
            assert not rem
    return poly

def evaluate(f,q,variable,ell=None):
    degree=max(int(e[variable]) for e,v in f.terms()) if f else -1
    out=[fmpq_poly() for _ in range(degree+1)]
    g=fmpq_poly([0,1])
    for ex,v in f.terms():
        er,et,eg,el=map(int,ex)
        assert er==0 and (variable!=3 or et==0)
        coef=fmpq_poly([v])*((g**eg)%q)
        if variable==1:
            assert ell is not None
            coef=coef*((ell**el)%q)
        out[int(ex[variable])]+=coef%q
    return trim(out)

def main():
    rows=skew_generic(6,0)
    F=[row[3] for row in rows]
    ctx=F[0].context();rr,t,g,l=ctx.gens()
    low_names,original,guard=universal("skew",4,0)
    base=original[0][-1];C=base.derivative("rr");D=C*rr-base
    # Form the numerator of the pressure guard after rho=D/C.
    deg=int(guard.degrees()[0]);cast=ctx.constant
    w=cast(0)
    for e,v in guard.terms():
        er,et,eg,el=map(int,e)
        w+=v*t**et*g**eg*l**el*D**er*C**(deg-er)
    B=[]
    for f in F[1:]:
        p=F[0].resultant(f,"t")
        if not p:continue
        for unit in (g,2*g-2*l+3,2*g+2*l-1,2*g+2*l+1):
            while not p%unit:p=p//unit
        B.append(p)
    one=fmpq_poly([1]);G=fmpq_poly([0,1])
    # The two other rational linear factors are negative, while
    # 4g²-4g+5=(2g-1)²+4 has no real zeros.
    flex=[fmpq_poly([3,-24,20]),fmpq_poly([3,-382,-826,48500,-307408,840032,-1016928,400320])]
    for q in flex:
        assert len(q.factor()[1])==1 and q.factor()[1][0][1]==1
        polys=[evaluate(f,q,3) for f in B]
        forbidden=[[-G-fmpq(3,2),one],[G-fmpq(1,2),one],[G+fmpq(1,2),one]]
        # Divide the forbidden linear factors exactly in the number field, then
        # try to witness coprimality at a finite place without coefficient swell.
        reduced=[remove_units(f,forbidden,q) for f in polys]
        p=40009
        def red(v):
            return nmod_poly([int(z.p)*pow(int(z.q),-1,p)%p for z in v],p)
        modulus=min((f for f,e in red(q).factor()[1]),key=lambda f:f.degree())
        modular=[]
        for f in reduced:
            if not f:continue
            fq=[red(z)%modulus for z in f]
            if not fq[-1]:continue
            modular=gcd_in_field(modular,fq,modulus)
            if len(modular)==1:break
        print("q",q,"finite-place ell gcd degree",len(modular)-1,flush=True)
        if len(modular)==1:continue
        P=[]
        for f in reduced:
            P=gcd_in_field(P,f,q)
            if len(P)==1:break
        print("q",q,"remaining ell gcd degree",len(P)-1,flush=True)
        if len(P)==1:continue
        if len(P)!=2:print("UNFINISHED ell candidates",P,flush=True);raise SystemExit(3)
        ell=-P[0]
        guards=[evaluate(poly,q,1,ell) for poly in (t,D,w)]
        proj=[]
        for f in F:
            proj=gcd_in_field(proj,remove_units(evaluate(f,q,1,ell),guards,q),q)
            if len(proj)==1:break
        print("g-field T gcd degree",len(proj)-1,flush=True)
        if len(proj)!=1:print("UNFINISHED residual",proj,flush=True);raise SystemExit(3)
    print("PASS all finite fibres of the generic skew chart are empty in the real permitted domain",flush=True)

if __name__=="__main__":main()
