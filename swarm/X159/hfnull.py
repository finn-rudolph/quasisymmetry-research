"""Normal kernel on the exceptional boundary profiles."""
from hfnormal import *
def check():
    from itertools import combinations
    q=normal(build())
    rows=jets(q,5)
    M=matrix(q,rows,y=1)
    d,z=sp.symbols('d z')
    for D in [0,-sp.Rational(3,4),-sp.Rational(21,11),-sp.Rational(3,8),1]:
        for Z in [0,z]:
            if Z and D not in [0,-sp.Rational(3,4)]:continue
            L=M.subs({d:D,z:Z})
            print('d,z',D,Z,'rank',L.rank(),'pivs',L.rref()[1],flush=True)
            for p in L.nullspace():
                print('ker',list(p.applyfunc(sp.factor)))
            if D==-sp.Rational(3,4) and Z==z:
                val=0
                for inds in combinations(range(L.rows),5):
                    det=L[inds,[0,1,2,3,5]].det(method='domain-ge')
                    if det:val=sp.gcd(val,det)
                    if val and not val.has(z):break
                print('five-column gcd',val)
                assert val and not val.has(z)
if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

