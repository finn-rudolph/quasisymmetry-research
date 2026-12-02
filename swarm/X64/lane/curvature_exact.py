"""Characteristic-zero constant-curvature check at the rational Killing control.

Use the mean (a+b)/2 as the jet variable, so C3 and w11 have rational
coefficients. Before collecting the residuals, ii represents sqrt(-1).
"""
from fractions import Fraction
from math import lcm, gcd
from flint import fmpq,fmpq_mpoly_ctx
from r4_mod import ROOT,PARAM,KILLING_PAR


def terms(name):
    expr=(ROOT/'polys'/(name+'.txt')).read_text().strip().replace(' - ',' + -')
    for term in expr.split(' + '):
        cf=Fraction(-1 if term.startswith('-') else 1)
        fac=[]
        for x in term.lstrip('-').split('*'):
            if x[0].isdigit():cf*=Fraction(x)
            else:
                v,_,e=x.partition('^')
                fac.append((v,int(e or 1)))
        yield fmpq(cf.numerator,cf.denominator),fac


def main():
    ring=fmpq_mpoly_ctx.get(('r','x','y','n','m','ii'))
    r,x,y,n,mm,I=ring.gens()
    def realify(f):
        out={}
        for e,v in f.terms():
            q=e[-1];key=tuple(e[:-1])+(q%2,)
            out[key]=out.get(key,0)+(-1 if q%4>=2 else 1)*v
        return ring.from_dict({key:v for key,v in out.items() if v})
    def deriv(f):
        return sum((f.derivative(i)*ring.gen(i+1) for i in range(4)),ring.constant(0))
    params=dict(zip(PARAM,[fmpq(Fraction(q).numerator,Fraction(q).denominator) for q in KILLING_PAR]))
    # t=1; (b-a)=-(14/5)i, so 1/(2(b-a))=(5/28)i.
    a=r+fmpq(7,5)*I;b=r-fmpq(7,5)*I;h=params['hF']
    ih=fmpq(5,28)*I
    c=realify((h-a*a-x)*ih);d=realify((b*b-h+x)*ih)
    A=a-2*c
    env={'K0':1,'Kb0':1,'u0':1,'ub0':1,'g0':a,'gb0':b,'I':I,**params}
    q=c;qb=d
    for j in range(4):
        env['Q'+str(j)]=q;env['Qb'+str(j)]=qb
        q,qb=realify(deriv(q)+2*A*q),realify(deriv(qb)-2*A*qb)
    def residual(name):
        out=ring.constant(0)
        for cf,fac in terms(name):
            term=ring.constant(cf)
            for v,e in fac:term=realify(term*env[v]**e)
            out+=term
        assert out.degrees()[-1]==0
        return out
    C,W=residual('C3'),residual('w11')
    l=C.derivative('n');rem=C-l*n
    assert rem.degrees()[3:]==(0,0,0) and l.degrees()[2:]==(0,0,0,0)
    # c-d is purely imaginary and a scalar multiple of ell.
    mult=realify((c-d)*I)//l
    assert mult.is_constant() and realify((c-d)*I)==mult*l and mult
    H=realify(h-(a*a+b*b)*fmpq(1,2))
    hy=H.derivative('r')*H;hn=hy.derivative('r')*H
    Csym=C.compose(r,H,hy,hn,ring.constant(0),I)
    assert Csym and Csym.degrees()[1:]==(0,0,0,0,0)
    sub=fmpq_mpoly_ctx.get(('r','x','y'))
    r,x,y=sub.gens()
    guardcd=realify(c*d).project_to_context(sub)
    l,rem=l.project_to_context(sub),rem.project_to_context(sub)
    def Y(f):return f.derivative(0)*l*x+f.derivative(1)*l*y-f.derivative(2)*rem
    n4=rem*Y(l)-l*Y(rem)
    wden=max(e[3]+3*e[4] for e,_ in W.terms())
    w=sub.constant(0)
    for (er,ex,ey,en,em,ei),cf in W.terms():
        assert not ei
        w+=sub.term(coeff=cf,exp_vec=(er,ex,ey))*(-rem)**en*n4**em*l**(wden-en-3*em)
    fs=[]
    for k in range(5):
        if k:w=Y(w)
        for unit in (l,x,guardcd):
            while w and not w%unit:w//=unit
        assert w
        fs.append(w)
    # Over Q(r), any open-branch point must have x a common root
    # of the pairwise y-resultants. Keep the first one exactly.
    gg=x*l*guardcd
    R=fs[0].resultant(fs[1],2)
    assert R
    while True:
        common=R.gcd(gg)
        if common.is_constant():break
        R//=common
    print('C3 at c=d',Csym,'guarded degrees',[(f.total_degree(),f.degrees()[2]) for f in fs],
          'primitive resultant degree in x',R.degrees()[1],flush=True)
    from flint import nmod_mpoly_ctx
    p=65537
    mod=nmod_mpoly_ctx.get(('x','y'),modulus=p)
    def at(poly,r0):
        coeff={}
        for (er,ex,ey),num in poly.terms():
            mult=int(num.p)*pow(int(num.q),-1,p)*pow(r0,er,p)
            coeff[ex,ey]=coeff.get((ex,ey),0)+mult
        return mod.from_dict({e:v%p for e,v in coeff.items() if v%p})
    from itertools import combinations
    for r0 in (2,3,5,7,11):
        g=at(R,r0)
        if not g or g.degrees()[0]!=R.degrees()[1]:continue
        ps=[at(f,r0) for f in fs]
        if any(poly.degrees()[1]!=f.degrees()[2] for poly,f in zip(ps,fs)):continue
        for f1,f2 in combinations(ps,2):
            g=g.gcd(f1.resultant(f2,1))
            if g.is_constant():break
        print('r0',r0,'gcd',g,flush=True)
        if g.is_constant():
            print('No moving constant-curvature solution at the exact rational control.')
            return
    raise AssertionError('no eliminant certified')


if __name__=='__main__':
    main()
