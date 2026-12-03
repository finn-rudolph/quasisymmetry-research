"""Fixed amplitudes of the stationary-centre residue wall away from B=1,4."""
import sympy as sp
from square_wall import initial
from wall_invariant import make,B,L,P,u,v,u1,v1
from qslib import singular

def main():
    rows,D,rhs,ff,dc=make()
    # If B'=0 then 2P=L. Differentiating, 2v=u.
    q=sp.factor((2*rhs[2]-rhs[1]).subs(P,L/2))
    lin=sp.cancel(2*q/((B-4)*(L-2)))
    a=lin.diff(L);b=lin.subs(L,0)
    print('compatibility',q,'coefficient gcd',sp.gcd(a,b),flush=True)
    assert sp.gcd(a,b)==1
    # Thus L,P are algebraic over constants; both speeds vanish.
    fix={P:L/2,u:0,v:0,u1:0,v1:0}
    pol=[sp.factor(rows[k].subs(fix,simultaneous=True)) for k in ['L4_W11','W30','W31']]
    print('stationary three rows',pol,flush=True)
    inv=sp.Symbol('guard')
    gb=sp.groebner(pol+[inv*B*(B-1)*(B-4)*(L-2)-1],L,B,inv,order='grevlex')
    print('after excluding L=2',list(gb),flush=True)
    assert list(gb)==[1]
    rest=sp.factor(rows['C3'].subs({**fix,L:2,P:1},simultaneous=True))
    print('survivor L=2,P=1; C3=',rest,flush=True)
    print('EXIT 0')
if __name__=='__main__':main()
