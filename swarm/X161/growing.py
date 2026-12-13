"""Through level five. Compare both phases at a moving pole over generic clock."""
import sys,traceback
import sympy as sy
sys.path.insert(0,'swarm/X152')
from ordinary import Lift
from rows import build
from transfer import delta,group,weights
from slopes import face

def indicial(r,F):
    # Perturb in z^s. Normalized p,Y jets have recurrence
    # q_(j+1)=V*((j+1)-z*d/dz)q_j. The variable i below is a jet index.
    R=sy.Rational
    s,x,v,u,n,e=sy.symbols('s x v u n e')
    top=[face(r,F[k],[(1,1,1,1,j)]) for k,j in [('Q',4),('C',5)]]
    for y2,x0,want in [
        (R(-1,4),0,(s-1)**3*(s-2)*(s-3)*(s-4)),
        (R(-1,9),1,(s-5)*(s+2)*(8*s*s-59*s+65)*(8*s*s-11*s-40)),
        (R(5,583),1,(s+2)*(s+3)*(40*s*s-1243*s+5529)*(40*s*s-683*s-200))]:
        env={key:sy.Symbol('u'+key) for key in r.names}
        env.update(k=1/sy.sqrt(y2),L=sy.sqrt(y2),X=x0+e*x,n=n,h=1/n)
        if x0:env['pp']=2-4*env['b20']+2*env['b02']-8-80*y2
        for name,w0,w1 in [('P',x0+1,x+v),('T',0,u)]:
            for i in range(10):
                env[name+str(i)]=w0+e*w1
                w1=sy.expand((i+1-s)*w1+(i+1)*v*w0)
                w0*=i+1
        forms=[(1-s-2*x0)*x+x0*v]
        for f in top:
            val=sum(sy.Rational(str(c))*sy.prod(env[a]**j for a,j in zip(r.names,m) if j)
                    for m,c in f.to_dict().items())
            assert sy.expand(val.subs(e,0))==0
            forms.append(sy.expand(val.diff(e).subs(e,0)))
        mat,rhs=sy.linear_eq_to_matrix(forms,[x,v,u])
        assert rhs.is_zero_matrix
        det=sy.factor(mat.det())
        print('indicial',y2,det)
        assert sy.monic(det,s)==sy.monic(want,s)
        assert all(root.is_integer for root in sy.polys.polytools.ground_roots(want,s))

class BeforeFast(Lift):
    def prepare(self,r,F):
        # Remove both the quadratic restriction on A and the relation
        # d0=12E+7 from the helper. B2 stands for the free d0.
        A,E,n,d0,b20=self.get('A E n B2 b20')
        self.rules.remove(A*A+n*n/2)
        self.params.pop('c21')
        self.params['pp']=2+2*E-2*b20-d0
        super().prepare(r,F)

def fast_start(r,F):
    q=BeforeFast(3,2,(r,{k:F[k] for k in 'QCMN'}),True,True)
    A,E,n,d0,B,V,t,h=q.get('A E n B2 b11 V t h')
    assert q.red(A*A+n*n/2) and not any(q.step(0).values())
    f=q.step(1)
    assert f['N']==-32*V
    q.replace(X=A,V=q.z,U=t)
    f=q.step(2)
    print('fast order two',f)
    assert q.X[2]==-A**2-n**2 and q.U[2]==0
    val=q.solve(f['Q'],'E')
    print('fast E',val)
    assert val==(d0+4)*A**2*h**2/6+A*B*h+d0/6-q.one/4
    assert q.sub(f['N'],E=val)==-32*(2*A**2+n**2)/5

class Free(Lift):
    def prepare(self,r,F):
        # At linear tilt the elimination of the term of weight 5 in M
        # requires Pi = 0. At fast tilt c21 must remain free initially.
        if self.fast:self.params.pop('c21')
        super().prepare(r,F)

def linear(case,src):
    q=Free(case,2,src,True,True)
    a,b,c,d,n,h,B,E=q.get('a b c d n h b11 E')
    f=q.step(0)
    print('linear y^2',q.y0)
    if case==2:
        assert f['M']-f['M'].subs(dict(a=0,b=0,c=0,d=0))==9*q.S*h*a/2
        print('M0',f['M'])
        return
    t=q.solve(f['M'],'c30')
    assert not any(q.sub(e,c30=t) for e in f.values())
    q.replace(c30=t)
    print('c30',t)
    f=q.step(1)
    p=q.red(h*(f['N']+4*f['M']/(15*q.y0)))
    assert p==(735*B if case==0 else -5149037927*B/105375)
    print('(N1+4 M1/(15 y^2))/n',p)
    q.replace(b11=q.z)
    m=q.red(n*n*q.sub(f['M'],b11=q.z))
    assert m==a*q.diff(m,'a')
    t=q.solve(q.diff(m,'a'),'c12')
    assert not q.sub(m,c12=t)
    print('n^2 M1',m,'c12',t)
    f=q.step(2)
    osc=q.red(n*(f['M']-f['M'].subs(dict(a=0,b=0,c=0,d=0))))
    e=-13*q.one/18 if case==0 else 1949*q.one/1166
    assert osc==4*(E-e)*b+4*d
    print('n M2 oscillator terms',osc,'E',e)
    z=q.red(h*h*(f['N']+2*f['M']/(5*q.y0)))
    z=q.sub(q.sub(z,c12=t),E=e)
    print('(N2+2 M2/(5 y^2))/n^2',z)
    assert z==(1056*q.one/25 if case==0 else 242186048*q.one/87875)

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
    src=build()
    r,F=src
    indicial(r,F)
    fast_start(r,F)
    for name,loss in zip('QCMN',[4,5,4,7]):
        cubic=delta(r,F[name],'a3 b3 c3 d3')
        weight=max(group(r,cubic,weights(1,1,1)),default=-100)
        print('cubic loss',name,loss-weight if cubic else 'absent')
        assert (5 if name=='M' else loss)-weight>=(7 if name=='N' else 10)
    for i in (2,0,1):linear(i,src)
    fast(src)
    print('PASS')
if __name__=='__main__':
    try:test()
    except Exception:traceback.print_exc();raise SystemExit(3)
