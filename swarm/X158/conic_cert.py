"""Exact conic elimination. Recheck every pivot, all selected coefficients and resultants."""
from conic import pivoted, fmpq
import sympy as s

A,v,W=s.symbols('A v W')
a3=fmpq(4,3)

def constants(m):
    if m==2:return s.Integer(1),A*v**2+5*A+6*v
    return s.Rational(27,4),9*A*v**2+A-18*v

def expr(f,p):
    env={name:s.Symbol(name) for name in f.names}
    env.update(Ai=1/A,omi=1/W,om=W,I2=W*(v+(s.Rational(str(f.mult))-1)*A))
    def term(mon,c):
        y=s.Rational(int(c.p),int(c.q))
        return y*s.prod(env[name]**i for name,i in zip(f.names,mon) if i)
    return s.expand(sum(term(mon,c) for mon,c in p.to_dict().items()))

def normalized(f,p,verbose=None):
    # After W^2=b/H remove only a monomial unit in (W,A,H) and a rational.
    b,H=constants(f.mult)
    y=expr(f,p)
    if y==0:return y
    powers=[]
    for t in s.Add.make_args(y):
        i=int(t.as_powers_dict().get(W,0))
        j=int(t.as_powers_dict().get(A,0))
        rem=t/(W**i*A**j)
        assert not (rem.has(A) or rem.has(W))
        powers.append((i,j,rem))
    lo=min(i for i,j,h in powers)
    hi=max(i for i,j,h in powers)
    k=min(j for i,j,h in powers)
    assert all(not (i-lo)%2 for i,j,h in powers)
    z=s.Add(*(t*A**(j-k)*b**((i-lo)//2)*H**((hi-i)//2) for i,j,t in powers))
    z=s.expand(z)
    # Canonical primitive numerator after cancellation of A and H.
    if z==0:return z
    vs=[A,v]+sorted(z.free_symbols-{A,v},key=str)
    p=s.Poly(z,*vs,domain=s.QQ)
    h=(hi-lo)//2
    for divisor in [A,H]:
        d=s.Poly(divisor,*vs,domain=s.QQ)
        while p.rem(d).is_zero:
            p=p.exquo(d)
            if divisor==A:k+=1
            else:h-=1
    c,p=p.primitive()
    if p.LC()<0:c,p=-c,-p
    if verbose:
        assert len(vs)==2,(vs,z)
        print(verbose,'row = W^%d A^(%d) H^(%d) *'%(lo,k,-h),c,'* (',p.as_expr(),')',flush=True)
    return p.as_expr()

def data(m,level6=True):
    f=pivoted(m,level6)
    b,H=constants(m)
    q=expr(f,f.coefficient('Q2',-2))
    scale=s.Rational(16,243) if m==a3 else s.Rational(8,3)
    print('Q2[-2,0] =',s.factor(q),flush=True)
    assert s.expand(q-scale*W**2*(H*W**2-b))==0
    print('W^2 =',b,'/ H,  H =',H,flush=True)
    labels={('Q3',-2,0):'F',('Q4',-2,0):'G'}
    if m==a3: labels[('Q4',0,0)]='J'
    elif level6: labels[('C52',4,0)]='J'
    out={}
    for key,name in labels.items():
        y=normalized(f,f.eqs[key],name)
        assert y!=0
        out[name]=y
    return f,out

def determinant(f,g):
    # The resultant is checked by direct fixed-size Sylvester determinants at
    # enough integer values to cover the full A-degree bound.
    F,G=s.Poly(f,v),s.Poly(g,v)
    m,n=F.degree(),G.degree()
    lim=n*s.degree(f,A)+m*s.degree(g,A)
    p=s.resultant(f,g,v)
    P=s.Poly(p,A,domain=s.QQ)
    assert P.degree()<=lim
    def grid(x):
        a=[int(y.subs(A,x)) for y in F.all_coeffs()]
        b=[int(y.subs(A,x)) for y in G.all_coeffs()]
        mat=[[0]*j+a+[0]*(n-1-j) for j in range(n)]
        mat+=[[0]*j+b+[0]*(m-1-j) for j in range(m)]
        return s.Matrix(mat).det(method='domain-ge')
    # Choose the sign convention once at x=2, check even at degree drops.
    assert P.eval(2)!=0
    sign=grid(2)/P.eval(2)
    assert sign in (1,-1)
    for x in range(lim+1):
        assert sign*P.eval(x)==grid(x)
    print('Sylvester',m,n,'degree',P.degree(),'checked',lim+1,'points')
    return P

def third(out):
    a=determinant(out['F'],out['G'])
    b=determinant(out['F'],out['J'])
    l,r,z=a.gcdex(b)
    assert l*a+r*b==z
    print('third harmonic gcd',s.factor(z.as_expr()))
    assert z.as_expr().expand()==s.expand(A**7*(A**2-1)**2)

def half(out):
    assert out['J']==A*v**2-3*A+22*v
    polys=[]
    for name in ['F','G']:
        h=s.together(out[name].subs(A,22*v/(3-v**2))).as_numer_denom()[0].expand()
        h=s.Poly(h,v,domain=s.QQ).primitive()[1]
        assert h.rem(s.Poly(v,v,domain=s.QQ)).is_zero
        h=h.exquo(s.Poly(v,v,domain=s.QQ))
        print(name,'on J=0, primitive numerator divided by v',h.as_expr())
        polys.append(h)
    l,r,z=polys[0].gcdex(polys[1])
    assert l*polys[0]+r*polys[1]==z and z.as_expr()==1
    print('first harmonic P6 gcd',z.as_expr())

def main():
    _,p=data(a3)
    third(p)
    _,p=data(2)
    half(p)
    print('PASS CONIC EXCLUSION')
if __name__=='__main__':main()
