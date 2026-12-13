"""Fast point, positive grading, polynomial log coefficients."""
from fast_log import *
from math import factorial
class PolyLog(Log):
 def unlog(self,f,pow):
    d=self.idx["W"]
    for i in range(pow):f=f.derivative(d)
    return f.subs(dict(W=0))/factorial(pow)
 def pivot_at(self,rows,k,var,log=0,affect=False):
    p=self.unlog(rows[k],log)
    assert p.derivative(self.idx[var])
    val=self.pivot(p,var)
    if affect:self.replace({var:val})
    else:
        for b in [self.X,self.V,self.U]:b[-1]=self.map(b[-1],**{var:val})
    rows.update(self.plug(rows,{var:val}))
    return val
 def current(self,X,V,U,chosen=None):
    self.X.append(X);self.V.append(V);self.U.append(U)
    return self.evaluate(len(self.U)-1,chosen)
 def basic(self):
    g=self.g
    n,ni,d,b20,B,S,X,U,V,A,t,P,Z,R,H,W,Y,J=[g[k] for k in 'nu ni d b20 b11 S X U V A t P Z R H W Y J'.split()]
    self.norm()
    first=self.current(A,P,t)
    assert first['N']==-32*P
    self.replace(dict(P=self.zero))
    second=self.current(X,Z+P*W,U)
    for k,v in [('Ric','X'),('Q','P'),('C','U')]:
        val=self.pivot_at(second,k,v)
    assert not any(h for k,h in second.items() if k!='N')
    assert self.X[2]==-n*n-A*A and not self.U[2]
    slope=n*n*(d/2+3*b20-3*g['b02']-3*self.one/4)+3*n*A*B+(d/2+2)*A*A
    assert self.V[2]==Z+W*slope
    assert self.V[2].derivative(self.idx['W'])==n*n+2*A*A+5*second['N']/32
    print('order 2 identity PASS',flush=True)
    # clone first three terms and use temporarily
    f=self.current(X+P*W,V+Y*W,R+H*W+J*W**2)
    for k,v,l in [('Ric','P',1),('Ric','X',0),('Q','Y',1),('Q','V',0),('C','J',1),('C','H',0)]:
        self.pivot_at(f,k,v,l)
    assert not any(f[k] for k in ['Ric','Q','C'])
    assert self.unlog(f['N'],1)==32*A*self.V[2].derivative(self.idx['W'])/3
    assert not self.unlog(self.U[3],2)
    print('order 3 log identity PASS',flush=True)
    self.rules.insert(0,S*S+self.one/2)
    self.replace(dict(A=n*S,b11=self.zero,b02=b20+(d-7)/12))
    f=self.evaluate(3)
    assert not self.V[2].derivative(self.idx['W'])
    sol=self.pivot_at(f,'M','c30',affect=True)
    assert sol==7*S*(g['c03']-g['c21'])/5+g['c12']-ni*g['j2']/5-d*d/120-d/10+13*self.one/40
    print('c30',sol,flush=True)
    self.replace(dict(c03=g['c21']))
    f=self.evaluate(3)
    sol=self.pivot_at(f,'N','Z')
    self.replace(dict(Z=sol))
    print('Z',sol,flush=True)
    assert not any(f.values())
    print('U3',self.U[3],flush=True)
    return self
 def next(self,i,chosen=None,verbose=True):
    g=self.g
    W=g['W'];X,U,V,P,Y,H,J=[g[k] for k in 'X U V P Y H J'.split()]
    f=self.current(X+P*W,V+Y*W,(H+U*W+J*W**2) if i==4 else (U+J*W),chosen)
    piv=[('Ric','P',1),('Ric','X',0),('Q','Y',1),('Q','V',0)]
    if i==4:piv+=[('C','J',1),('C','U',0)]
    else:piv+=[('C','J',1),('C','U',0)]
    for k,v,r in piv:self.pivot_at(f,k,v,r)
    assert not any(f[k] for k in ['Ric','Q','C'])
    if verbose:
        print('jets',i,[(len(b[i]),len(b[i].derivative(self.idx['R'])),len(b[i].derivative(self.idx['H']))) for b in [self.X,self.V,self.U]],flush=True)
        if i==4:print('U4',self.U[i] if len(self.U[i])<44 else 'big',flush=True)
        for k,h in f.items():
            if h:
                print(i,k,len(h),'deg',[(v,h.degrees()[self.idx[v]]) for v in ['R','H','W']],flush=True)
                for v in ['R','H']:
                    a=h.derivative(self.idx[v])
                    if a:print('D'+v,len(a),a if len(a)<24 else 'big',flush=True)
    return f
 def higher(self,i,chosen=None,verbose=True):
    g=self.g
    W=g['W'];X,U,V=[g[k] for k in 'X U V'.split()]
    deg=i//3
    f0=self.current(X*W**deg,V*W**deg,U*W**deg,chosen)
    cols={k:{nm:h.derivative(self.idx[k]) for nm,h in f0.items()} for k in ['X','V','U']}
    assert all(all(v<=0 or s not in ['X','V','U','H','R'] for s,v in zip(self.names,h.degrees())) for col in cols.values() for h in col.values() if h)
    f=self.plug(f0,dict(X=self.zero,U=self.zero,V=self.zero))
    assert all(not h or h.degrees()[self.idx['W']]<=deg for h in f.values())
    for b in [self.X,self.V,self.U]:b[-1]=self.zero
    for power in range(deg,-1,-1):
        for nm,k,b in [('Ric','X',self.X),('Q','V',self.V),('C','U',self.U)]:
            col=cols[k]
            den=self.unlog(col[nm],power)
            assert den
            val=self.red(-self.unlog(f[nm],power)*self.inv(den))
            b[-1]+=val*W**power
            for r,h in col.items():
                if h:f[r]=self.red(f[r]+val*h)
            if power:cols[k]={r:h.derivative(self.idx['W'])/power for r,h in col.items()}
    assert not any(f[k] for k in ['Ric','Q','C'])
    if verbose:
        print('jets',i,[len(b[i]) for b in [self.X,self.V,self.U]],flush=True)
        for k,h in f.items():
            if h:
                print(i,k,len(h),'deg',[(v,h.degrees()[self.idx[v]]) for v in ['R','H','W']],flush=True)
                for v in ['RR','RH','HH','R','H']:
                    a=h
                    for ch in v:a=a.derivative(self.idx[ch])
                    if a:print('D'+v,len(a),a if len(a)<35 else 'big',flush=True)
    return f
if __name__=='__main__':
 N=int(sys.argv[1]) if len(sys.argv)>1 else 5
 r=PolyLog(3,2,build(bool(int(sys.argv[2])) if len(sys.argv)>2 else False)).basic()
 for i in range(4,N+1):
    if i==4:r.next(i)
    else:r.higher(i)
