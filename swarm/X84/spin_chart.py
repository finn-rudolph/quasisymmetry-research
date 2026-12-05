"""Weighted Taylor expansion at a fast surface prime over the (t,x)-projection."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq as Q, fmpq_mpoly_ctx
from super_faces import polys, NAMES
from irregular_jets import G

names=('t','B','x','a','P','U','V','beta',*NAMES[25:])
K=fmpq_mpoly_ctx.get(names)
t,B,x,a,P,U,V,beta=K.gens()[:8]
one,zero=K.constant(1),K.constant(0)
idx=dict(zip(names,K.gens()))
h=idx['hF']
def weight(e):
    return 4*e[1]+e[3]+e[4]+2*e[5]+3*e[6]
def wt(f):
    return min((weight(e) for e,c0 in f.terms()),default=1000)
def layer(f,k):
    return K.from_dict({e:c0 for e,c0 in f.terms() if weight(e)==k})
@lru_cache(None)
def pieces(key):
    pol=polys()
    f=pol['L4_W11']+4*G['y']*pol['C3'] if key=='trace' else pol[key]
    pp=[]
    for ex,co in f.terms():
        term={name:int(n) for name,n in zip(NAMES,ex) if n}
        spows=[int(term.pop('s' if j==0 else 's'+str(j),0)) for j in range(11)]
        ypows=[int(term.pop('y' if j==0 else 'y'+str(j),0)) for j in range(11)]
        i=term.pop('t',0)-sum(ypows)
        k=-sum((j+1)*(q+r) for j,(q,r) in enumerate(zip(spows,ypows)))
        pp.append((k,i,spows,ypows,term,co))
    k0,i0=min((k,i) for k,i,*_ in pp)
    out=[]
    for k,i,ss,ys,term,co in pp:
        b=k-k0;r=i-i0+2*b
        assert min(r,b)>=0,(key,r,b)
        out.append((r,b,ss,ys,term,co))
    return out

class Model:
    def __init__(self,maxwt=6,at_t_zero=False):
        self.maxwt=maxwt
        self.T=zero if at_t_zero else t
        w=B*self.T**2
        tg=2*(a-w*x)
        wh=-tg-P
        self.H=wh
        self.field=[self.T*tg,B*(wh-2*tg),2*beta+w*(h-x*x-beta**2*self.T**2),
                    U+a*wh,wh*P-P**2,V+2*wh*U,3*wh*V]
        # The C3 coefficient of Y2 is -4.
        self.field[4]=self.red(self.field[4]+self.eval('C3')/4)
        # After this pivot the coefficient of S3 is -8(1-t^2*a^2).
        d=self.T**2*a*a
        inv=sum((d**i for i in range(maxwt//2+1)),one*0)
        self.field[6]=self.red(self.field[6]+self.eval('trace')*inv/8)
        assert not self.eval('C3') and not self.eval('trace')
    def red(self,f):
        return K.from_dict({e:co for e,co in f.terms() if weight(e)<=self.maxwt})
    def E(self,f):
        return self.red(sum((f.derivative(i)*v for i,v in enumerate(self.field) if v),zero))
    def jets(self):
        s=[a];y=[one]
        for j in range(6):
            s.append(self.red(self.E(s[-1])-(j+1)*self.H*s[-1]))
            y.append(self.red(self.E(y[-1])+(P-j*self.H)*y[-1]))
        return s,y
    def eval(self,key):
        S,Y=self.jets()
        out=zero
        cv=dict(idx,b=beta)
        for r,b,ss,ys,term,co in pieces(key):
            if 4*b>self.maxwt or r and not self.T:continue
            f=co*self.T**r*B**b
            for name,n in term.items():
                f*=cv[name]**n
            for j,e in enumerate(ss):
                if e:f=self.red(f*S[j]**e)
            for j,e in enumerate(ys):
                if e:f=self.red(f*Y[j]**e)
            out+=f
        return self.red(out)

def main():
    import sys
    m=Model(int(sys.argv[1]) if len(sys.argv)>1 else 7, 'zero' in sys.argv)
    print('field',[(wt(z),str(layer(z,wt(z)))) for z in m.field],flush=True)
    for k in ('H30','W30','H31','W31','H40','H41','H42','H43','H44'):
        f=m.eval(k)
        for j in range(4):
            n=wt(f)
            print(k,j,'layer',n,layer(f,n),flush=True)
            f=m.E(f)
    print('complete')
if __name__=='__main__':main()
