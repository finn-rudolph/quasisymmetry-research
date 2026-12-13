"""Adapt X159's fast clock comparison to the simultaneous first and second pairs."""
from first import build as rates  # configure X152 module path
from ordinary import Lift
from full import build


def test():
    q=Lift(3,6,build(),first=True,free_c30=True)
    g=q.g
    A,E,n,t,Z,R,H,a,b,c,d=q.get('A E n t V2 U3 U4 a b c d')
    q.replace(b11=q.z)
    assert not q.red(2*A*A+n*n)
    eq={}
    def kin(f):
        return f-f.subs(dict(U3=0,U4=0,a=0,b=0,c=0,d=0))
    for i in range(7):
        f=q.step(i)
        if i==1:
            assert f['N']==-32*g['V']
            q.replace(X=A,V=q.z,U=t)
        if i==2:
            assert not any(f.values())
            q.replace(V=Z)
        if i==3:
            q.replace(U=R)
            for name,col in [('M','c30'),('C','t'),('N','V2')]:
                slope=q.diff(f[name],col)
                v=q.solve(f[name],col) if col!='V2' else q.red(Z+f[name]*3*A*q.h**2/16)
                assert not q.sub(f[name],**{col:v})
                assert slope=={'M':-30*n*n,'C':n*n/2,'N':32*A/3}[name],slope
                print(i,col,'pivot',slope,'solution, moving part',kin(v),flush=True)
                if col!='V2':assert not kin(v)
                if col=='c30':
                    assert v==g['c12']-6*E**2/5-13*E/5-47*q.one/60
                q.replace(**{col:v})
                f={k:q.sub(z,**{col:v}) for k,z in f.items()}
            assert not any(f.values())
        if i==4:q.replace(U=H)
        if i>=4:
            for k,f0 in f.items():
                assert not any(f0.degrees()[q.idx[l]]>0 for l in ('X','V','U','V2','t','c30'))
                if f0:
                    print(k+str(i),'terms',len(f0),'moving terms',len(kin(f0)),flush=True)
                    eq[k+str(i)]=f0
    comb=q.red(eq['N5']-8*(eq['M6']+A*eq['M5'])/5)
    print('combination',len(comb),'moving part',kin(comb),flush=True)
    print('C4',eq['C4'].factor(),flush=True)
    T=g['W']+3*g['b20']+4*g['c12']
    P=T/200-19*E**2/125+89*E/1000+161*q.one/2000
    Q=2*P+89*q.one/600-3*E/50
    assert kin(comb)==n*n*a*P+n*A*b*Q-(A*n*d+n*n*c)/50
    W=3648*E**3+2744*E**2-(120*E+110)*T-1902*E-1315
    assert eq['C4']==-n*A*W/10
    residual=W+200*(120*E+110)*P
    print('Q-2P',Q-2*P,'C4 after P',residual,'at E=89/36',q.sub(residual,E=q.one*89/36))
    assert residual==1536*E**2+1988*E+456
    print('Simultaneous-pair comparison PASS')


if __name__=='__main__':test()
