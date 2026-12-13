"""Theorem J, exact identities for exclusion of all bounded-tilt divergent-spin poles."""
import sympy as s
from pole7 import build
import spin_res as ind
import spin_frac,spin_series,spin_mix,spin_real,spin_qc,spin_three,spin_quad,spin_half
from sympy import Rational as rat
from indicial import fac
from contextlib import redirect_stdout
import io
def minors(lin):
    for i in [1,2]:
        print("case",ind.special[i],flush=True)
        mat=s.linear_eq_to_matrix([ind.top_piv(i,lin[h].subs({ind.X:0,ind.n:1,ind.t:1})) for h in ('Q','C','M')],[ind.P,ind.Z])[0]
        vals=[fac(mat[[0,j],:].det()) for j in [1,2]]
        print("QC QM",*vals,"gcd",fac(s.gcd(*vals)),flush=True)
        p=s.Poly(s.gcd(*vals),ind.R).ground_roots()
        assert all(x>3 for x in p)
def variable(src):
    with redirect_stdout(io.StringIO()):a,y=spin_series.make(0,src,2)
    g,P,X,V,U,n=s.symbols("g P X V U nu")
    f=[a.sy(y[k]) for k in ('Q','C')]
    A,_=s.linear_eq_to_matrix(f,[X,V,U])
    z=[fac(b) for b in A*s.Matrix([1,(P-1)/2,P/2])]
    print("Q,C variation",z,flush=True)
    for su in [{P:(g-1)/(2*g-1)},{g:-s.S.Half}]:
        p=[fac(h.subs(su)) for h in z]
        G=fac(s.gcd(*(h.as_numer_denom()[0] for h in p)))
        print('variation',p,'gcd',G,flush=True)
        assert set(G.free_symbols)<={g} and G.as_coeff_Mul()[1] in (1,g,g**2)
def shapes(src):
    # Algebra checks on the actual rows. No symbolic approximation of jets.
    a=spin_series.Spin(1,source=src,depth=2)
    a.norm()
    y=a.evaluate(0)
    assert not any(y.values())
    for j in [1,2]:
        r,y=spin_series.make(j,src,2)
        print('first-order V U',r.show(r.V[1]),r.show(r.U[1]),flush=True)
        assert all(z.degrees()[r.idx['S']]<=0 for z in [r.V[1],r.X[1],r.U[1],r.V[2],r.X[2],r.U[2]])
    a,_,z=spin_three.test(2,src)
    assert z==a.g["ni"]*10395/16777216
def pair(src):
    spin_mix.run(src)
    x=ind.g
    for D,W in [(rat(3,2),rat(7,2)),(rat(5,128),rat(1849,16384))]:
        z=-(D+rat(1,2))/3
        h=fac((58*z*z+8*z+1)/6-W)
        print("spin pair",D,z,h,flush=True)
        assert h!=0
def finish(src):
    for j in [0,1]:
        # impose r=-1 with the two possible spin relations
        print("real case",j,flush=True)
        spin_quad.orbit(spin_quad.params(j))
        data=list(spin_real.unitpoly(j,src))
        assert len(data)==j
    print("real case 2",flush=True)
    spin_quad.orbit(spin_quad.params(2))
    assert spin_qc.tests(2,src)==1
def main():
    a,F=build(True)
    F['C42']=F.pop('A')
    F['Q4']=F.pop('B')
    F['C43']=F.pop('N')
    src=(a,F)
    lin,su=ind.main(src)
    minors(lin)
    z,y=spin_frac.test(src)
    assert y["M"]==z.one*224
    z,y=spin_half.half(src)
    assert y['M']==-(144*z.g['W']-59)/128
    assert y['C43']==-z.g['S']*z.g['ni']*(432*z.g['W']+623)/23040
    variable(src)
    shapes(src)
    pair(src)
    finish(src)
    print("EXACT_SPIN_EXCLUSION_CHECK_PASS",flush=True)
if __name__=='__main__':main()
