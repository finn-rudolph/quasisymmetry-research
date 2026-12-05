"""Cubic certificate on the chart cut out by J, projected H30, and H30/z.

Specialize the tangential coordinate r only after verbatim first- and second-
layer identities on the whole first factor. e=h-(r+1)/(3r-1) is the transverse
rate. A has weight two. Only the linear, quadratic and cubic coefficients used
in the certificate are constructed. Run from the repository root.
"""
import sys
from functools import lru_cache

from affine_graph import Rat, Scalars, sym, tables
import sympy as sp


def row_tables(engine, order, sc, keys):
    if engine == "physical":
        from kappa_physical import physical_tables
        return physical_tables(order, sc, keys)
    return tables(engine, order, sc, keys)


def cov(sc, keys):
    c, d, r, h = (sc.sym[k] for k in ("c", "d", "r", "h"))
    d2 = 4*h*r + h + r
    expr = {
        "H41": (-(3*c*h+c+3*d*r+d)/(64*c*d), (5*c*h+3*c-5*d*r-3*d)/(128*c*d)),
        "H42": ((3*c*h+c-3*d*r-d)/(64*c*d), -(5*c*h+3*c+5*d*r+3*d)/(128*c*d)),
    }
    if "H30" in keys:
        assert d2 != 0
        expr["H30"] = (16*(c*h-d*r)/(3*d2), 8*(c*h+d*r)/(3*d2))
    return {k: tuple(sc.from_expr(q) for q in expr[k]) for k in keys}


def reduce_rows(tab, sc, keys):
    cv = cov(sc, keys)
    for k in keys:
        a, b = cv[k]
        tab["P"+k] = {m: tab[k].get(m, sc.Z) - a*tab["W30"].get(m, sc.Z)
                           - b*tab["W31"].get(m, sc.Z)
                      for m in set(tab[k]) | set(tab["W30"]) | set(tab["W31"])}
        f = tab["P"+k]
        for m in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)):
            expect = sc.Z
            if k == "H30" and m == (0,0,1):
                expect = sc.from_expr(-sp.Rational(4,3)*sc.sym["kap"]*(1-sc.sym["r"]*sc.sym["h"])/16)
            assert not (f.get(m,sc.Z)-expect).n, (k,m)


def scalar_jet(sc, name, val, degree):
    """Taylor coefficients in name at zero, in the original exact coefficient ring."""
    K, Z = sc.K, sc.Z
    index = list(K.names()).index(name)
    def parts(poly):
        pp = [{} for _ in range(degree+1)]
        for exp, coef in poly.terms():
            k = exp[index]
            if k <= degree:
                mon = list(exp)
                mon[index] = 0
                pp[k][tuple(mon)] = coef
        return [Rat(K.from_dict(p),sc.one) for p in pp]
    num, den = parts(val.n), parts(val.d)
    assert den[0].n, ("rate pole",name)
    out = []
    for k in range(degree+1):
        out.append((num[k]-sum((den[j]*out[k-j] for j in range(1,k+1)),Z))/den[0])
    return out


def jets(tab, sc, degree):
    result = {}
    for k, row in tab.items():
        data = {}
        for (i,j,a), val in row.items():
            wt = i+j+2*a
            if wt > degree or not val.n:
                continue
            for b, coeff in enumerate(scalar_jet(sc,"e",val,degree-wt)):
                if coeff.n:
                    data[i,j,a,b] = coeff
        result[k] = data
    return result


def leading(sc, row, series, degree):
    @lru_cache(None)
    def cf(ex,k):
        if k < 0:
            return sc.Z
        if not any(ex):
            return sc.O if k == 0 else sc.Z
        v = next(i for i,b in enumerate(ex) if b)
        rem = tuple(b-int(i==v) for i,b in enumerate(ex))
        return sum((x*cf(rem,k-j) for j,x in series[v].items() if j<=k and x.n),sc.Z)
    return sum((v*cf(ex,degree) for ex,v in row.items()),sc.Z)


def chart(engine, r0):
    r0 = sp.Rational(r0)
    h0 = (1+r0)/(3*r0-1)
    sc = Scalars({"r": r0, "h": sp.Symbol("e")+h0})
    primary = ("W30","W31","H30","H41","H42")
    tab = row_tables(engine, 3, sc, primary)
    tab.update(row_tables(engine, 2, sc, ("J",)))
    reduce_rows(tab,sc,("H30","H41","H42"))
    t = jets(tab,sc,3)
    wt = lambda key,mon: t[key].get(mon,sc.Z)
    n = (1,0,0,0)
    z = (0,1,0,0)
    a = (0,0,1,0)
    Jn = wt("J",n)
    n1 = -wt("J",z)/Jn
    c, d, kap = (sc.sym[k] for k in ("c","d","kap"))
    assert not (n1-sc.from_expr(16*c/(3*r0-1)-8*d)).n
    ser = [{1:n1},{1:sc.O},{},{}]
    coef = lambda key,k: leading(sc,t[key],ser,k)
    for key in tab:
        assert not coef(key,1).n,key
    qa = coef("PH30",2)
    A2 = -qa/wt("PH30",a)
    ser[2][2] = A2
    rj,rh = coef("J",2),coef("H30",2)
    ser[3][1] = sc.O
    ej,eh = coef("J",2)-rj,coef("H30",2)-rh
    hn = wt("H30",n)
    det = Jn*eh-hn*ej
    n2 = (ej*rh-eh*rj)/det
    e1 = (hn*rj-Jn*rh)/det
    ser[0][2],ser[3][1] = n2,e1
    for key in ("J","PH30","H30","PH41","PH42"):
        assert not coef(key,2).n, key
    print("r,h =",r0,h0,flush=True)
    for label,val in (("J_n",Jn),("transverse determinant in (n2,e1)",det),
                      ("n1",n1),("PH30 static quadratic",qa),("A2",A2),("e1",e1)):
        print(label,sym(val),flush=True)
    cubic = {}
    for key in ("PH41","PH42"):
        cubic[key]=coef(key,3)
        print(key,"cubic",sym(cubic[key]),flush=True)
    for key in ("W30","W31"):
        print(key,"quadratic",sym(coef(key,2)),flush=True)
    if r0 == -1:
        witness = cubic["PH41"]+cubic["PH42"]
        expected = -44/c
    else:
        assert r0 == 0
        witness = cubic["PH41"]-cubic["PH42"]
        expected = 352/d
    assert not (witness-sc.from_expr(expected)).n
    print("closing cubic combination",sym(witness),flush=True)
    return sc,cubic


if __name__ == "__main__":
    for r0 in sys.argv[2:] or ("-1","0"):
        chart(sys.argv[1],r0)
    print("complete",flush=True)
