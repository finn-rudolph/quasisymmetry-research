"""Comparison at a log-free fast pole with nonzero second transport.

Reconstruct the forced disk from X152 and check the low-order combination.
The cubic harmonic contributes first at order 7 to N, not retained here.
"""
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'swarm/X152')
from ordinary import Lift
from full import build
from transfer import group, weights, delta

def main():
    data=build()
    r,F=data
    for name,cap in zip('QCMN',[0,0,2,5]):
        extra=delta(r,r.sub(F[name],a=r.z,b=r.z))
        degree=max(group(r,extra,weights(1,1,1)),default=-99)
        assert degree<=cap
        assert not delta(r,extra,'a3 b3 c3 d3') if name!='N' else delta(r,extra,'a3 b3 c3 d3')==(3*r.g['c3']-r.g['a3'])/5
        print(name,'change degree',degree)
    q=Lift(3,6,data,free_c30=True)
    g=q.g
    E,A,n,c,d,W,R,H=q.get("E A n c d W U3 U4")
    # A^2=-n^2/2, b11=c21=c03=j2=0, E=b02-b20, d0=12 E+7.
    assert not q.red(2*A**2+n**2)
    eq={}
    for i in range(7):
        f=q.step(i)
        if i==1:
            assert f['N']==-32*g['V']
            q.replace(X=A,V=q.z,U=g['t'])
        if i==2:q.replace(V=g['V2'])
        if i==3:
            q.replace(U=R)
            for name,col in [('M','c30'),('C','t'),('N','V2')]:
                slope=q.diff(f[name],col)
                v=q.solve(f[name],col) if col!='V2' else q.red(g['V2']+f[name]*3*A*q.h**2/16)
                assert not q.sub(f[name],**{col:v})
                assert slope=={'M':-30*n*n,'C':n*n/2,'N':32*A/3}[name],slope
                print(i,col,'pivot',slope,'solution',v if len(v)<15 else 'oscillatory part '+str(v-v.subs(dict(c=0,d=0))))
                q.replace(**{col:v})
                f={k:q.sub(z,**{col:v}) for k,z in f.items()}
        if i==4:q.replace(U=H)
        if i>=4:
            for k,z in f.items():
                assert not any(z.degrees()[q.idx[l]]>0 for l in ('X','V','U','V2','t','c30'))
                eq[k+str(i)]=z
    comb=q.red(eq['N5']-8*(eq['M6']+A*eq['M5'])/5)
    moving=comb-comb.subs(dict(U3=0,U4=0,c=0,d=0))
    print('N5-8(M6+A M5)/5, part in c,d,U3,U4:',moving)
    assert moving==-(A*n*d+n*n*c)/50
    assert not q.red(2*A**2+n**2)
    print('Fast combination PASS')

if __name__=='__main__':
    try:main()
    except Exception:
        import traceback; traceback.print_exc(); raise SystemExit(3)
