"""Check the equal-order critical cubic using the referee's independent field at two actual valuations.
The ordinary physical scale is q^speed and no frozen-speed formula is used in the construction.
"""
import sys
from pathlib import Path
from flint import fmpq as Q
sys.path.insert(0,str(Path(__file__).resolve().parent/'review'/'c2'))
import own_conic
from own_lib import Chart as Base,solve_normals

class Selected(Base):
    def __init__(self,r,N,M,K,profiles):
        profiles['omF']=r.ctx.constant(Q(193,40))
        super().__init__(r,N,M,K,profiles)

def test(N,M,speed,order,branch):
    own_conic.Chart=Selected
    r,ch,lam=own_conic.build(N,M,speed,order,1,2,'fixed')
    g=r.g;q,P,z,X,c,d,V=[g[n] for n in ('q','P','z','X','c','d','V')]
    b=Q(33,40);s=speed-N
    f=speed*2-2*M-N
    F0=-b*X**2
    W,B=ch.row('W30'),ch.row('W31')
    coeff=lambda p,i:r.coeff(p,'q',i)
    if f:
        bz=r.part(r.subs(B.derivative('z'),{'q':r.zero,'P':r.zero,'z':r.zero}),0)
        zz=r.zero
        for _ in range(order+1):
            rem=r.subs(B,{'z':zz})
            if not rem:break
            zz=r.red(zz-r.low(rem)[1]*r.inv_monomial(bz))
        assert not r.subs(B,{'z':zz})
        W=r.subs(W,{'z':zz})
        pp=r.zero if branch=='axial' else r.red(-F0*g['iV']*q**f/16)
        op,der=r.low(r.subs(W.derivative('P'),{'P':pp}))
        assert op==3*f
        inv=r.inv_monomial(coeff(der,op))
        for k in range(op+1,order+1):
            pp=r.red(pp-coeff(r.subs(W,{'P':pp}),k)*inv*q**(k-op))
        assert not r.subs(W,{'P':pp})
        zn=r.subs(zz,{'P':pp})
    else:
        assert branch=='axial'
        sol,_=solve_normals(r,[W,B],['P','z'])
        pp,zn=sol['P'],sol['z']
        op=0
    sub={'P':pp,'z':zn}
    field={k:r.subs(v,sub) for k,v in ch.field.items() if k not in sub}
    def D(h):return r.red(sum((h.derivative(k)*v for k,v in field.items()),r.zero))
    TP=r.red(D(pp)-speed*lam*pp-zn)
    assert order-op>=3*s-f
    expected=F0*X*(14*X+g['ic'])/3 if branch=='axial' else Q(175,54)*F0*X**2
    HH=r.subs(ch.row('H30'),sub)
    assert all(not coeff(HH,i) for i in range(2*s+f))
    assert not r.red(coeff(HH,2*s+f)-expected)
    H41=r.subs(ch.row('H41'),sub)
    R=c*X
    Bp=133*R**2+(20*b-21)*R-1
    Cp=1176*R**2+(192*b-186)*R-9
    Gp=22400*R**2+(4096*b-3552)*R-176
    Fc=F0 if not f else r.zero
    h3=(F0*X*(64*c*V**2*Bp+d*Fc*Cp)*g['ic']**3*g['id']*g['iV']/512 if branch=='axial' else
        -Q(805,4608)*F0*X**3*(16*c*V**2+d*Fc)*g['ic']*g['id']*g['iV'])
    assert all(not coeff(H41,i) for i in range(3*s+f))
    assert not r.red(coeff(H41,3*s+f)-h3),(coeff(H41,3*s+f),r.red(h3))
    if branch=='axial':
        td=r.red(X*(c*V**2*Gp+d*Fc*Cp)*g['ic']*g['iV']*r.inv_monomial(F0)/384)
        assert all(not coeff(TP,i) for i in range(3*s-f))
        assert not r.red(coeff(TP,3*s-f)-td)
    print('verified',N,M,speed,branch,'H30 order',2*s+f,'H41 order',3*s+f,'P precision',order-op,flush=True)
if __name__=='__main__':
    test(3,3,5,9,'axial')
    test(3,3,5,9,'affine')
    test(2,2,3,4,'axial')
    print('complete')
