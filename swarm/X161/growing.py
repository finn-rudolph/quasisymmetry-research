"""Through level five. Compare both phases at a moving pole over generic clock."""
import sys,traceback
sys.path.insert(0,'swarm/X152')
from ordinary import Lift, more
from transfer import delta,group,weights

class Free(Lift):
    def prepare(self,r,F):
        # At linear tilt the elimination of the term of weight 5 in M
        # requires Pi = 0. At fast tilt c21 must remain free initially.
        if self.fast:self.params.pop('c21')
        super().prepare(r,F)

def linear(case,src):
    q=Free(case,3,src,True,True)
    a,b,c,d,n,h=q.get('a b c d n h')
    f=q.step(0)
    print('linear y^2',q.y0)
    if case==2:
        assert q.diff(f['M'],'a')==9*q.S*h/2
        print('M0',f['M'])
        return
    t=q.solve(f['M'],'c30')
    assert not any(q.sub(e,c30=t) for e in f.values())
    q.replace(c30=t)
    print('c30',t)
    f=q.step(1)
    p=q.red(n*f['B'])
    assert q.diff(p,'b11').is_constant() and p and p==q.g['b11']*q.diff(p,'b11')
    print('n B1',p)
    q.replace(b11=q.z)
    m=q.red(n*n*q.sub(f['M'],b11=q.z))
    q.step(2)
    t=q.red(n*n*q.step(3)['B'])
    assert m==a*q.diff(m,'a') and t==a*q.diff(t,'a')
    z=q.red(t*q.diff(q.diff(m,'a'),'c12')-m*q.diff(q.diff(t,'a'),'c12'))
    print('n^2 M1',m,'n^2 B3',t,'determinant times a',z)
    assert z==a*q.diff(z,'a') and z and q.diff(z,'a').is_constant()

def fast(src):
    # X158's fast comparison, starting with c21 free at order three.
    r,F=src
    q=Free(3,6,(r,{k:F[k] for k in 'QCMN'}),True,True)
    g=q.g
    A,E,n,t,Z,R,H,a,b,c,d=q.get('A E n t V2 U3 U4 a b c d')
    q.replace(b11=q.z)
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
                print('fast',i,col,'pivot',slope,'value',v)
                if col!='V2':assert not kin(v)
                if col=='c30':
                    assert v==g['c12']-6*E**2/5-13*E/5-47*q.one/60-7*A*q.h*g['c21']/5
                    # A/n imaginary and c21 real.
                    v=q.sub(v,c21=q.z)
                    q.replace(c21=q.z)
                    f={k:q.sub(z,c21=q.z) for k,z in f.items()}
                q.replace(**{col:v})
                f={k:q.sub(z,**{col:v}) for k,z in f.items()}
            assert not any(f.values())
        if i==4:q.replace(U=H)
        if i>=4:
            for k,f0 in f.items():
                assert not any(f0.degrees()[q.idx[l]]>0 for l in ('X','V','U','V2','t','c30','c21'))
                eq[k+str(i)]=f0
    comb=q.red(eq['N5']-8*(eq['M6']+A*eq['M5'])/5)
    T=g['W']+3*g['b20']+4*g['c12']
    P=T/200-19*E**2/125+89*E/1000+161*q.one/2000
    Q=2*P+89*q.one/600-3*E/50
    print('moving part',kin(comb))
    assert kin(comb)==n*n*a*P+n*A*b*Q-(A*n*d+n*n*c)/50
    W=3648*E**3+2744*E**2-(120*E+110)*T-1902*E-1315
    assert eq['C4']==-n*A*W/10
    residual=W+200*(120*E+110)*P
    print('Q-2P',Q-2*P,'C4 after P',residual,'at E=89/36',q.sub(residual,E=q.one*89/36))
    assert residual==1536*E**2+1988*E+456
    assert q.sub(residual,E=q.one*89/36)==q.one*398483/27

def test():
    src=more()
    r,F=src
    for name,loss in zip('QCMNAB',[4,5,4,7,8,10]):
        cubic=delta(r,F[name],'a3 b3 c3 d3')
        weight=max(group(r,cubic,weights(1,1,1)),default=-100)
        print('cubic loss',name,loss-weight if cubic else 'absent')
        assert loss-weight>3
        if name in 'QCMN':
            assert (5 if name=='M' else loss)-weight>=(7 if name=='N' else 10)
    for i in (2,0,1):linear(i,src)
    fast(src)
    print('PASS')
if __name__=='__main__':
    try:test()
    except Exception:traceback.print_exc();raise SystemExit(3)
