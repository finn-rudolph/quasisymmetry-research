"""Referee calculation for X313. Run via reproduce.sh.
Independent companion 19 in scaled Frenet coordinates, retaining the fifth solve.
No lane or earlier engine imports. Compare the *inputs* to the serialized identities.
"""
from flint import fmpq as Q, fmpq_mpoly_ctx
from math import comb
from itertools import product
from pathlib import Path
import json, sys, traceback

names = 'b K Ki A Ai om omi u v I2 I4 I6 pp pp2 j2 j4 U V a2 b2 a4 b4'.split()
strength = {m:[f'{letter}{m-i}{i}' for i in range(m+1)]
            for m,letter in enumerate('bceg',2)}
names += sum(strength.values(),[])
ctx = fmpq_mpoly_ctx.get(names)
var = dict(zip(names,ctx.gens()))
b,K,Ki,A,Ai,w,wi,u,v,I,I4,I6,p,p2,j,j4,U,V = ctx.gens()[:18]
zero,one=ctx.constant(0),ctx.constant(1)
q = u*u+v*v
rels = (b*b+K*K-2*K*A+1, K*Ki-1, A*Ai-1,w*wi-1)
def normal(f):
    for h in rels:
        f=f%h
    return f
def D(f):
    return normal(2*w*((A-K)*f.derivative(0)+b*(f.derivative(1)-Ki**2*f.derivative(2))))
def R(f):
    return u*f.derivative(8)-v*f.derivative(7)
def coeff(f,**at):
    idx={names.index(x):e for x,e in at.items()}
    return ctx.from_dict({tuple(k if i not in idx else 0 for i,k in enumerate(m)):t
                          for m,t in f.to_dict().items() if all(m[i]==e for i,e in idx.items())})
def laur(f,k,e=0):
    return coeff(f,b=e,K=max(k,0),Ki=max(-k,0))
def subst(f,replace):
    return normal(f.compose(*(replace.get(n,var[n]) for n in names))) if f else zero
def pair(left,right):
    return normal(sum((x*y*z for x,y,z in zip(left,right,(Ki,K,one))),zero))
def parts(t,i):
    return [z.derivative(i) for z in t]
def mul(f,g,m):
    return normal(sum((f[i]*g[m-i] for i in f if m-i in g),zero))
def series(f,g):
    return {i:mul(f,g,i) for i in range(6)}

