"""Audit orders four to nine in the corrected equations without expanding
any candidate generalized eigenspace in powers of an external log variable.
"""
from late import data,pull,env,a,raw,fmt,rat
import sys
sys.path.insert(0,'swarm/X204')
from correct import identities
from flint import fmpq
from disk import Ring
b,p=data()
r,rows,_=identities()
names=[n+str(i)+'L'*s for n in 'xvu' for i in range(4,10) for s in range(6)]
B=Ring(a.names+names)
g=B.g
O=B.zero
for n in names:
    if n+'L' in names:B.der[n]=g[n+'L']
defect=(4-9*g['d']-8*g['H22'])/8
B.der['R']=defect
B.der['H']=g['u4L']
def lift(q):
    return q.compose(*[g[n] for n in a.names])
def low(f):
    return f.compose(*[a.g.get(n,a.zero) for n in B.names])
def mul(f,h):
    return [sum((f[i]*h[j-i] for i in range(j+1)),O) for j in range(10)]
def const(c):return [B.const(c)]+[O]*9
def leg(s,l):
    return l+[g[s+str(i)] for i in range(4,10)]
x,v,u=[leg(s,q) for s,q in [('x',[O,O,O,O]),('v',[B.one,O,g['Z'],O]),('u',[O,g['t'],O,g['R']])]]
u[4]=g['H']
jets={'X':x,'p0':[p+q for p,q in zip(x,v)],'t0':u,'K':const(-4),'r':const(fmpq(-1,4))}
def step(f,i):return mul(v,[(i-j)*y-B.D(y) for j,y in enumerate(f)])
for s in 'pt':
    for i in range(1,6):jets[s+str(i)]=step(jets[s+str(i-1)],i)
def wt(n):
    if n in ('K','r','X'):return dict(K=2,r=-2,X=1)[n]
    if n[0] in 'pt':return int(n[1:])+1
    return 0
def calc(f,k):
    o=const(0)
    for m,c in f.terms():
        h=const(c)
        d=k
        for n,i in zip(r.names,m):
            if not i:continue
            d-=wt(n)*i
            if n in jets:t=jets[n]
            elif n=='e':t=const(2-g['d'])
            elif n=='H40':t=const(0)
            else:t=const(g[n])
            for _ in range(i):h=mul(h,t)
        assert d>=0
        o=[v+w for v,w in zip(o,[O]*d+h)]
    return o
def ric():
    return [f-h+(u[i-3]/2 if i>=3 else 0)+(fmpq(1,16) if i==6 else 0)
        for i,(f,h) in enumerate(zip(step(x,1),mul(x,x)))]
out={'Ric':ric()}
for n,i in zip('QCMN',(4,5,5,7)):
    out[n]=calc(rows[n],i)
for n,o in out.items():print(n,[(len(f),len(str(f))) for f in o])
pats={'x':p.X,'v':p.V,'u':p.U}
def slot(n,i):return 'H' if n=='u' and i==4 else n+str(i)
def shifts(n,i):return {'x':[i-1],'v':[i-1,i-2],'u':[i-1,i-3,i-4]}[n]
def sh(f,c):
    for i in c:f=B.D(f)+i*f
    return f
def plug(f,m):return B.sub(f,**m)
solv={'u4L':O}
for i in range(4,9):
    for n,k in zip('xvu',['Ric','Q','C']):
        if n=='u' and i==8:continue
        key=slot(n,i)
        target=lift(pull(p,pats[n][i]))
        scale={'x':-1,'v':fmpq(8,3),'u':1}[n]
        f=out[k][i]
        if n=='u' and i==4:
            diff=sh(g['H'],shifts(n,i))
        else:
            diff=sh(g[key]-target,shifts(n,i))
        t=plug(f-diff*scale,solv)
        print(n,i,len(f),len(target),'diff',len(t),str(t)[:200])
        assert not t
        if n=='u' and i==4:
            for j in range(1,6):solv['u4'+'L'*j]=O
        else:
            for j in range(6):
                solv[key+'L'*j]=target
                target=plug(B.D(target),solv)
            assert not target
for k,i in [('M',5),('M',6),('M',7),('N',4),('N',6),('M',9)]:
    f=plug(out[k][i],solv)
    if i==9:f=B.sub(f,H22=(4-9*g['d'])/8)
    t=f-lift(b[k.lower()+str(i)])
    print(k,i,'final',len(out[k][i]),len(f),'diff',len(t),str(t)[:200])
    assert not t

