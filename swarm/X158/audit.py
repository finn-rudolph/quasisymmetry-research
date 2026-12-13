"""Two checks of the transported boundary series and polynomial changes of variables."""
from boundary import generate, force, transformed, Matrix
from swarm.X153.review.sections import substitute
from verify_P import regen
from raw_fixed import fixed_test

def check():
    # Recompute stationary values and the regular signed face from the free jets.
    fixed_test()
    regen()
    G=generate(11)
    q=G.q
    a,b,t=[q.g[k] for k in ('a','b','v')]
    old=G.NR
    force(G)
    F=q.D(q.N0,q.FF)+(7*a-5*b*t)*q.N0
    substitute(q,q.FF,[(q.R0,G.red),(q.N0,old),(F,G.NR)],G,2)
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    W0=G.extra[1]
    assert W0==W+4*G.red[6]/3
    sub=[X,Y,B,V,A,C,W0,d,h]
    assert G.F==[f.compose(*sub) for f in G.red+G.NR]
    assert not any(f.derivative(G.idx['C']) or f.derivative(G.idx['W']) for f in G.F)
    for case in [1,2]:
        originals=transformed(G,case)
        restored=[f.compose(X,Y,B,V,A,C,W,d*Y*X**(3-case),h) for f in originals]
        for actual,expected in zip(restored,G.F):
            if case==1:
                assert actual==expected.subs({'V':0})
            else:
                quotient,rem=divmod(actual-expected,W0)
                assert not rem and actual==expected+quotient*W0
        print("original slot ring, all generators restored PASS",case)
    print("audit PASS")

if __name__ == "__main__":
    check()
