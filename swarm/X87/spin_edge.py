"""A regular lower differential chart at divergent spin and bounded speed.

w=1/(z+h), U=(z+h)/k, G=(l+x)^2+(z+h)^2; H_j=dot^j(G)/G.
"""
from flint import fmpq
from boozer import AxisRing,Geometry,Sources
from scaled import coeff


def speed_equation():
    r=AxisRing(["wi","Ui","ni","w","U","nu","x","ell","A","B","H1","H2","H3"])
    g=r.g
    w,wi,U,Ui,n,ni,x,l,A,B,H=[g[s] for s in ("w","wi","U","Ui","nu","ni","x","ell","A","B","H1")]
    r.rules=[w*wi-1,U*Ui-1,n*ni-1]
    r.k,r.ki,r.nu,r.ni=wi*Ui,w*U,n,ni
    h=(w*U)**2
    dx=r.red(1+x*x-h*h+2*h*wi)
    v=r.red(H*(1+(x+l)**2*w**2)/2-(x+l)*w**2*(A+dx))
    r.sigma,r.tau=-x,g["I2"]+n*(wi-h)
    r.derivatives.update(w=-n*w*v,wi=n*wi*v,U=n*U*(v-l),Ui=-n*Ui*(v-l),
                         x=n*dx,ell=n*A,A=n*B,H1=n*(g["H2"]-H**2))
    geo=Geometry(r,Sources(r))
    q=r.red(fmpq(3,2)*ni**2*h*geo.level(2)["Q2"])
    assert all(q.degrees()[r.idx[s]]<=0 for s in ("B","wi","Ui"))
    lead=q.derivative(r.idx["A"])
    assert lead.degrees()[r.idx["A"]]<=0
    assert lead==r.red(1+2*n**2*U**4*w**3*(1+w**2*(x+l)**2))
    print("Normalized Q2 speed separant",lead,"terms",len(q),flush=True)
    return r,lead,r.red(q-A*lead)


if __name__=="__main__":
    r,lead,base=speed_equation()
    edge=coeff(r,-base,0,"w")
    print("edge speed",edge)
    g=r.g
    # At U(0)!=0 the relative spin power is one. At U(0)=0
    # the terms carrying either H jet vanish in the residue.
    env=dict(g,H1=2*g["ell"],H2=4*g["ell"]**2)
    residue=r.red(edge.compose(*[env[s] for s in r.names]))
    x,l,n,U=(g[s] for s in ("x","ell","nu","U"))
    expected=3*(g["b02"]-g["b20"]-fmpq(1,2)+x*l-x*g["b11"]+(4*x*l-1)*n**2*U**2)
    assert divmod(residue-expected,x**2+1)[1]==0
    print("Q2 edge residue /3 =",expected/3)
    print("DIVERGENT_SPIN_SPEED_SEPARANT_CERTIFIED")
