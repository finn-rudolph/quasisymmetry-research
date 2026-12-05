"""Exact coefficientwise cross-check with free rates, positions and profiles.

No residue point or profile slice is used. The lane's frozen raw equations and
the referee's physical raw equations are compared in the physical chart after
T=(4-o)A^2/(F_b+n). Also verifies the unrestricted radial and angular covectors.
"""
from affine_graph import Scalars, sym, tables
from kappa_chart import reduce_rows
from kappa_physical import physical_tables
import sympy as sp


def main():
    sc = Scalars({})
    core = ("W30","W31","H30","H41","H42")
    checks = [(2,(*core,"DW30","DW31","DH30","J","I","B")),(3,core)]
    for degree, keys in checks:
        own = physical_tables(degree,sc,keys)
        other = tables("lane",degree,sc,keys)
        mons = [(i,j,a) for i in range(degree+1) for j in range(degree+1-i)
                        for a in range(degree+1-i-j)]
        count = 0
        for k in keys:
            assert not own[k].get((0,0,0),sc.Z).n, ("nonzero constant",k)
            for m in mons:
                diff = own[k].get(m,sc.Z)-other[k].get(m,sc.Z)
                assert not diff.n,(degree,k,m,sym(diff))
                count += 1
        print("order",degree,"rows",*keys,"equal coefficients including zeros",count,flush=True)
        if degree == 2:
            reduce_rows(own,sc,("H30","H41","H42"))
            H,J = own["H30"],own["J"]
            n,z = (1,0,0),(0,1,0)
            det = H[n]*J[z]-H[z]*J[n]
            r,h,c,d = sp.symbols("r h c d")
            expected = (r-h)*(3*h*r-h-r-1)/(768*c*c*d)
            assert not (det-sc.from_expr(expected)).n
            print("det(H30,J;n,z)",sym(det),flush=True)
            print("projected H30 linear A",sym(own["PH30"][(0,0,1)]),flush=True)
            print("projected H41,H42 all unrestricted linear coefficients zero",flush=True)
    print("complete",flush=True)


if __name__ == "__main__":
    main()
