"""Check reflected nonresonant exponents by restoring all three cylindrical displacement components."""
from fractions import Fraction as Q
from even_exponent import build,Local,Poly,mon,inverse_radius,aux,compose
for ell,d,L,w in [(Q(3,2),Q(2),Q(3,2),Q(2)),(Q(1),Q(-3,2),Q(-3),Q(1,2)),
                   (Q(2,3),Q(1),Q(2),Q(-4))]:
    g=d*d;v=L*w;X=1/(1+g*L*L)
    names,rows,(W,ar,ai,zr,zi,S,V)=build(7,0,dict(ell=ell,g=g,v=v,x=X))
    c=Local.cast;Poly.degree=9
    R,Ri=mon(1)+mon(1,1),inverse_radius()
    A=ar+ai*c(w);Z=zr+zi*c(w)+c((v+ell-1)*X/L)
    T,U,N=aux(W,A,Z);B=(R*N*c(g)-A)*c(1/(d*L))
    xerr=(B.dx()-B*Ri+A*Ri*c(d*L))*c(1/d)-T
    yerr=(B.dy()+Z*Ri*c(d*L))*c(1/d)-U
    assert not (A.dx()+Z.dy()+N*c(g)).tr(5)
    assert not (A+B*c(d*L)-R*N*c(g)).tr(6)
    assert not yerr.tr(5)
    assert all(y or not e for (x,y),e in xerr.tr(5).items())
    target=Poly({(m-2-j,j):c(f) for m,k,j,f in rows if k=='even'})
    assert not ((xerr.dy()-yerr.dx()).tr(5)+target)
    q,r=W.dx(),W.dy();sq=(q*q+r*r)*c(g)
    gs=(W.dx().dx()+W.dy().dy()-q*Ri+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).tr(5)
    assert not (gs-Poly({(m-2-j,j):c(f) for m,k,j,f in rows if k=='gs'}))
    print('original fields and curls',ell,d,L,w,'free',names,flush=True)
print('PASS')
