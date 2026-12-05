"""Next weighted equations after the three equal-rate lower symbols, B=u^2."""
from lower_tie import run,project,sym
import sympy as s
import sys


def main(engine,order):
    sc,raw,n=run(engine,order)
    rows=project(sc,raw,n,order)
    R,Z,y,theta,K,o,c,d,q=s.symbols("R Z y theta K0 o c d q")
    G=-8*R**2*Z-5*R*y+256*Z*(o-4)*y
    subs={theta:1,R:q*Z,y:-64*Z**2/5,K:5/(512*Z**2),o:4-5*q*(q-8)/2048}
    def at(p):return s.factor(p.subs(subs,simultaneous=True))
    assert at(G)==0
    W=rows["W31"]
    initial={"H41":(3,Z*(c+d)**2/(c*d)),
             "H42":(3,-Z*(c-d)*(c+d)/(c*d)),
             "B":(4,y),"I":(0,0)}
    for name,(shift,factor) in initial.items():
        for j in range(order+1):
            p=s.factor(sym(rows[name][j]).subs(theta,1)-
                       (factor*sym(W[j-shift]).subs(theta,1) if j>=shift else 0))
            if p:
                print(name,"first weight",j,"initial",s.factor(p),flush=True)
                print(name,"on tie",at(p),flush=True)
                break
        else:print(name,"vanishes through",order,flush=True)
    print("complete")


if __name__=="__main__":main(sys.argv[1],int(sys.argv[2]))
