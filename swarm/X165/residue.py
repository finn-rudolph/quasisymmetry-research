"""The zero-rate shortcut and two nonconstant-tilt obstructions.

Construct the residue equations from X162's Cartesian combinations with
physical normalized jets. X is x/(jn), U is p/(jn), T is Y/k. j^2=-1.
"""
import sys
import traceback
import sympy as s
sys.path.insert(0,'swarm/X162')
import bounded as b
from cartesian import reduced,raw


def calc(rows):
    e,a,z = s.symbols('e a z')
    d = b.d
    # e is a perturbation of rate S. Equations are polynomial in the
    # normalized jets. Compute their values and differentials at constants.
    def first(g,S,dx=1,sign=1):
        G = s.Rational(g)
        val = {b.X:1,b.B:0,b.F:0,b.E:-s.S.Half-3*G,b.C0:(58*G**2+8*G+1)/6}
        change = {b.X:dx}
        T = sign*s.sqrt(G)
        v0 = z*T
        for i in range(10):
            val[b.P[i]],val[b.V[i]]=0,(-1)**i*T
            change[b.P[i]],change[b.V[i]]=a*S**i,v0
            v0=(S-1)*v0+(a-dx)*(-1)**i*T
        def vary(f):
            assert f.subs(val).expand()==0
            return s.expand(sum(c*f.diff(k).subs(val) for k,c in change.items()))
        return {k:s.factor(vary(f)/(T if k=='C' else 1)) for k,f in rows.items()}

    # At zero spin, the leading T monomial has rate zero. Treat a as
    # the coefficient of U at twice its order and test Q,M through e^2.
    at = {b.X:1,b.B:0,b.F:0,b.E:-s.S.Half,b.C0:s.Rational(1,6)}
    for i in range(10):
        at[b.P[i]]=a*e**2 if i==0 else 0
        at[b.V[i]]=(-1)**i*e
    for key in 'QM':
        f=rows[key].subs(at).expand()
        assert not f.coeff(e,0) and not f.coeff(e,1)
        f=f.coeff(e,2)
        print('zero rate',key,f,'at a=3:',f.subs(a,3))
        assert f==6-2*a if key=='Q' else f.subs(a,3)==-8

    for g,sign in [(-1,1),(-1,-1),(s.S.Half,1),(s.S.Half,-1)]:
        t1=first(g,1,0,sign)
        minor=s.linear_eq_to_matrix([t1[k] for k in 'QC'],[a,z])[0].det()
        print('spin square',g,'sign',sign,'rate-one QC determinant',minor)
        assert minor!=0 and not minor.free_symbols
        q,c,m,n=first(g,2,1,sign).values()
        for k,f in zip('QCMN',[q,c,m,n]):
            print(' ',k,f)
        if g==-1:
            # Both checks depend only on 3a+2z.
            sol={a:s.solve(q,a)[0]}
            cond=[f.subs(sol).expand() for f in (c,m)]
        else:
            sol=s.solve([q,c],[a,z])
            cond=[f.subs(sol).expand() for f in (m,n)]
        print('  solve',sol)
        assert all(f.free_symbols=={d} and s.degree(f,d)==1 for f in cond)
        roots=[s.solve(f,d)[0] for f in cond]
        print('  remaining',cond,'inconsistent d values',roots)
        assert roots[0]!=roots[1]


if __name__=='__main__':
    try:
        main,_,_=b.collect(reduced(raw(),width=4))
        calc(main)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
