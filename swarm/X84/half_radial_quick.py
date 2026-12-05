"""Radial compatibility and two-position obstructions on the finite-F0 half-wall."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from halfwall import run
import sympy as s

def main(engine):
    with redirect_stdout(StringIO()):_,H,forms=run(engine,'full',True)
    r,h,c,d,o,x,e,b,g,l,m,f,j=s.symbols('r h c d omF chi eta b omG lGG mGGG lFF hF')
    sy={str(v):v for v in (r,h,c,d,o,x,e,b,g,l,m,f,j)}
    def scalar(p,numerical=False):
        if numerical:p=p.subs({'r':2,'h':3})
        raw=s.sympify(str(p).replace('^','**'),locals=sy)
        form=s.expand(raw.subs(f,e-j*(g**2+l)))
        simp=s.expand(form.subs({b:1,g:0,l:0,m:x}))
        assert not s.expand(form-simp.subs(x,b*(g**3+3*g*l+m)))
        return simp
    H2=scalar(H.n)
    DH3=scalar(forms['DH30'].n)
    assert (H2.free_symbols|DH3.free_symbols)<={r,h,o,e}
    guards=[r+1,h+1,h*r-1,3*h*r-h-r-1,4*h*r+h+r,o-4]
    G=s.factor_list(s.resultant(H2,DH3,e))
    R=s.prod(p**k for p,k in G[1] if not any(s.cancel(p/u).is_number for u in guards))
    eq=s.Poly(R,r,h,o)
    print('radial compatibility degree',eq.degree_list(),'terms',len(eq.terms()),flush=True)
    print('polynomial',R,flush=True)
    two=[];diag=[]
    for k in ('H41','H42','H43','H44','DW30','DW31','DH41','DH42'):
        y=scalar(forms[k].n,True)
        two+=s.Poly(y,c,d).coeffs()
        diag.append(y.subs({c:3,d:4}))
    for label,rows in [('coeff',two),('diag',diag)]:
        A=[s.Poly(y,o,x) for y in rows if y]
        assert all(z.total_degree()<=1 for z in A)
        M=s.Matrix([[z.coeff_monomial(a) for a in [o,x,1]] for z in A])
        for i,k in combinations(range(M.rows),2):
            B=M[[i,k],[0,1]]
            if not B.det():continue
            ov,xv=B.inv()*(-M[[i,k],[2]])
            assert all(not z.as_expr().subs({o:ov,x:xv}) for z in A)
            val=R.subs({r:2,h:3,o:ov})
            print(label,'rates (2,3), forced omega,chi',ov,xv,'radial compatibility',val,flush=True)
            assert val
            break
        else:raise AssertionError(label)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
