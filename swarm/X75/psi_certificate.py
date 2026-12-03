"""No polynomial-log Puiseux solution meets the principal balance."""
import sympy as s
from flint import fmpq
from psi_series import generate, coefficients
from psi_indicial import operators
from psi_diagonal import test as diagonal

def main():
    r=s.Symbol("r")
    inds=operators()
    assert s.expand(inds["C3"][0]+16*(r-2)*(r-1))==0 and inds["C3"][1]==0
    assert inds["L4_W11"][0]==0 and s.expand(inds["L4_W11"][1]-4*s.I*(r-4)*(r-3)*(r-1))==0
    assert (inds["L5_W12"][0]+inds["L5_W21"][0]/4).subs(r,1)!=0
    # W11 has no forcing at r=1; the mixed difference fixes v1=0.
    from pole_series import Expansion
    init=Expansion(1,lambda g:{"v1":0*g["X"],"z0":0*g["X"]})
    assert init.row("L4_W11")[-4]==0
    assert init.row("L5_W12")[-5]+init.row("L5_W21")[-5]/4==0
    def units(g):
        return {"b":0*g["X"]+1}
    e,v,z=generate(4,units)
    degree=len(e.vars)-1
    A=coefficients(v[2],degree)[1]
    assert v[2].degrees()[degree]==1
    assert coefficients(e.row("L4_H03")[-1],degree)[2] == -A**2
    assert z[2].degrees()[degree]<=1 and z[3].degrees()[degree]<=1
    # Once A=0, the first mixed conditions agree with the Laurent case.
    C0=e.vars
    assert e.row("L5_W12")[-4] == 12*(C0["hF"]-2*C0["X"]**2+A)
    print("The first velocity logarithm satisfies A^2=0. Then hF=2X^2.")
    def resonant(g):
        X=g['X']
        return {**units(g),"hF":2*X**2,"hFF":X**2*(fmpq(29,2)-g["omF"]-4*X*g["omG"])}
    e,v,z=generate(7,resonant,True)
    g=e.vars
    X,C,E,Z=[g[k] for k in ("X","C","E","z0")]
    c=lambda p,j:coefficients(p,degree).get(j,e.ring.constant(0))
    H=e.row("L4_H03")
    W=e.row("L5_W12")[1]+e.row("L5_W21")[1]/4
    assert c(H[-1],1)==C*Z/8
    assert c(H[2],2)==C*(3*C*X-E)/8
    assert c(W,2)==-6*C*(2*C*X-E)
    print("If the first spin log at order 3 has C!=0, Z=X=E=0.")
    def special(g):
        zero=g["X"]*0
        return {**units(g),**{k:zero for k in ("X","hF","hFF","z0","E")}}
    e,v,z=generate(6,special,True)
    g=e.vars
    C,f,P=g["C"],g["omF"],g["lFF"]+g["omF"]**2
    H=e.row("L4_H03")
    a=48*c(H[-2],0)
    b=-96*c(H[1],1)//C
    d=-c(e.row("L5_H22")[0],1)//C
    assert a==2*C+4*P-31*f+76
    assert b==10*C-12*P+157*f-532
    assert d==50*C-4*P+263*f-1178
    # The affine equations force f=19/4 and C=0, contradicting the guard.
    assert 29*(b+3*a)-8*(d+a)==48*C
    print("Three affine rows give 48*C=0 on the C!=0 chart.")
    assert diagonal(4,2)==2
    print("With C=0 a first log at order 4 contradicts the quadratic diagonal.")
    print("Every polynomial-log coefficient is constant; alt2_certificate.py excludes the Laurent case.")

if __name__=='__main__': main()
