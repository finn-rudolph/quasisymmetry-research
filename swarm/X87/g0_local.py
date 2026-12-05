"""Local constant-field eliminant at one M23 infinity, using only k^4..k^-4."""
import ast,json
import sympy as s
from controls import RUNS


def check():
    saved=json.loads((RUNS/"fifth_model.json").read_text())
    complete=json.loads((RUNS/"fifth_complete.json").read_text())
    A,n,I,Ai,ni,J=s.symbols("A nu I2 Ai nui J")
    g41,g23,g05=s.symbols("g41 g23 g05")
    b,d=2*g41-g23,g23-2*g05
    rows={ast.literal_eval(k):s.sympify(v).subs({Ai:1/A,ni:1/n}) for k,v in saved["rows"].items()}
    def p(nm,e,w=0):return rows.get((nm,e,w),s.S.Zero)
    F=(A**2-1)*(12*A*I**4*n+4*A*I**2*n**3-8*I**3*n**2+8*I**2*n-2*n**3)-3*A*n+8*I
    # w=k'=-J nu k sqrt(1-2A/k^2+1/k^4), J=lim(-sigma).
    s2=(1-A**2)/2
    for name,q in [("c2",-3*b),("c4",-5*d/6),("Q5",-2*n*b)]:
        assert s.expand(p(name,1,1)-q)==0
        assert all(e==1 for nm,e,w in rows if nm==name and w==1)
    for name in ("c2","c4"):
        num,den=s.fraction(s.cancel(p(name,-2)/F))
        assert num.is_polynomial(A,I,n) and all(v in (A,n) for v,u in s.factor_list(den)[1])
        print("local [k^-2]",name,"=",s.factor(num/den),"* F4 - J*nu*(1-A^2)/2 *",s.factor(p(name,1,1)))
    # At A>1 and nu!=0 the two local rows force b=d=0, even for complex upper constants.
    assert set(e for nm,e,w in rows if nm=="c3" and w==0)=={0,2}
    assert s.expand(p("c3",0)-10*A*n*d/3)==0
    assert s.expand(p("c3",2)-n*(3*b-5*d)/3)==0
    assert set(e for nm,e,w in rows if nm=="c3" and w==1)=={-3,-1,1,3}
    print("C53 has zero pure part at b=d=0; its k^4 and k^2 coefficients recover the k^3*w and k*w rows.")
    keys=[ast.literal_eval(v) for v in complete["keys"]]
    assert keys==[("c2",0,0),("c2",2,0),("c3",1,1),("c4",0,0),("c4",2,0),("Q5",0,0),("Q5",2,0)]
    upper=s.symbols("g50 g32 g14 j4 I6")
    kernels=complete["left_kernel"]
    compat=[]
    for kernel in kernels:
        v=-s.cancel(sum(s.sympify(c)*rows[key] for key,c in zip(keys,kernel)))
        assert not v.has(*upper)
        compat.append(v)
    x,r=s.symbols("x r")
    base=list(map(s.sympify,complete["conditions"]))
    def transform(v):
        numerator=s.fraction(s.cancel(v))[0]
        f=s.Poly(numerator,A,n,I).primitive()[1].as_expr().subs(n,r*I).expand()
        pol=s.Poly(f,I)
        par=min(i for (i,),v in pol.terms())%2
        assert all((i-par)%2==0 for (i,),v in pol.terms())
        return s.Poly(sum(co*x**((i-par)//2) for (i,),co in pol.terms()),A,x,r).primitive()[1].as_expr()
    inputs=[s.cancel(-90*A**2*p("Q5",-4)/n),
            s.cancel(-180*A**2*p("Q5",-2)/n)]+compat
    for j,v in enumerate(inputs,2):
        t=transform(v)
        rest=s.reduced(t,base[:2] if j<4 else base[:j],A,x,r,order="grevlex")[1]
        primitive=s.Poly(rest,A,x,r).primitive()[1].as_expr()
        assert s.expand(primitive-base[j])==0 or s.expand(primitive+base[j])==0,j
    print("The local rows imply both Q5 numerators and both upper-constant compatibilities of the rational unit ideal.")
    print("Required powers at one infinity: 4, 2, 0, -2, -4.")
    print("G0_LOCAL_FIVE_POWERS_CERTIFIED")


if __name__=="__main__":
    check()