class Frenet:
    def __init__(self,a):
        self.a=a
        self.n=a*w
        self.tau=I+(1-a)*A*w-w*Ki
        self.sig=b*Ki
        self.P=w*self.sig
        assert normal(2*self.tau+K*D(self.sig)+self.n*(Ki+K*(1+self.sig**2))-2*I)==0
        self.shape={1:(u,v+self.sig*u,zero)}
        self.rows={}
        self.values={'c03':zero}
        if a==Q(4,3):
            self.values.update(j2=zero,j4=zero)
        self.sources()

    def sources(self):
        h={1:u}
        for m,ns in strength.items():
            h[m]=sum((var[z]*u**(m-i)*v**i for i,z in enumerate(ns)),zero)
        # Truncated binomial of (1+h)^(-2) as in 19.
        inv={0:one}
        power={0:one}
        for a in range(1,6):
            power=series(power,h)
            for i in range(a,6):
                inv[i]=inv.get(i,zero)+(-1)**a*(a+1)*power[i]
        H={0:one,2:-p*q/2}
        def mean(z,d):
            weights={2:(1,0,1),4:(3,0,1,0,3)}[d]
            return sum((c*coeff(z,u=d-i,v=i) for i,c in enumerate(weights)),zero)/(2 if d==2 else 8)
        mu2=mean(mul(inv,H,2),2)
        H[4]=q*q*(2*j*I-p*mu2-p2)/4
        S=series(inv,H)
        mu4=mean(S[4],4)
        J={0:I,2:q*I4,4:q*q*I6}
        rate={0:self.n,2:j*q,4:j4*q*q}
        G={i:z-q*mul(rate,J,i-2) for i,z in H.items()}
        obs=series({0:p,2:p2*q},{1:S[1],2:S[2]-mu2*q,3:S[3],4:S[4]-mu4*q*q})
        r1,r2,r3,r4=[R(obs[i]) for i in range(1,5)]
        part={1:-r1,2:-r2/4,3:-(10*r3+R(R(r3)))/9,4:-(20*r4+R(R(r4)))/64}
        for i,z in part.items(): assert R(z)==obs[i],(i,R(z)-obs[i])
        beta=series({0:wi/self.a,2:-j*q*(wi/self.a)**2},part)
        waves={1:[(2,2,1)],2:[(3,1,1)],Q(4,3):[(3,3,2)]}[self.a]
        if self.a in (1,2):
            waves += [(4,2,self.a),(4,4,2*self.a)]
        for d,m,z in waves:
            c,s=(U,V) if d<4 else (var[f'a{m}'],var[f'b{m}'])
            # Real part of (c+i s) Z^z (u-i v)^m
            wave=zero
            for i,t in product(range(z+1),range(m+1)):
                wave+=comb(z,i)*comb(m,t)*(c,s,-c,-s)[(i+t)%4]*(K-A)**(z-i)*b**i*u**(m-t)*v**t
            wave=normal(wave*q**((d-m)//2))
            assert not normal(D(wave)+self.n*R(wave))
            beta[d]+=wave
        self.S,self.sg,self.sj,self.sb,self.rate=[
            {m:subst(f,self.values) for m,f in tab.items()}
            for tab in (S,series(S,G),series(S,J),series(S,beta),rate)]

    def velocities(self):
        # (x/k) N + (k y) L + t T
        F={0:(zero,zero,one)}
        W=F.copy()
        for m,(x,y,t) in self.shape.items():
            F[m]=tuple(map(normal,(D(x)-self.P*x+K*(t-self.tau*y),
                                   D(y)+self.P*y+self.tau*Ki*x,D(t)-x)))
            W[m]=tuple(normal(f+sum((self.rate[d]*R(self.shape[m-d][i])
                      for d in self.rate if m-d in self.shape),zero)) for i,f in enumerate(F[m]))
        return F,W

    def residual(self,m,kind):
        F,W=self.velocities()
        sh=self.shape
        if kind=='long':
            return normal(sum((pair(W[i],F[m-i]) for i in range(m+1)),zero)-self.sg[m])
        if kind=='jac':
            out=-self.S[m-1]
            for i,h in product(sh,repeat=2):
                if m+1-i-h not in F: continue
                x,y,t=parts(sh[i],7)
                X,Y,T=parts(sh[h],8)
                a,c,d=F[m+1-i-h]
                out+=a*(y*T-t*Y)+c*(t*X-x*T)+d*(x*Y-y*X)
            return normal(out)
        d=m-1 if kind=='euler' else m
        pu=-u*self.sb[d-1]+v*self.sj[d-1]
        pv=-v*self.sb[d-1]-u*self.sj[d-1]
        for i in sh:
            if d+1-i not in W: continue
            pu+=pair(W[d+1-i],parts(sh[i],7))
            pv+=pair(W[d+1-i],parts(sh[i],8))
        if kind=='euler': return normal(u*pu+v*pv)
        assert kind=='curl'
        return normal(pv.derivative(7)-pu.derivative(8))/(m+1)

    def solve(self,m):
        self.shape[m]=(zero,zero,zero)
        t=-self.residual(m,'euler')/m
        self.shape[m]=(zero,zero,t)
        x=self.residual(m,'long')/2
        self.shape[m]=(x,zero,t)
        y=-self.residual(m,'jac').integral(8)
        self.shape[m]=(x,y,t)
        def slot(f,i):return coeff(f,u=m-1-i,v=i)
        c=self.residual(m,'curl')
        y+=normal(slot(c,1)*Ki*wi*(m+1)/(m*(m-1)*self.a))*u**m
        self.shape[m]=(x,y,t)
        c=self.residual(m,'curl')
        assert not slot(c,1)
        self.rows[f'Q{m}']=(m-1)*self.n*slot(c,0)
        for i in range(2,m):self.rows[f'C{m}{i}']=slot(c,i)
        assert all(not self.residual(m,t) for t in ('euler','long','jac'))

    def pivots(self,seq):
        for row,k,e,key in seq:
            f=laur(normal(self.rows[row]),k,e)
            slope=f.derivative(names.index(key))
            # Rational times A^p omega^q is a unit.
            (mono,scalar),=slope.to_dict().items()
            assert scalar and sum(mono)==sum(mono[3:7])
            inv=A**mono[4]*Ai**mono[3]*wi**mono[5]*w**mono[6]/scalar
            assert normal(inv*slope)==1
            value=normal((var[key]*slope-f)*inv)
            assert not value.derivative(names.index(key)) and not subst(f,{key:value})
            self.values[key]=value
            for tab in (self.rows,self.values):
                for name,r in tab.items():
                    if r.derivative(names.index(key)):tab[name]=subst(r,{key:value})
        self.shape={m:tuple(subst(z,self.values) for z in vec) for m,vec in self.shape.items()}
        self.sources()
        print('  unit pivots',*(t[3] for t in seq))

    def remove(self,m):
        x,y,t=self.shape[m]
        z=normal(y-self.sig*x)
        res=laur(coeff(z,u=m,v=0),-1,1)
        assert res
        assert all(not f.derivative(2) for f in (x,t,z-res*b*Ki*u**m))
        # Check the ACTUAL next row before replacing the shape.
        self.solve(m+1)
        Qnext=normal(self.rows[f'Q{m+1}'])
        neg=Qnext-coeff(Qnext,Ki=0)
        assert neg==normal(m*w*w*res*((m+2-2*(m-2)*A*I**2)*Ki-4*I**2*Ki**2)/(m+2))
        if m==3:
            assert not normal(coeff(res,I2=0)-(A-Ai)*w*w/3-one/2)
        print('  checked original Q',m+1,'principal part, b/K residue length',len(res))
        self.shape.pop(m+1)
        self.shape[m]=(x,y-res*b*Ki*u**m,t)
        return res

    def tests(self):
        Q5,C2,C3=[normal(self.rows[key]) for key in ('Q5','C52','C53')]
        if self.a==2:
            return dict(B=laur(C2,2)-(5*A*A+1)*laur(C2,4))
        return dict(H=laur(Q5,-2),L=normal(laur(Q5,0)+w*(-2*laur(C2,0)+
                     4*A*laur(C2,1)/3+8*(3*A*A+1)*laur(C2,2)/3-4*A*laur(C3,0,1))))

    def raw(self):
        for i in range(2,6):self.solve(i)
        tests=self.tests()
        for z in tests.values():
            assert all(not z.derivative(names.index(k)) for k in
                       strength[5]+'I6 j4 a2 b2 a4 b4'.split())
        print('raw',self.a,[(k,len(z)) for k,z in tests.items()])
        return tests

    def reduced(self):
        self.solve(2)
        self.solve(3)
        common=[('Q2',0,1,'b11'),('C32',0,1,'c21'),('Q2',1,0,'b02')]
        full=self.a==1
        high=self.a==Q(4,3)
        early=[('Q3',-1,0,'b20'),('C32',1,0,'j2')] if full else (
              [('C32',1,0,'b20')] if high else [('C32',1,0,'j2')])
        early += [('Q3',1,0,'c12')]
        if self.a==2: early += [('Q2',-1,0,'b20')]
        early += [('Q2',0,0,'pp')]
        if self.a==2: early += [('Q3',-1,0,'c30')]
        early += [('C32',0,0,'I4')]
        if self.a!=2: early += [('Q3',0,0,'c30')]
        if full:early += [('Q3',0,1,'U')]
        self.pivots(common+early)
        if full:
            assert not self.values['U'] and self.values['j2']==w*(1-2*A*I*I)/4-V
            first=self.remove(3)
        self.solve(4)
        late=[('C43',0,0,'e13'),('C42',0,1,'e31'),('C43',0,1,'e04'),
              ('C42',1,0,'e22'),('Q4',1,0,'e40')]
        if high:
            late=[('C43',2,0,'U'),('C42',2,0,'V')]+late
            late.insert(5,('C42',0,0,'pp2'))
        else:
            late.append(('Q4',0,0,'pp2'))
            if not full:late.append(('C43',1,0,'U'))
        self.pivots(late)
        assert not self.values['U']
        at=lambda key,k:laur(normal(self.rows[key]),k)
        if high:
            assert self.values['V']==4*w**3/243
            g=I-A*w/3
            assert at('Q2',-1)==16*w**2*(9*A*g*g+A*w*w-18*g*w-Q(27,4))/243
            return [at('Q3',-1),at('Q4',-1),at('Q4',0)]
        if full: second=self.remove(4)
        self.solve(5)
        ans=self.tests()
        print('  reduced lengths',[(k,len(z)) for k,z in ans.items()])
        if full:
            assert not ans['H']
            return [first,at('C42',0),second,ans['L']]
        g=I-A*w
        assert ans['B']==-2*w**3*(A*(g*g+13*w*w)-10*g*w-2)/3
        f,c=at('Q4',-1),at('C42',0)
        assert f.derivative(names.index('V'))==-8*w/5 and c.derivative(names.index('V'))==-16*A/15
        return [at('Q3',0),normal(3*w*c-2*A*f),normal(self.values['j2']*coeff(f,V=0))]

def exponents(f):
    for m,c in f.to_dict().items():
        assert sum(m)==sum(m[3:7])+m[9]
        yield (m[3]-m[4],m[5]-m[6],m[9]),c

def remove_units(z,units):
    assert z
    for g in units:
        while not z%g:
            z=z//g
    return z

def multirem(f,prior):
    # grevlex division, one term at a time
    ring=f.context()
    def lead(p):
        key=max(p,key=lambda m:(sum(m),*[-t for t in reversed(m)]))
        return key,p[key]
    pivots=[(lead(g.to_dict()),g) for g in prior]
    out=ring.constant(0)
    while f:
        m,c=lead(f.to_dict())
        for (t,d),g in pivots:
            delta=tuple(x-y for x,y in zip(m,t))
            if min(delta)>=0:
                f-=ring.from_dict({delta:c/d})*g
                break
        else:
            mon=ring.from_dict({m:c})
            out+=mon
            f-=mon
    return out

def full_inputs(fs,branch):
    ring=fmpq_mpoly_ctx.get(('R','v','u'))
    R,vv,uu=ring.gens()
    units=(R,R-1,vv,uu)
    polynomials=[]
    for f in fs:
        z=subst(f,{'V':branch*w*(1-2*A*I*I)/4})
        # Pick an actual Laurent monomial as the unit. Divide by it,
        # solve (2r-s+t,s,-s+2t)=(delta i,delta j,delta l) and clear.
        (i,j,l),_=next(exponents(z))
        terms={}
        for (a,o,h),c in exponents(z):
            s=o-j
            t=(h-l+s)//2
            r=(a-i+s-t)//2
            assert (2*r-s+t,s,2*t-s)==(a-i,o-j,h-l)
            terms[r,s,t]=c
        mins=list(map(min,zip(*terms)))
        z=ring.from_dict({tuple(k-j for k,j in zip(m,mins)):c for m,c in terms.items()})
        polynomials.append(remove_units(multirem(remove_units(z,units),polynomials),units))
    return polynomials

def other_inputs(fs,a):
    ring=fmpq_mpoly_ctx.get(('A','r'))
    x,r=ring.gens()
    N,S=(2,x*(r*r+13)-10*r) if a==2 else (Q(27,4),9*x*r*r+x-18*r)
    out=[]
    for f in fs:
        # Keep (r+(a-1)A)^l factored. Extra powers of A or S are safe.
        amin=min(i for (i,o,l),c in exponents(f))
        degrees={o+l for (i,o,l),c in exponents(f)}
        low,top=min(degrees),max(degrees)
        assert all((d-low)%2==0 for d in degrees)
        z=sum((c*x**(i-amin)*(r+(a-1)*x)**l*N**((o+l-low)//2)*S**((top-o-l)//2)
               for (i,o,l),c in exponents(f)),ring.constant(0))
        out.append(remove_units(z,(x,x-1,x+1,S)))
    return out

def compare(data,key,fs):
    row=data[key]
    ring=fs[0].context()
    assert len(fs)==len(row['inputs'])==len(row['multipliers'])
    assert list(ring.names())==row['variables']
    def parse(tab):return ring.from_dict({tuple(t[:-1]):t[-1] for t in tab})
    result=ring.constant(0)
    for f,ts,hs in zip(fs,row['inputs'],row['multipliers']):
        h=parse(ts)
        scale=h.leading_coefficient()/f.leading_coefficient()
        assert scale and h==f*scale
        result+=f*scale*parse(hs)
    target=parse(row['target'])
    x=ring.gens()[0]
    want={'half':x*x*(x*x-1)**2*(36*x*x+25),'third':x**7*(x*x-1)**2}.get(key,ring.constant(1))
    assert result==target and result.leading_coefficient()>0
    assert result*want.leading_coefficient()==want*result.leading_coefficient()
    print(' ',key,'all inputs and target match',*[len(f) for f in fs])

def main():
    if not __debug__: raise RuntimeError('Assertions required')
    assert all(not D(f) for f in rels)
    data=json.loads(Path(sys.argv[1]).read_bytes())
    for a in (1,2,Q(4,3)):
        print('speed n/omega',a)
        fs=Frenet(a).reduced()
        if a==1:
            for i in [0,1]: compare(data,'full-'+str(i),full_inputs(fs,i))
        else:
            compare(data,'half' if a==2 else 'third',other_inputs(fs,a))
    print('PASS independent Frenet derivation, poles, inputs and identities.')

if __name__=='__main__':
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
