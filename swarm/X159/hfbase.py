"""Rational systems for large tilt boundary curves."""
from hfseries import *
from qslib import singular as sg
def basis(T,env,extra=[],timeout=25,expected=None,verbose=True):
    rows=[f.subs(env) for f in (T.rows+extra) if f.subs(env)]
    ns=[v for i,v in enumerate(T.names) if any(f.degrees()[i]>0 for f in rows)]
    print('base',env,'rows',len(rows),'unknowns',ns,flush=True)
    assert ns
    S=sg.ring(0,ns)+'\n'+sg.ideal(rows,variables=T.names)+'\noption(redSB);ideal G=std(I);\n'
    S+=sg.emit('B','G')
    r=sg.run(S,timeout=timeout,max_rss_gb=1.4)
    if not r.ok:
        print(r.summary(),r.output[-300:],flush=True)
        raise SystemExit(3)
    B=r.value('B')
    if verbose:print('basis',B[:500],flush=True)
    if expected:assert B==expected
    return B
def main():
    N=int(sys.argv[1])
    T=solve(N,False)
    X,V,Y,B,J,U,d,h=T.ctx.gens()
    g=X**2+V**2
    # All charts with small number of variables
    basis(T,dict(Y=0,X=1),expected='U,J,6*V+B,B^2+36')
    basis(T,dict(Y=0,X=0,V=1),expected='1')
    basis(T,dict(Y=0,X=0,V=0),expected='J^2,B*J,B^2')
    basis(T,dict(Y=1,X=0,V=0),expected='J^2,B*J,144*B^2+d^2,J*d^2')
    basis(T,dict(X=1,J=0),[g,h*Y-1],expected='1')
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

