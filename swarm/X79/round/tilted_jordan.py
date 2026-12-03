"""All-data reciprocal construction for the tilted zero eigenvalue Jordan translation.

Use w=W/d, Hess(w)=(ell,tau;tau,1), g=d^2. With Z_x(axis)=1 the axial
translation in the angular derivative must be b=d*tau. The functions
A,Z are the meridional components at phi=0. eta is Bphi/(R*d).
"""
import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axis'))
from design import Poly,compose,inverse_radius,mon
from higher import setup
from universal import Laurent,ell_power

NAMES=['ell','h2','v0','s1','tau','g']
EVENNAMES=['ell','h2','v0','s1','t','g']

def run(n,cast,values):
    ell,h2,v0,s1,tau,g=values
    z0=cast(0); one=cast(1)
    Poly.scalar=staticmethod(cast)
    Poly.degree=n
    R=mon(one)+mon(one,1)
    Ri=inverse_radius()
    W=mon(ell/2,2)+mon(tau,1,1)+mon(one/2,0,2)
    W2=W
    A,Z=Poly(),mon(one,1)
    S,V=[[z0]*(n//2+2) for _ in range(2)]
    S[0]=-ell-one
    defects=[]
    for m in range(3,n+1):
        Poly.degree=m
        q,r=W.dx(),W.dy()
        ax,ay,zx,zy=A.dx(),A.dy(),Z.dx(),Z.dy()
        N=r*r*ax-q*r*(ay+zx)+q*q*zy
        A+=(R*N*g).hom(m-1)
        Z+=(-A.dx()-Ri*A).hom(m-2).int_y()
        T=q*(A.dy()+Z.dx())-r*A.dx()*2
        U=q*Z.dy()*2-r*(A.dy()+Z.dx())
        residual=((Ri*T).dy()-(Ri*U-Ri*Ri*tau).dx()).hom(m-2)
        top=Poly()
        for (i,j),v in residual.items():
            top+=mon(-v/(2*(i+1)*(j+1)),i+1,j+1)
        wh=mon(-tau*m/2,m-1,1)+mon(-one*(m-1)/4,m-2,2)
        hcol=wh.dx().dx()+wh.dy().dy()
        k=(m-2)//2
        pcol=mon(one) if m%2==0 else mon(2,1)
        for _ in range(k):
            pcol*=W2
        norm=(q*q+r*r)*g
        gs=(top.dx().dx()+top.dy().dy()-Ri*q
            +compose(S,W)*(1+norm)+compose(V,W)*(R*R-1-norm)).hom(m-2)
        def coeff(poly,j):
            return poly.get((m-2-j,j),z0)
        if m==3:
            h,pr,piv=h2,v0,[]
        elif m==4:
            pr=s1
            h=-(coeff(gs,1)+pr*coeff(pcol,1))/coeff(hcol,1)
            piv=[1]
        elif m==5:
            p,q0=coeff(hcol,1),coeff(pcol,1)
            r0,s=coeff(hcol,2),coeff(pcol,2)
            det=p*s-r0*q0
            assert not (det+18*tau)
            h=(q0*coeff(gs,2)-s*coeff(gs,1))/det
            pr=(r0*coeff(gs,1)-p*coeff(gs,2))/det
            piv=[1,2]
        else:
            j=m-3
            assert not coeff(hcol,j)
            pr=-coeff(gs,j)/coeff(pcol,j)
            h=-(coeff(gs,2)+pr*coeff(pcol,2))/coeff(hcol,2)
            piv=[2,j]
        gs+=hcol*h+pcol*pr
        top+=wh*h
        Z+=mon(h,m-1)
        den=m*(m-1)
        top+=mon(-coeff(gs,0)/den,m) + mon(-coeff(gs,m-2)/den,0,m)
        (S if m%2==0 else V)[k]=pr
        W+=top
        assert all(not coeff(gs,j) for j in piv)
        defects.extend((m,j,coeff(gs,j)) for j in range(1,m-2) if j not in piv)
    return W,A,Z,S,V,defects

def direct(W,A,Z,S,V,tau,g,n):
    """Recover e and check all four original strain equations, plus every GS residual."""
    Poly.degree=n
    R,Ri=mon(1)+mon(1,1),inverse_radius()
    q,r=W.dx(),W.dy()
    ex=Ri*(q*(A.dy()+Z.dx())-r*A.dx()*2)
    ey=Ri*(q*Z.dy()*2-r*(A.dy()+Z.dx()))-tau*Ri*Ri
    e=ey.tr(n-2).int_y()
    for (i,j),v in ex.tr(n-2).items():
        if j==0:e+=mon(v/(i+1),i+1)
    # beta=d*tau, e=(Bv/R)/d, W=d*w. Equations below contain raw toroidal terms.
    residual=[A.dx()+Ri*A+Z.dy(),
              R*e.dx()-q*(A.dy()+Z.dx())+2*r*A.dx(),
              R*e.dy()+tau*Ri+r*(A.dy()+Z.dx())-2*q*Z.dy(),
              R*R*(r*e.dx()-q*e.dy())*g+2*A-q*tau*g]
    assert all(not eq.tr(n-2) for eq in residual)
    norm=(q*q+r*r)*g
    return (q.dx()+r.dy()-Ri*q+compose(S,W)*(1+norm)+compose(V,W)*(R*R-1-norm)).tr(n-2)

def parse():
    ap=argparse.ArgumentParser()
    ap.add_argument('--n',type=int,default=9)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--equations',action='store_true')
    ap.add_argument('--msolve-input')
    ap.add_argument('--guard-weight',type=int,default=16)
    return ap.parse_args()

def universal(n,p,report):
    vals=list(map(Q,[3,2,-1,1,1,4]))
    W,A,Z,S,V,ref=run(n,Q,vals)
    gs=direct(W,A,Z,S,V,vals[-2],vals[-1],n)
    refdict={(m-2-j,j):v for m,j,v in ref if v}
    assert dict(gs)==refdict
    print('direct rational cylindrical Jordan and GS identity PASS through degree',n-2,flush=True)
    cast,gens=setup(NAMES,p)
    Laurent.cast_poly=staticmethod(cast);Laurent.gen=gens[-2];ell_power.cache_clear()
    start=monotonic()
    _,_,_,_,_,df=run(n,Laurent.cast,[Laurent.cast(v) for v in gens])
    ctx=nmod_mpoly_ctx.get(tuple(EVENNAMES),p) if p else fmpq_mpoly_ctx.get(tuple(EVENNAMES))
    output=[]
    point=dict(zip(NAMES,map(int,vals)))
    for m,j,v in df:
        assert v.f.subs(point)==cast(refdict.get((m-2-j,j),0))
        dic={}
        # The residual itself has tau parity j.  The Laurent wrapper has
        # factored out tau**v.shift. Strip the remaining common parity unit.
        for monom,coef in v.f.terms():
            ex=list(monom)
            assert (ex[4]+v.shift-j)%2==0
            ex[4]//=2
            dic[tuple(ex)]=coef
        pp=ctx.from_dict(dic)
        output.append((m,j,pp))
        report(m,j,pp,v.shift)
    print('universal ring calculation seconds',round(monotonic()-start,2),flush=True)
    return ctx,output

if __name__=='__main__':
    par=parse()
    def report(m,j,f,shift):
        print(json.dumps(dict(m=m,j=j,terms=len(f),degree=int(f.total_degree()),
                              degrees=list(map(int,f.degrees())),tau_shift=shift)),flush=True)
        if par.equations:print('polynomial',str(f),flush=True)
    ctx,output=universal(par.n,par.prime,report)
    if par.msolve_input:
        from qslib.msolve import write_input
        ell,h2,v0,s1,t,g=ctx.gens()
        guard=ell*v0*g*t*(ell-t)
        write_input(Path(par.msolve_input),[v.f if isinstance(v,Laurent) else v for _,_,v in output if v],
                    par.prime,variables=EVENNAMES,guards=[guard],guard_weight=par.guard_weight)
    print('PASS',flush=True)
