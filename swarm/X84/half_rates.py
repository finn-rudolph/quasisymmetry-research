"""Eliminate the constant profile columns without assuming either is invertible."""
from half_elimination import prepare
import sympy as s
from itertools import combinations

def main(engine):
    (r,h,o,x,z),guards,cc,diag,H=prepare(engine)
    for title,pol in [('coeff',cc),('diag',diag)]:
        pol=[s.Poly(p,o,x) for p in pol]
        print(title,'profile supports',sorted({e for p in pol for e,v in p.terms()}),flush=True)
        if any(p.total_degree()>1 for p in pol):continue
        M=s.Matrix([[p.coeff_monomial(m) for m in (o,x,1)] for p in pol])
        # Row operations over Q[r,h] avoid rational coefficients until the full determinants are computed.
        pivot=None
        for u,v in combinations(range(M.rows),2):
            det=s.factor(M[u,0]*M[v,1]-M[u,1]*M[v,0])
            if det:
                pivot=u,v,det
                break
        if not pivot:
            print('profile matrix rank below two identically',flush=True);continue
        u,v,det=pivot
        print(title,'first 2-column minor',s.factor(det),flush=True)
        allm=[]
        for k in range(M.rows):
            m=s.factor(det*M[k,2]+M[k,0]*(M[u,1]*M[v,2]-M[v,1]*M[u,2])+M[k,1]*(M[v,0]*M[u,2]-M[u,0]*M[v,2]))
            if m:allm.append(m)
        if not allm:
            print('the two rows generically imply all cubics',flush=True);continue
        print(title,'third-column common factor',s.factor(s.gcd_list(allm)),flush=True)
        reduced=[s.factor(m/s.gcd_list(allm)) for m in allm]
        print('remaining 2-variable ideal',list(s.groebner(reduced,r,h,order='grevlex'))[:1],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
