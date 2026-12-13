"""Positive directions of X153's boundary with the transported N condition."""
from clockP import unused
from verify_unstable import Lift,Expansion,sp,linear,angular
from qslib import singular as sg

def check(T,mp):
    f=[p.subs(mp) for p in T.rows]
    vs=[nm for j,nm in enumerate(T.names) if any(v.degrees()[j]>0 for v in f)]
    if not vs:
        return bool(any(f))
    cmd=sg.ring(0,vs,order='dp')+'\n'
    cmd+='ideal II='+',\n'.join(str(p) for p in f if p)+';\noption(redSB); ideal GG=std(II);\n'
    cmd+=sg.emit("basis","GG")
    out=sg.run(cmd,timeout=40,max_rss_gb=1.5)
    if not out.ok:
        print(out.summary(),out.output[-540:])
        raise SystemExit(3)
    print('normalized',mp,'basis',out.value('basis')[:440])
    return out.value('basis')=='1'


def run():
    q=Lift('u')
    q.lift(True)
    q.lift()
    angular(q)
    a,b,t=(q.g[k] for k in ['a','b','v'])
    q.N0=q.D(q.N0,q.FF)+(7*a-5*b*t)*q.N0
    L=linear(q,q.point(0,sp.I,0))
    assert L=={2:[sp.Matrix([0,sp.I/4,-sp.S.One/4,-sp.I/4,-sp.I/2,1,0])]}
    for B in [1,2,3]:
        L=linear(q,q.point(-4,1,B))
        print('new positive',B,{k:len(v) for k,v in L.items()})
        assert {k:len(v) for k,v in L.items()}=={1:{2:1},2:{1:1},3:{2:2,6:1}}[B]
        if B==1:
            assert L[2][0]==sp.Matrix([0,1,0,1,0,0,0])
            continue
        T=Expansion(q,4 if B==2 else 9,B)
        T.solve(True)
        X,Y,V,W,d,h=T.ctx.gens()
        assert check(T,dict(X=1))
        if B==2:
            assert T.rows==[-3*X**3*(6784*d+5809)/3584,-X**4*(25346048*d**2+67412224*d+44820351)/645120]
        if B==3:
            assert check(T,dict(X=0,Y=1))
            assert not any(f.subs(dict(X=0,Y=0)) for f in T.rows)
    print('Transported N positive directions passed.')

if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)


