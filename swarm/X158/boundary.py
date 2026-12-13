"""Transport the scaled C43 on the X153 isotropic boundary."""
from pathlib import Path
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / "X153"), str(here.parent / "X151")]
from P_ideal import generate, remove, runX0
from P_reduce import transformed
from P_matrix import Matrix, sp, expr, fmpq
from P_degree import minimal

# testhor configures Singular's scratch location at import.
tempfile.tempdir = str(here)
def bases(G):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    assert G.C0==(-3*X**2+4*X*Y+3*X*B-3*Y**2-Y*B)/8+4*V-5*A
    assert G.extra[1].derivative(G.idx['h'])==-8*X*X*Y*Y*V/3
    b,v,a=sp.symbols('b v a')
    def check(mp,sym,targets):
        pol=[sp.expand(expr(G,f.subs(mp),dict(B=b,V=v,A=a))) for f in G.F]
        basis=sp.groebner(pol,*sym,order='grevlex',domain=sp.QQ)
        print('point',mp,'basis',list(map(sp.factor,basis)),flush=True)
        for p in targets:assert not basis.reduce(sp.expand(p))[1],p
    check(dict(X=1,Y=0),[b,v,a],[16*a+1,v,b])
    check(dict(X=0,Y=1),[b,v,a],[(16*a+1)**4])
    check(dict(X=0,Y=1,A=fmpq(-1,16)),[b,v],[v*(16*v-b*b-b),(2*b+1)*(b*b+b-16*v)])
    check(dict(X=0,Y=0,B=1),[v,a],[a,16*v-1])
    check(dict(X=0,Y=0,B=0,V=1),[a],[a-1])
    assert G.F[4].subs(dict(X=0,Y=0,B=0,V=0,A=1))==G.one*240
    print('small sectors pass',flush=True)


def force(G):
    """On the face: delta N + (7a-5bt) N = 0. delta z = 2z."""
    X,Y,B,V,A,C,W,d,h = G.ctx.gens()
    xs = G.xs
    NR = G.NR
    rates = []
    for i in range(len(NR)):
        u = 7*xs['a'][i]-5*xs['b'][i]-10*xs['v'][i]
        u -= 5*sum((xs['b'][j]*xs['v'][i-j] for j in range(1,i)), G.zero)
        rates.append(u.compose(X,Y,B,V,A,G.C0,W,d,h))
    G.NR = [(2*i-10)*h + sum((rates[j]*NR[i-j] for j in range(1,i)),G.zero)
            for i,h in enumerate(NR)]
    for f in G.NR[1:6]:
        assert not divmod(f, G.red[4])[1]
    return remove(G)

def main(n=10,test=0,deg=20):
    G = force(generate(n))
    if not test:
        bases(G)
    for case in [1,2]:
        if test in (0,case):
            F = transformed(G,case)
            print("mixed degrees",case,[len(f) for f in F])
            for p in (65521,65519):
                minimal(G,case,p,60,deg)
    print("boundary pilot pass")

if __name__=='__main__':
    main(*map(int,sys.argv[1:]))
