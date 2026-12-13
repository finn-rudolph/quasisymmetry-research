from infty_series import *
from sympy import Rational as rat
def system(src=None):
    r=Infinity(2,3,src)
    r.norm()
    g=r.g
    y=r.step(1,0)
    # Q4 even part according to S
    A=r.map(y['Q4'],S=r.zero)
    assert r.pivot(A,"b11")==0
    r.replace(dict(b11=r.zero,b02=g["b20"]+g["A"],I2=g["W"]*g["ni"],j2=g['R']*g['nu']))
    y=r.evaluate(1)
    E,B,W,H,C,n=sy.symbols("A b20 W R c12 nu")
    eq=[]
    for k,z in y.items():
        if not z:continue
        z=r.map(z,S=r.one)
        h=coeff(r,z,dict(ni=1/n))
        h=sy.factor(h.as_numer_denom()[0])
        eq.append(h)
        print(k,h,flush=True)
    M,b=sy.linear_eq_to_matrix(eq,[W,H,C,B])
    print('rank',M.rank(),M.row_join(b).rank(),flush=True)
    for row in M.row_join(b).rref()[0].tolist():print([sy.factor(u) for u in row],flush=True)
    if M.rank()<M.row_join(b).rank():
        from itertools import combinations
        L=M.row_join(b)
        m=M.rank()+1
        ds=[sy.factor(L[ii,jj].det()) for ii in combinations(range(L.rows),m) for jj in combinations(range(L.cols),m)]
        print("minor gcd",sy.factor(sy.gcd_list(ds)),flush=True)
    return r,eq
if __name__=='__main__':system()
