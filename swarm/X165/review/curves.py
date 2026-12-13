"""Real disk exterior derivative and direct conic substitution, no lane solves.
Run from repository root.  A^-1 is Z, n^-1 is h and 1/k is L.
"""
import sys, traceback
from flint import fmpq_mpoly_ctx
import sympy as s
sys.path.insert(0,'swarm/X161/review')
import disk

names='S k L A Z n h r v f w pp b20 b02 c30 c12 e40 e31 e22 e13 e04 pp2'.split()
R=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,R.gens()))
S,k,L,A,Z,n,h,r,v,f,w,pp=R.gens()[:12]
zero=R.constant(0)
K=k*k
def red(F):
    for relation in [S*S+1-2*A*L**2+L**4,k*L-1,A*Z-1,n*h-1]:
        F%=relation
    return F

def project(raw,first):
    o=-n/2 if first else n
    def D(F):
        return red(o*(S*(k*F.derivative('k')-L*F.derivative('L'))+
                      2*L**2*(L**2-A)*F.derivative('S')))
    X=-n*S
    p=red(D(k)*L+X)
    Y=(n-o)*(L**2-A)
    assert not red(D(X)-X**2-n*n*(1-L**4)-2*n*L**2*Y)
    env=dict(I2=n*r,I4=n*f,X=X,b11=zero,c21=zero)
    for i in range(10):
        env['P'+str(i)],env['T'+str(i)]=p,Y
        p,Y=D(p),D(Y)
    if first:
        env.update(a=-n*v*K*S,b=n*v*(K-A),a3=-n**3*w*K*S,b3=n**3*w*(K-A))
    else:
        env.update(c=n*v*K*S,d=n*v*(K-A))
    for a,b,j in [('a','b',1),('c','d',2),('a3','b3',1),('c3','d3',3)]:
        env.setdefault(a,zero)
        env.setdefault(b,zero)
        assert not red(D(env[a])+j*n*env[b]) and not red(D(env[b])-j*n*env[a])
    out={}
    for key,F in raw.items():
        if not first and '4' in key: continue
        assert all(i<=0 or a in env or a in g for a,i in zip(disk.names,F.degrees()))
        vals=[env.get(a,g.get(a,zero)) for a in disk.names]
        poly=red(F.compose(*vals,ctx=R))
        for ex,co in poly.to_dict().items():
            assert ex[0]<=1 and ex[1]*ex[2]==0
            ix=(key,int(ex[1])-int(ex[2]),int(ex[0]))
            out[ix]=out.get(ix,zero)+R.term(co,(0,0,0)+ex[3:])
    return out

def eliminate(rows,first):
    ans={}
    for name in ('b20 b02 pp c30 c12 f' + ('' if first else ' v')).split():
        choices=[]
        for key,f0 in rows.items():
            if '4' in key[0] or (first and key in [('Q3',0,0),('C32',2,0)]):continue
            c=f0.derivative(name)
            if len(c)!=1:continue
            ((ex,coef),)=c.to_dict().items()
            inv=(Z**ex[3]*A**ex[4]*h**ex[5]*n**ex[6])/coef
            if red(inv*c)==1:choices.append((len(f0),key,inv))
        assert choices,(name,list(rows))
        _,key,inv=min(choices,key=lambda y:y[:2])
        print('solving',name,'from',key,'pivot',rows[key].derivative(name))
        expr=red(g[name]-inv*rows[key])
        def update(D):
            subs=[expr if a==name else g[a] for a in names]
            return {u:red(t.compose(*subs)) for u,t in D.items()}
        ans=update(ans)|{name:expr}
        rows={key:y for key,y in update(rows).items() if y}
    return ans,rows

def check(raw):
    ans,left=eliminate(project(raw,False),False)
    assert not left
    assert ans['pp']==n**2*((A**2-1)*r**2*n**2+2*r-A/2)
    assert ans['v']==(1-2*A*n*n*r*r)/4
    print('matched pp, v',ans['pp'],ans['v'])
    ans,left=eliminate(project(raw,True),True)
    C=('C32',2,0)
    Q0=('Q3',0,0)
    assert set(ky for ky in left if '4' not in ky[0])=={C,Q0}
    assert red(left[C]*h)==(7*A*(3*A-2*r)**2+81*A+108*r)*n*n/8-7
    a,b,t,V,W=s.symbols('A r n2 v w')
    D=7*a*(3*a-2*b)**2+81*a+108*b
    def sym(F):
        env={'A':a,'Z':1/a,'r':b,'v':V,'w':W}
        expr=s.S.Zero
        for ex,q in red(F).to_dict().items():
            power=ex[5]-ex[6]
            assert not power%2
            expr+=s.Rational(str(q))*t**(power//2)*s.prod(env[u]**j for u,j in zip(names,ex)
                    if j and u not in ['n','h'])
        return expr
    HJ=s.cancel(sym(h*h*left[Q0]).subs(t,56/D))
    assert s.degree(HJ,V)==1
    H,J=HJ.subs(V,0),HJ.diff(V)
    P=s.cancel(sym(ans['pp']*h*h).subs(t,56/D))
    r0=(11+s.sqrt(247))/21
    for F,want in [(H,(16*b-21)/4),(J,(726-152*b)/(160*b/3+152)),(P,2*b-s.Rational(7,2))]:
        assert not s.radsimp((F-want).subs({a:1,b:r0})).expand().simplify()
        print('reference',s.radsimp(F.subs({a:1,b:r0})).expand())
    VV=s.factor((-H/J).subs(b,3*a/2))
    print('first v',VV)
    assert not s.cancel(VV-(117181*a*a-136864)/(243*(219*a*a+28)))
    def family(F):
        return s.factor(sym(F).subs({t:56/(243*a),b:3*a/2,V:VV}))
    assert not s.cancel(family(ans['pp'])-28*(85*a*a-112)/(6561*a*a))
    point=s.sqrt(s.Rational(112,85))
    assert VV.subs(a,point)==s.Rational(1972,8649)
    for name,F in ans.items():
        F0=family(F*Z if name=='f' else F)
        print(name if name!='f' else 'I4/(An)',F0,'zero slope',F0.subs(a,point))
    for key,power,want in [('C42',3,-(36-7*VV)/10),('Q4',4,(36+38*VV)/5)]:
        assert not s.cancel(family(left[key,4,0]*h**power)-want)
    point=s.sqrt(s.Rational(5308912,2419885))
    assert VV.subs(a,point)==s.Rational(36,37)
    off={u:0 for u in names if u.startswith('e') or u=='pp2'}
    C3={key:family(h**3*poly.subs(off)) for key,poly in left.items() if key[0]=='C43'}
    C3={key:F for key,F in C3.items() if F}
    assert set(C3)=={('C43',2,1),('C43',4,1)}
    assert not s.cancel(C3['C43',4,1]-(36-37*VV)/30)
    F=C3['C43',2,1]
    assert s.cancel(F.diff(W))==s.Rational(1,5)
    q=s.cancel((-5*F.subs(W,0)/a).subs(a,point))
    assert q==-s.Rational(58676507714214142240,580772104607475459)
    print('lift Va/(An^3)',q,'C42, Q4 leading',*[val.subs(a,point) for val in [-(36-7*VV)/10,(36+38*VV)/5]])

if __name__=='__main__':
    try:
        check(disk.disk())
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
