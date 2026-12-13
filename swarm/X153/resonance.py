"""Order-two compatibility in y=k^2, near the center on the k=0 boundary."""
from center import *
class Resonance(Center):
 def get(self):
    self.init()
    g=self.g
    j,x,v,a,b,s,y,z,m,n,ni=[g[k] for k in 'J x v a b s y z m n ni'.split()]
    U=1+z
    S=4-z
    K=S*U**2
    fields={**self.ff,'R':self.R}
    parts={k:self.parts(f) for k,f in fields.items()}
    vs=self.vars[:6]
    f1=lambda k:parts[k].get(1,self.zero)
    val1={'x':x*K,'a':self.zero,'b':b*K,'v':self.zero,'s':self.zero,'y':K}
    def first(k):return self.red(self.map(f1(k),**val1)-2*U*val1.get(k,self.zero))
    val1['a']=-2*(first('a')//S)
    val1['s']=-first('b')
    for k in vs+['R']:assert not first(k),(k,first(k))
    m1,z1=[first(k)//(2*U) for k in ('m','z')]
    assert 2*U*m1==first('m') and 2*U*z1==first('z')
    val2=dict(x=self.zero,v=v*U,a=a,b=s,y=self.zero,s=self.zero)
    rest={}
    for k in vs+['R']:
        h=parts[k].get(2,self.zero)
        rest[k]=self.red(self.map(h,**val1)+self.map(f1(k).derivative(self.idx['m']),**val1)*m1+self.map(f1(k).derivative(self.idx['z']),**val1)*z1-2*(z1-val1['x'])*val1.get(k,self.zero))
    def second(k):
        return self.red(self.map(f1(k),**val2)-4*U*val2.get(k,self.zero)+rest[k])
    val2['x']=second('x')//(2*U)
    val2['s']=-second('b')
    for k in ['x','v','b','y']:assert not second(k),(k,second(k))
    self.forms=forms=[second(k) for k in ('a','s','R')]
    self.val1=val1;self.val2=val2
    for i,f in enumerate(forms):
        print('constraint',i,len(f),' coeffs',[(k,f.derivative(self.idx[k])) for k in 'a s v'.split()],flush=True)
    fa,fs,R=forms
    nf=[]
    for q in [fs,R]:
        U0=fa.derivative(self.idx['a'])
        Q=q.derivative(self.idx['a'])
        h=self.red(U0*q-Q*fa)
        nf.append(h)
        print('rem',len(h),[(k,h.derivative(self.idx[k])) for k in 's v'.split()],flush=True)
        if h:
            print('initial',sorted(self.parts(h,dict(z=1,m=1,x=1,b=1,v=2,s=2)).items())[0],flush=True)
    self.nf=nf
if __name__=='__main__':Resonance('u').get()
