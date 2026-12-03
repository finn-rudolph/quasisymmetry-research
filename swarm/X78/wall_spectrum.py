"""Complex Euler exponents of the constant-amplitude R=2 residue at X=1."""
from itertools import combinations
import sympy as s
from wall_exceptional import sympy_at
from wall_harmonics import Harmonics

def main():
    m=Harmonics(4);r,z=s.symbols('r z')
    vals={f'{stem}{j}':0 for j in range(7) for stem in ('l','z')}
    vals.update(x=1,hF=1,l0=2,z0=z)
    matrix=[]
    for n in ('C3','L4_W11','W30','W31'):
        _,layers=m.row(n);f=next(a for a in layers if a)
        row=[s.factor(sum(sympy_at(f.derivative(m.ring.names().index(stem+str(i))),m,vals)*r**i for i in range(7))) for stem in ('l','z')]
        print(n,row,flush=True);matrix.append(row)
    minors=[s.factor(a*d-b*c) for (a,b),(c,d) in combinations(matrix,2)]
    inv=s.Symbol('inv')
    for rate in [0,1,2,3]:
        h=s.factor(s.gcd_list([k.subs(r,rate) for k in minors]));print('integer rate',rate,'gcd',h,flush=True)
        if rate in (0,1):assert len([v for v,e in s.factor_list(h)[1] if v!=z])==0
    gb=s.groebner(minors+[inv*z*r*(r-2)*(r-3)-1],inv,z,r)
    F=s.factor(gb.polys[-1].as_expr());rel=gb.polys[-2].as_expr()
    print('possible nonintegral exponents',F,flush=True)
    expect=(2*r-3)*(5*r-3)*(4*r**2-8*r+7)*(6*r**2-10*r+3)
    assert gb.reduce(expect)[1]==0
    Z2=s.solve(rel,z**2)[0]
    vals=[]
    for poly,e in s.factor_list(expect)[1]:
        value=s.factor(s.rem(Z2,poly,r));vals.append((poly,value));print('squared amplitude on',poly,'equals',value,flush=True)
    assert dict(vals)[2*r-3]==1 and dict(vals)[5*r-3]==4
    assert s.expand(dict(vals)[4*r**2-8*r+7]+2*(r-1)/3)==0 and s.expand(dict(vals)[6*r**2-10*r+3]+2*(3*r-4))==0
    print('EXIT 0')
if __name__=='__main__':main()
