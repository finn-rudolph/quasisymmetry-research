"""Transverse rank-one circle, free frequency and second harmonic.
Two generators. The full result is a statement on partial deformations,
not an additional branch of the nonlinear equilibrium equations.
"""
import traceback
import sys
import sympy as sp

from swarm.X312.metric import rankone

l,e,B,C,N,H40,H04,H22,H32,H14,H50,P,P1,A1,U,S=sp.symbols(
    'l e B C N H40 H04 H22 H32 H14 H50 P P1 A1 U S')
linear_keys=((3,0,1),(3,2,1),(4,0,1),(4,2,1),(4,3,1))
base_keys=((2,0,0),(3,0,0),(3,2,0),(4,0,0),(4,2,0))


def system(embedding):
    r,m=rankone("V",extra="l U S B C z0")
    L,u,s,b,c,Z=r.get('l U S B C z0')
    eq=r.run() if embedding else m.run()
    one,zero=r.one,r.zero
    env=dict(K=2*(1+b*Z+u*Z**2),r=(1-b*Z+(b*b-u)*Z**2)/2,
             X=L*(c*Z+s*Z**2),I=one/4,H31=zero,d=zero,j=zero,
             H13=zero,H05=zero,H23=zero)
    for a in range(7):
        env['p'+str(a)]=L**(a+1)*((c+b/2)*Z+2**a*(s+u-b*b/2)*Z**2)
        env['t'+str(a)]=((zero if a else one/4)+L**a*((L*L*c-b/4)*Z+
            2**a*(L*L*(2*s+b*c-c*c)+(b*b-u)/4)*Z**2))
    names={q:sp.Symbol(q) for q in r.names}
    r.rules.insert(0,Z**3)
    out={}
    for (i,j),h in eq.items():
        y=r.sub(h,**env)
        for t in range(2+(i<4)):
            f=sp.sympify(str(r.coeff(y,z0=t)),locals=names)
            if j==3:
                f=sp.cancel(f/l)
            f=sp.expand(f).subs(l**2,-2*N)
            assert not f.has(l)
            if f: out[i,j,t]=f
    return out


def solve(d,k,x):
    f=d.pop(k)
    assert sp.degree(f,x)==1
    c=sp.factor(f.diff(x))
    t=sp.cancel(-f.subs(x,0)/c)
    for k,f in d.items():
        if f.has(x): d[k]=sp.cancel(f.subs(x,t))
    return c,t


def evaluate(embedding):
    print("Using", "embedded disk" if embedding else "flat metric")
    d=system(embedding)
    # Check the alternative pivots used to identify the prescribed jets.
    q={k:h for k,h in d.items() if not k[2]}
    print("Identification of the actual background")
    for k,x in zip(base_keys,(e,H22,H04,H32,H14)):
        c,t=solve(q,k,x)
        print(k,x,c)
        assert not c.free_symbols
    assert not q
    print("Solve base equations")
    for k,x in zip(base_keys,(P,H22,A1,H50,H14)):
        c,t=solve(d,k,x)
        print(k,x,c,sp.factor(t) if x==P else "")
        if x==P: assert t==(e-2)/4
        assert not c.free_symbols
    f=d.pop((2,0,1))
    if not embedding:
        print("unreduced variations",sp.factor(f.diff(B)),sp.factor(f.diff(C)))
        print("order 3 lower",sp.factor(d[3,0,1].diff(B)),sp.factor(d[3,0,1].diff(C)))
        print("order 3 upper",sp.factor(d[3,2,1].diff(B)),sp.factor(d[3,2,1].diff(C)))
    b=8*N*(-N+e-2)
    c=-(7*N+e-4)/2
    assert sp.cancel(f.subs({B:b,C:c}))==0
    d={k:sp.cancel(h.subs({B:b,C:c})) for k,h in d.items()}
    if not embedding:
        print("kernel R30",sp.factor(d[3,0,1]))
    variables=(H40,H04,H32,P1)
    m,r=sp.linear_eq_to_matrix([d[k] for k in linear_keys],*variables)
    D=sp.factor(m[:-1,:].det(method='domain-ge'))
    print("linear minor",D)
    assert not sp.cancel(D/(N**4*(e-9*N)**2*(e-N-2)**2)).free_symbols
    D2=sp.factor(m[:2,:2].det(method='domain-ge'))
    print("two by two",D2)
    assert m[:2,2:]==sp.zeros(2)
    Z=sp.factor(m.row_join(r).det(method='domain-ge'))
    if not embedding: print("augmented",Z)
    Z=sp.cancel(Z/(N**4*(e-N-2)))
    Z=sp.expand(Z*26336/sp.Poly(Z,N,e).coeff_monomial(N**7))
    assert sp.degree(Z,e)==7
    a=sp.cancel(m[:2,:2].inv()*r[:2,:])
    a0=sp.factor(a[0])
    a1=sp.factor(a[1])
    print("H40",a0)
    print("H04",a1)
    quad=[d[k] for k in [(2,0,2),(3,0,2),(3,2,2)]]
    q,z=sp.linear_eq_to_matrix(quad,U,S)
    delta=sp.factor(q.row_join(z).det().subs({H40:a0,H04:a1}))
    if not embedding: print("second harmonic augmented",delta)
    return Z,a0,a1,delta


def run():
    Z,H,V,Y=evaluate(False)
    Z2,H2,V2,Y2=evaluate(True)
    assert Z==Z2 and H==H2 and V==V2
    print('second ratio',sp.factor(Y/Y2))
    assert not sp.cancel(Y/Y2).free_symbols
    for val,sg in [(-2*N,-1),(4-N,1)]:
        w=sp.Poly(sg*Z.subs(e,val).subs(N,N+4),N)
        print("endpoint",val,"signed coefficients from degree",w.degree(),w.all_coeffs())
        assert all(v>=0 for v in w.all_coeffs()) and w.TC()>0
    h=sp.cancel(H*96*(e-9*N))
    print("H40 positive via",h)
    assert sp.Poly(h,e).degree()==3
    for c in sp.Poly(h.diff(e).subs(e,-e).subs(N,N+4),N,e).coeffs(): assert c>0
    for c in sp.Poly(-h.subs(e,4-N).subs(N,N+4),N).all_coeffs(): assert c>0
    U0=sp.cancel(-Y*4*(e-9*N)**2*(e-N-2)/(3*N**3))
    T,h=sp.symbols('T h')
    p=sp.Poly(U0,e)
    assert p.degree()==9 and sp.Poly(U0,e,N).total_degree()==11
    hom=sp.Poly(sum(p.nth(i)*(4-N-2*N*T)**i*(1+T)**(9-i)
                    for i in range(10)).subs(N,h+4),T,h)
    assert len(hom.terms())==120 and min(hom.coeffs())>0
    print("second harmonic on the sign interval",len(hom.terms()),"positive coefficients",
          "minimum",min(hom.coeffs()))
    R=sp.resultant(Z,U0,e)
    print("resultant beyond the sign interval, degree",sp.degree(R,N))
    assert R.subs(N,1)>0 and max(sp.Poly(R.subs(N,h+2),h).all_coeffs())<0
    print("Nonzero at N=1 and negative for N>=2")
    for f,k in sp.factor_list(R,N)[1]:
        u=sp.Poly(f,N)
        a=sp.Poly(f.subs(N,4+h),h)
        print(k,'copies degree',u.degree(),'min coefficient at 4',min(a.all_coeffs()))
        assert min(a.all_coeffs())>0
    print("passed")


if __name__=="__main__":
    try: run()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
