"""Resonances in analytic k² near the stationary family."""
from center import *
class Taylor(Center):
 def start(self):
    self.init()
    g=self.g
    j,x,v,a,b,s,y,z,m,n,ni=[g[k] for k in 'J x v a b s y z m n ni'.split()]
    # x,b are free first-order amplitudes. a,s are second-order amplitudes of a,b. v is v2.
    S=4-z
    U=(1+z)
    K=S*U**2
    def trunc(f):return self.cut(self.red(f),2,dict(y=1))
    def sub(f,vs):
        vals=self.zero
        for mon,h in f.to_dict().items():
            val=self.ctx.constant(h)
            for k,i in zip(self.names,mon):
                if not i:continue
                for _ in range(i):
                    val=trunc(val*vs.get(k,g[k]))
                    if not val:break
                if not val:break
            vals+=val
        return self.red(vals)
    sol={'x':x*K*y,'b':b*K*y,'s':self.zero,'a':self.zero,'v':self.zero,'y':K*y,'z':z,'m':m}
    # apply shift to residual 
    def defect(k,i):
        val=sub(self.ff[k],sol)-trunc(2*(1+sol['z']-sol['x'])*y*sol[k].derivative(self.idx['y']))
        return self.parts(val,dict(y=1)).get(i,self.zero)//(y**i)
    sol['a']=-2*(defect('a',1)//S)*y
    sol['s']=-defect('b',1)*y
    for k in ('m','z'):sol[k]=(defect(k,1)//(2*U))*y+g[k]
    for k in self.vars:
        h=defect(k,1);assert not h,(k,h)
    assert not self.parts(sub(self.R,sol),dict(y=1)).get(1)
    sol['v']+=v*U*y*y
    sol['x']+=(defect('x',2)//(2*U))*y*y
    assert not defect('x',2)
    sol['a']+=a*y*y
    sol['b']+=s*y*y
    sol['s']-=defect('b',2)*y*y
    assert not defect('b',2) and not defect('v',2)
    forms=[defect('a',2),defect('s',2),self.parts(sub(self.R,sol),dict(y=1))[2]//(y*y)]
    self.forms=forms
    for i,f in enumerate(forms):
        print('constraint',i,len(f),flush=True)
        print(' coeffs',[(k,f.derivative(self.idx[k])) for k in 'a s v'.split()],flush=True)
    fa,fs,R=forms
    nf=[]
    for q in [fs,R]:
        U0=fa.derivative(self.idx['a'])
        Q=q.derivative(self.idx['a'])
        h=self.red(U0*q-Q*fa)
        nf.append(h)
        print('rem',len(h),[(k,h.derivative(self.idx[k])) for k in 's v'.split()],flush=True)
        print('gcd',h.gcd(h.derivative(self.idx['v'])),flush=True)
        print('initial',sorted(self.parts(h,dict(z=1,m=1,x=1,b=1,v=2,s=2)).items())[0],flush=True)
    self.nf=nf
if __name__=='__main__':Taylor('u').start()
