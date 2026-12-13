"""Exact algebraic rejection on pure tilt, including the y=5/583 spin formula."""
from tilt_solve import *
from infty_series import Infinity
from pole7 import build
def units(p,extra=False):
    facts=[u,s,-s]
    if extra:facts.extend([1-4*u,4*u-1])
    y,z=sy.cancel(p).as_numer_denom()
    assert all(h in facts for h,j in sy.factor_list(z)[1]),z
    if not y:return sy.S.Zero
    return sy.prod((r**j for r,j in sy.factor_list(y)[1] if r not in facts),start=sy.S.One)
def verify_tilt(src):
    r=Infinity(1,3,src)
    g=r.g
    r.replace(dict(b11=r.zero,b02=g['b20']+g['A']))
    m=r.pivot(r.evaluate(0)['M'],'c30')
    assert m==g['c12']+2*g['A']**2-g['A']*6817602/2039334+g['j2']*g['ni']/3+r.one*7244253/2039334
    r.replace(dict(c30=m))
    r.step(1,0)
    r.replace(dict(j2=r.pivot(r.U[1]-g["t"],"j2")))
    y=r.step(2,0)
    z=r.map(y["C43"],I4=r.pivot(y["M"],"I4"))
    h,j=g["I2"],g["t"]
    expect=4869865*h**2+54587950*h*j+49718085*j**2+(-119200180*g["A"]+168973014)*g["nu"]**2
    assert z==-8*expect/87875
    print("order2",r.show(z),flush=True)
    print("order1/2 jets",r.X[1],r.V[1],r.show(r.X[2]),r.show(r.V[2]),flush=True)
def eliminate(src):
    raw=rows(src)
    y={}
    tags=[('Q',j) for j in [-1,0,1]]+[('C',j) for j in [-2,-1,0]]+[('M',j) for j in [0,1]]
    for k in tags:
        p=raw[k].subs(a,(4-2*t)/u)
        assert set(sy.cancel(p).as_numer_denom()[1].free_symbols)<={u}
        y[k]=units(p)
    su={}
    for tag,key in [(('Q',-1),E),(('Q',0),B)]:
        q=sy.factor(y[tag].subs(su))
        g=sy.factor(q.diff(key))
        print("pivot",key,g,flush=True)
        assert sy.factor(g/({E:s,B:u**2}[key])).is_number
        p=sy.factor(key-q/g)
        assert key not in p.free_symbols
        su[key]=p
    N=4869865*i**2+54587950*i*t+49718085*t**2+(-119200180*E+168973014)*s
    N=units(N.subs(su))
    print("N2",N,flush=True)
    assert N.diff(u)==-1025856
    uz=sy.factor(u-N/N.diff(u))
    A,b=sy.linear_eq_to_matrix([y[k] for k in tags[3:]],[C,H,f])
    M=A.row_join(b)
    assert A[0,2]==A[1,2]==0
    assert all(sy.expand(x*3-y*4)==0 for x,y,z in A.tolist())
    # Q_1 has one additional factor t-2. On that exceptional locus
    # use C_1 after eliminating E,B. It gives the same necessary quadratic.
    P=sy.cancel(y['Q',1]/(t-2))
    assert sy.Poly(P,u,i,t,domain=sy.QQ).degree(u)==2
    assert not P.diff(u,2).free_symbols
    C1=raw['C',1].subs(a,0).subs({k:z.subs(t,2) for k,z in su.items()},simultaneous=True)
    assert units(C1,True)==units(P.subs(t,2),True)
    print('P',P,'C1 at t=2',units(C1,True),flush=True)
    polys=[P,units(M[[0,1],[0,3]].det())]
    for k in [3,4]:polys.append(units(M[[0,2,k],[0,2,3]].det(method='domain-ge')))
    res=[]
    for j,q in enumerate(polys):
        p=units(q.subs(su,simultaneous=True))
        if j:p=sy.Poly(p,u,t,i,domain=sy.QQ).rem(sy.Poly(polys[0],u,t,i,domain=sy.QQ)).as_expr()
        z=sy.factor(p.subs(u,uz)).as_numer_denom()[0]
        assert z and z.free_symbols<={t,i}
        print("y",j,"degree",sy.total_degree(z),"numerator",z,flush=True)
        if j:
            w=sy.resultant(z0,z,i)
            res.append(w)
            gcd=sy.Poly(sy.gcd_list(res),t,domain=sy.QQ).monic().as_expr()
            print("t degree",sy.degree(w,t),"running gcd",gcd,flush=True)
            if gcd==1:break
        else:z0=z
    assert gcd==1
def check(src=None):
    if src is None:
        r,G=build()
        G['C43']=G.pop("N")
        src=r,G
    verify_tilt(src)
    eliminate(src)
    print('EXACT_REAL_TILT_EXCLUSION_PASS',flush=True)
if __name__=='__main__':check()
