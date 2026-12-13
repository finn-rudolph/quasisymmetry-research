from vel import Vel,group
from zero_norm import coeff,sy,J
class X(Vel):
    def __init__(self,mode=1):
        super().__init__()
        self.shift(0)
        g=self.g
        e,l,b,s,t,w,ki,ni,k,n,I=[g[j] for j in "e l b s t w ki ni k nu I2".split()]
        self.weights=dict(e=1,l=1,a=1,b=2,s=2)
        self.K0=K0=mode*((-4*l*l*t+4*I*e*l)/3-4*n*ki*ki*e*l)
        K=-2*(b+l*t+s)/3-K0
        H=b+l*t-K-K0
        sub=dict(b=b+s+K0-l*t,s=-b-5*(s+K0)/2)
        assert self.map(K,**sub)==s and self.map(H,**sub)==b
        self.R=self.map(self.R,**sub)
        new=dict(self.field,b=self.D(H),s=self.D(K))
        self.field={j:self.map(y,**sub) for j,y in new.items()}
    def solve(self,N,weights=None):
        wt=self.weights if weights is None else weights
        self.wt=wt
        cut=lambda f:self.cut(f,N,wt)
        z=self.g['a']
        m=cut(self.R)
        f=self.red(z+2*m/45)
        h=self.zero
        for j in range(N):
            h=self.plug(f,'a',h,N,wt)
        self.solution=h
        self.field={j:self.plug(cut(y),'a',h,N,wt) for j,y in self.field.items()}
        DA=self.field.pop('a')
        self.field={j:self.red(cut(y)) for j,y in self.field.items()}
        self.defect=cut(DA-self.D(h))
        for j,y in self.field.items():
            if j in wt:
                for i in group(self,y,**wt):assert i>=wt[j],(j,i)
    def D0(self,f,N):
        return self.red(self.cut(self.D(f),N,self.wt))
    def pieces(self,f):
        return group(self,f,**self.wt)
def envx():
    E,L,H,K,W,T,U,V,k,n,B,I=sy.symbols("E L H K W T U V k n B I")
    return dict(e=E,l=L,b=H,s=K,t=T,w=W,k=k,ki=1/k,nu=n,ni=1/n,b11=B,I2=I,pp=2-U+2*sy.Symbol("b02")-4*sy.Symbol("b20"), c21=(V-(12*sy.Symbol("b02")-12*sy.Symbol("b20")+2-U)*B)/4+sy.Symbol("c03"))
def dataset(N=4,mode=1):
    q=X(mode)
    q.solve(N)
    for key,y in zip(['a','H','K','f'],[q.solution,q.field['b'],q.field['s'],q.defect]):
        for j,h in sorted(q.pieces(y).items()):
            if j>3 and key!='f':continue
            p=sy.factor(coeff(q,h,envx()))
            print(key,"power",j,len(h),p if len(str(p))<1100 else str(p)[:400]+" ...",flush=True)
    return q
if __name__=='__main__':
    import sys
    dataset(*map(int,sys.argv[1:]))
