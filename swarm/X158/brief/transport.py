"""Exact cheap test of the two cubic modes and X153's signed endpoint cases."""
from pathlib import Path
import sys
import sympy as sp

root = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(root/"X153"), str(root/"X151"), str(root/"X152")]
from Gscaled import Face
from hnormal import expr
from swarm.X152.check import free_jets

def response():
    r, rows = free_jets(4)
    n, P, S, a1, b1, a3, b3 = r.get("n P S a3 b3 c3 d3")
    p = P-n*S
    for key, f in rows.items():
        base = f.subs(dict(a=0,b=0,c=0,d=0))
        d = base-base.subs(dict(a3=0,b3=0,c3=0,d3=0))
        print(key, "delta", d)
        if key == 'C43':
            assert 5*d == 3*a3-a1
            N=-d
        elif key == 'C42':
            assert 5*d == b1-9*b3
            A=-d
        elif key == 'Q4':
            assert 5*d == 2*p*(a1+9*a3)+4*n*b1+36*n*b3
            B=-d
        else:
            assert not d
    assert r.D(N)==n*A
    M=r.D(r.D(N))+n*n*N
    assert not r.D(r.D(M))-(-9*n*n*M)
    DA=r.D(A)
    assert 8*n*a1==5*(9*n*N+DA) and 24*n*a3==5*(n*N+DA)
    assert 8*n*n*b1==-5*(9*n*n*A+r.D(DA))
    assert 72*n*n*b3==-5*(n*n*A+r.D(DA))
    assert not n*B+p*(3*n*N+DA)-5*n*n*A-r.D(DA)
    assert not (DA+9*n*N).subs(dict(a3=0,b3=0))
    assert not (B-6*p*N+4*n*A).subs(dict(a3=0,b3=0))
    print("transport identities pass")

def gtable():
    F = Face()
    F.cached()
    x,g,Z,d,h,w=sp.symbols('x g Z d h w')
    for i in (1,2,3):
        eq={k:sp.factor(expr(F,f,{'R0':h,'R1':w})) for k,f in F.fixed(i,0).items()}
        for case in (0,1,2):
            if case==0:
                if i==3:continue
                pol=[f.subs({Z:0,g:0}) for f in eq.values()]
                names=[x,d] if i==1 else [w]
            elif case==1:
                pol=[f.subs({Z:0,h:2}) for f in eq.values()]
                names=[x,d,g] if i==1 else [w,g] if i==2 else [w,d,g]
            else:
                pol=[f.diff(g) for f in eq.values()]
                names=[x,h] if i==1 else [w,h]
            assert list(eq)==['Q','C','M','N']
            # Endpoint multiplier for the first scaled derivative of N, if N
            # has pole order 5 in the p (I/II) or X (III) scaling.
            t = h if case==2 else 2
            mult = {1:5*x+t*(1-x), 2:5*w+t, 3:5-t}[i]
            print("type",i,"case",case,"transport multiplier",mult)
            old = sp.groebner(pol,*names,order='grevlex',domain=sp.QQ)
            for tag, rows in [('QCM',pol[:3]),('QCM, transport',pol[:3]+[pol[3]*mult])]:
                G=sp.groebner(rows,*names,order='grevlex',domain=sp.QQ)
                same = list(old)==list(G)
                print(tag, "agrees with QCMN",same)
                if tag=='QCM, transport':
                    assert same
                    print("basis", [sp.factor(y) for y in G])
    # Also check the g*x finite case of III. Here one power of x is
    # lost, giving k^2 p X^4 and multiplier w+2 at the second stage.
    from Gscaled import group
    X,G,Z,D,H,W=F.ctx.gens()[:6]
    R=2*F.one
    q=G/2
    mp={'x':F.one}
    for i in range(6):
        mp['R'+str(i)],mp['q'+str(i)] = R,q
        R *= W+i
        q *= -H-W+i
    rows=[]
    for key,deg in zip("QCMN",[2,3,4,5]):
        tab=group(F,F.F[key].subs({'d':0}),x=1,**{j:int(j[1]) for j in F.names[4:]})
        f=tab[deg]+tab[deg-1].subs({'Z':0,**{f'q{i}':0 for i in range(6)}})
        f=f.compose(*(mp.get(j,F.g[j]) for j in F.names))
        rows.append(expr(F,f,{'R0':h,'R1':w}))
    rows[-1] *= w+2
    assert list(sp.groebner(rows,g,h,w,order='lex',domain=sp.QQ))==[1]
    print("type 3, finite g*x at g=0, transport multiplier w+2 gives unit ideal")
    print("endpoint comparison complete")
if __name__=="__main__":
    response()
    gtable()
