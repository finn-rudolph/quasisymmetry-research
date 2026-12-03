"""Constant-S residue branches and an exact surviving residue field."""
from flint import fmpq


def check(top,env,sub,coef,G):
    X,S,Y=G["X"],G["S"],G["Y"]
    h,o,g=G["hF"],G["omF"],G["omG"]
    rows={n:top(n,env) for n in ("L4_W11","W30","W31",*[f"H{n}{j}" for n in (3,4) for j in range(n+1)])}
    # S constant, X varying: the coefficients of partial S force these substitutions.
    f=sub(rows["W31"],dict(omF=4,hFF=5*h,S=-fmpq(2,3)*h*g))
    assert coef(f,"X",2)==-fmpq(2,3)*h*g
    # Both X and S constant: h=X² and partial S=0.
    f=sub(rows["W31"],dict(hF=X**2,hFF=(9-o)*X**2-3*X*S-2*X**3*g))
    assert f==4*S**2*(2*S-X)
    fix=dict(X=1,S=fmpq(1,2),hF=1,hFF=fmpq(15,2)-o-2*g)
    f=sub(rows["W30"]-fmpq(35,4)*rows["L4_W11"],fix)
    assert f.derivative(2)==-2
    assert all(f.degrees()[j]<=0 for j in range(4,11))
    print("Constant S and varying Y require S=0.",flush=True)
    # S=0, h != 0, X varying. First show the profiles forced by selected rows.
    fix=dict(S=0,omF=4,omG=0,hFF=5*h)
    H=sub(rows["H30"],fix)
    assert coef(H,"X",3)==-fmpq(8,3)*G["lFG"]
    assert coef(H,"X",2)==-4*(G["lFF"]+4+h*G["lGG"])
    assert coef(H,"X",0)==-fmpq(4,3)*(G["hFFF"]-11*h)
    fix.update(lFG=0,lFF=-4-h*G["lGG"],hFFF=11*h)
    W=sub(rows["W30"]-fmpq(35,4)*rows["L4_W11"],fix)
    for j,expected in [(3,4*G["mGGG"]),(2,52*G["lGG"]+12*G["mFGG"]),
                       (1,12*G["mFFG"]),(0,4*G["mFFF"]-32-16*h*G["lGG"])]:
        assert coef(W,"X",j)==G["b"]*expected
    fix.update(mGGG=0,mFGG=-fmpq(13,3)*G["lGG"],mFFG=0,mFFF=8+4*h*G["lGG"])
    assert coef(sub(rows["H40"],fix),"X",4)==fmpq(2,3)*G["lGG"]
    fix.update(lGG=0,lFF=-4,mFGG=0,mFFF=8)
    assert sub(rows["H40"],fix)==-fmpq(2,3)*(G["hFFFF"]-6*h)
    fix.update(hFFFF=6*h)
    assert sub(rows["L4_W11"],fix)==2*X*G["Y1"]-2*G["Y2"]
    # From partial²Y=X partial Y and partial X=h-X²: partial³Y=h partial Y.
    for j in range(2,8):
        fix[f"Y{j}"]=h**((j-1)//2)*(X if j%2==0 else 1)*G["Y1"]
    for f in rows.values():
        assert not sub(f,fix)
    print("S=0 variable-X elliptic profiles determined. All retained leading rows vanish for partial²Y=X partial Y.",flush=True)
