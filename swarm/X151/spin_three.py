from spin_series import *
from contextlib import redirect_stdout
import io
def test(case,src=None):
    with redirect_stdout(io.StringIO()):a,y=make(case,src,3)
    if not case:
        for f,g in zip((a.X,a.V,a.U),("A","L","Y")):f[-1]=a.g[g]
        y=a.plug(y,dict(X=a.g["A"],V=a.g["L"],U=a.g['Y']))
    a.extend()
    y3=a.evaluate(3,chosen=("Q","C42","Q4"))
    z=a.red(y3['C42']+2*a.gs**2*a.g['ni']*y3['Q'])
    print(case,"initial",len(z),a.show(z),flush=True)
    if case!=1:
        v=a.pivot(y3["Ric"],"X")
        z=a.map(z,X=v)
    else:print("Ric",a.show(y3['Ric']),flush=True)
    print(case,"no Ric",len(z),a.show(z),flush=True)
    if case==0:
        P,g,A,L,Y=sy.symbols("P g A L Y")
        f=a.sy(z)
        q=a.sy(y['Q'])
        c=a.sy(y['C'])
        for t in (q,c):
            print("f/V",fac(f.diff(L)/t.diff(L)), 'f/U',fac(f.diff(Y)/t.diff(Y)),flush=True)
        print("qgc",fac(f.subs(P,(g-1)/(2*g-1))),flush=True)
        print("g=-.5",fac(f.subs(g,-sy.S.Half)),flush=True)
        M=sy.Matrix([[q.diff(x),c.diff(x)] for x in (L,Y)])
        terms=[fac(w) for w in M.inv()*sy.Matrix([f.diff(x) for x in (L,Y)])]
        print("terms",terms,flush=True)
        diff=fac(f-terms[0]*q-terms[1]*c)
        print("final",diff,flush=True)
    return a,y,z
if __name__=='__main__':
    src=load(3)
    for case in (2,1,0):test(case,src)
