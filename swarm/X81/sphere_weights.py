"""Check actual separated linear solutions at all four profile weights over rational number fields."""
import sympy as S
from sphere_exact import table
from sympy.polys.matrices import DomainMatrix

def compute():
    c,y,z=S.symbols('c y z')
    x=S.Symbol('x')
    linear,_=table()
    # Angular coefficients for a flux quadratic in c and its meridional mode variation.
    cols=[(name,j) for name,deg,parity in [('p',5,1),('q',4,0),('w',4,0),('f',2,0),('u',0,0),('v',0,0)]
          for j in range(parity,deg+1,2)]
    colpol=[]
    for name,k in cols:
        E=[0]*5
        for row,d,co,((field,dx,dy),) in linear:
            if name==field:
                E[row]+=S.Rational(int(co.p),int(co.q))*(c-S.Rational(1,2))**d*z**dx*(c**k).diff(c,dy)
        colpol.append([S.Poly(v,c) for v in E])
    rows=[]
    for eq in range(5):
        for k in range(10):
            v=[col[eq].nth(k) for col in colpol]
            if any(v):rows.append(v)
    M=S.Matrix(rows)
    for pol in [3*z+5,11*z**3-22*z*z-7*z+2]:
        root=S.CRootOf(pol,0)
        field=S.QQ.algebraic_field(root) if not root.is_Rational else S.QQ
        MM=DomainMatrix.from_Matrix(M.subs(z,root)).convert_to(field)
        ns=MM.nullspace().to_Matrix()
        print('weight equation',pol,'rank',MM.rank(),'kernel dimension',ns.rows)
        if ns.rows:
            v=ns.row(0)
            assert any(v[0,j]!=0 for j,(name,k) in enumerate(cols) if name in ['u','v'])
            # normalize in the field, displaying rational polynomials in the weight
            v=MM.nullspace()
            j=next(j for j in range(len(cols)) if cols[j][0] in ['u','v'] and v[0,j].element)
            v=v.scalarmul(field.one/v[0,j].element).to_Matrix()
            print('columns',cols,'coefficients',list(v))
            assert MM.matmul(DomainMatrix.from_Matrix(v.T).convert_to(field)).is_zero_matrix
        else:raise RuntimeError('no polynomial lift')
    print('PASS')
if __name__=='__main__':compute()
