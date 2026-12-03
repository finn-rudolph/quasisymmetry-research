"""Residue constraints over the generic pole of k with c,d independent."""
from flint import fmpq, fmpq_mpoly_ctx

from alt1_faces import PARAMS, raw


def main():
    names=("X","S","Y","b")+tuple("Y"+str(j) for j in range(1,8))+tuple(sorted(PARAMS))
    C=fmpq_mpoly_ctx.get(names)
    G=dict(zip(names,C.gens()))
    X,S,Y,b=(G[v] for v in names[:4])
    h,o,g=G["hF"],G["omF"],G["omG"]
    ds=(4-o)*X**2-3*X*S+5*h-G["hFF"]-2*g*h*X

    def build(ds):
        rhs={"X":h-X**2,"S":ds,"Y":G["Y1"],
             **{"Y"+str(i):G["Y"+str(i+1)] for i in range(1,7)}}
        env=dict(G)
        for pref,sgn in (("Q",1),("Qb",-1)):
            value=(S+sgn*Y)*fmpq(1,2)
            for j in range(7):
                env[pref+str(j)]=value
                deriv=sum((value.derivative(names.index(k))*w for k,w in rhs.items()),C.constant(0))
                value=deriv-sgn*2*Y*value
        return env

    def top(name,env):
        P=raw(name)
        degree=max(key[0] for key in P)
        ans=C.constant(0)
        for (kp,xp,bp,mon),c in P.items():
            if kp!=degree:continue
            val=C.constant(fmpq(c.numerator,c.denominator))*X**xp*b**bp
            for z,e in mon:
                if z=="I":val*=(-1)**(e//2)
                else:val*=env[z]**e
            ans+=val
        return ans

    # Y7 can be used as an independent symbol for partial S in this C3 test.
    assert top("C3",build(G["Y7"]))==ds-G["Y7"]
    env=build(ds)
    cubic=top("W31",env)
    expect=(8*S**3-10*X*S**2-2*o*X**2*S+(16-4*o)*X**3-6*h*g*X**2
            -4*h*g*X*S+(2*h*o+2*h-2*G["hFF"])*X+(12*h-2*G["hFF"])*S+2*h**2*g)
    assert cubic==expect
    print("Closed residue equations for X,S and the monic mixed cubic verified.",flush=True)
    def sub(f,vals):
        vec=[vals.get(k,G[k]) for k in names]
        return f.compose(*(C.constant(z) if isinstance(z,(int,fmpq)) else z for z in vec))

    # Use Y for the constant A in S = AX+B.
    B=-2*h*g*fmpq(1,3)
    linear=dict(S=Y*X+B,omF=4-2*Y,hFF=(5-Y)*h)
    cub=sub(cubic,linear)
    def coef(f,var,power):
        idx=names.index(var)
        terms={}
        for ex,c in f.terms():
            if ex[idx]!=power:continue
            key=list(ex);key[idx]=0;terms[tuple(key)]=c
        return C.from_dict(terms)
    assert coef(cub,"X",3)==2*Y**2*(4*Y-3)
    cub=sub(cub,{"Y":fmpq(3,4)})
    assert coef(cub,"X",2)==-fmpq(14,3)*h*g
    assert coef(sub(cub,{"omG":0}),"X",1)==fmpq(9,8)*h
    print("Nonconstant S forces A=3/4, omega_F=5/2, h_F=0.",flush=True)
    para=dict(S=fmpq(3,4)*X,hF=0,hFF=0,omF=fmpq(5,2))
    H=sub(top("H30",env),para)
    assert coef(H,"X",3)==-fmpq(8,3)*(G["lFG"]+fmpq(5,4)*g)
    assert coef(H,"X",2)==-4*(G["lFF"]+fmpq(37,16))
    assert coef(H,"X",0)==-fmpq(4,3)*G["hFFF"]
    para.update(lFG=-fmpq(5,4)*g,lFF=fmpq(-37,16),hFFF=0)
    row=sub(top("W30",env)-fmpq(35,4)*top("L4_W11",env),para)
    assert all(row.degrees()[names.index("Y"+str(j))]<=0 for j in range(1,8))
    assert row.derivative(names.index("Y"))==-fmpq(15,2)*X**2
    trace=sub(top("L4_W11",env),para)
    assert trace==6*X**2*Y-X*G["Y1"]-2*G["Y2"]+4*b*X**2*(G["lGG"]+g**2)-5*b*X*g+fmpq(15,4)*b
    assert row.degrees()[0]<=3
    print("Parabolic mixed row minus 35/4 times trace =",row,flush=True)
    print("Recovered Y has powers 1,0,-1,-2 in X. The constant coefficient of its trace is 15 beta/4.",flush=True)
    from regular_position_constant import check
    check(top,env,sub,coef,G)


if __name__=="__main__":main()
