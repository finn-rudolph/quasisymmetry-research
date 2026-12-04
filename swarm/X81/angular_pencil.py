"""Free axis-strain angle and all lower magnetic data in the angular and rotational Jordan equations."""
import argparse
from fractions import Fraction as Q
from math import comb
from time import monotonic
from real_exponent import Poly
from real_exponent import Poly,mon,setup,poisson,power,compose,inverse_radius,integrate,aux
from pure_resultant import norm

class Rat:
    raw=None
    one=None
    def __init__(self,n,d=None,cancel=False):
        d=self.one if d is None else d
        if cancel and n and d!=self.one:
            a=n.gcd(d)
            if not a.is_constant():n=n//a;d=d//a
        self.n=n
        self.d=d if n else self.one
    @classmethod
    def cast(cls,z):return z if isinstance(z,cls) else cls(cls.raw(z))
    def __bool__(self):return bool(self.n)
    def __add__(self,v):
        v=self.cast(v)
        if not self:return v
        if not v:return self
        if self.d==v.d:return Rat(self.n+v.n,self.d)
        if self.d==self.one:return Rat(self.n*v.d+v.n,v.d)
        if v.d==self.one:return Rat(self.n+v.n*self.d,self.d)
        a=self.d.gcd(v.d)
        b=self.d//a;c=v.d//a
        return Rat(self.n*c+v.n*b,self.d*c)
    __radd__=__add__
    def __neg__(self):return Rat(-self.n,self.d)
    def __sub__(self,v):return self+(-self.cast(v))
    def __rsub__(self,v):return (-self)+v
    def __mul__(self,v):
        v=self.cast(v)
        return Rat(self.n*v.n,self.d*v.d)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=self.cast(v)
        assert v
        if v.n.is_constant():return Rat((self.n*v.d)/v.n.leading_coefficient(),self.d)
        b=v.n.leading_coefficient()
        return Rat(self.n*v.d/b,self.d*v.n/b,True)
    def __rtruediv__(self,v):return self.cast(v)/self
    def reduce(self):return Rat(self.n,self.d,True)

def simplify(F):return Poly((k,v.reduce()) for k,v in F.items() if v)

def frame(m,ell,b,w,L):
    Poly.degree=m;j=m-2
    w2=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    src=-power(w2,j//2)
    if m%2:src*=mon(2,1)
    harm=[Poly({(m-i,i):Rat.cast((-1)**(i//2)*comb(m,i)) for i in range(k,m+1,2)}) for k in (0,1)]
    tops=harm+[Poly(),poisson(m,src)]
    def act(f):return (f.dx().dx()-f.dy().dy()+f.dx().dy()*(2*w))*2
    col=[act(f) for f in tops]
    col[2]=mon((m-1)*(L+m*b),j)+mon((m-1)*j,j-1,1)
    n=j+1
    rows=[[f.get((j-i,i),Rat.cast(0)) for f in col]+[Rat.cast(int(i==k)) for k in range(n)] for i in range(n)]
    piv=[]
    for k in range(4):
        i=len(piv);z=next((v for v in range(i,n) if rows[v][k]),None)
        if z is None:continue
        rows[i],rows[z]=rows[z],rows[i]
        den=rows[i][k];rows[i]=[(v/den).reduce() for v in rows[i]]
        for t in range(n):
            if t!=i and rows[t][k]:
                c=rows[t][k];rows[t]=[(a-c*v).reduce() for a,v in zip(rows[t],rows[i])]
        piv.append(k)
    return tops,rows,piv

def build(n,p,settings,verify=True,quiet=False):
    geo=['ell','b','g','L','w']
    Poly.scalar=staticmethod(Rat.cast)
    names=['h','v','s']+[k for k in geo if k not in settings]
    raw,gens=setup(names,p);Rat.raw=staticmethod(raw);Rat.one=raw(1);cast=Rat.cast
    vv={k:cast(q) for k,q in zip(names,gens)}
    vv.update((k,cast(z)) for k,z in settings.items())
    ell,b,g,L,w=[vv[k] for k in geo];rho=1+g*L*L
    M=(((L+2*b)*w+ell-1)/rho).reduce()
    A=mon(1/rho)+mon(1,1)+mon((g*L*M).reduce(),0,1)
    Z=mon((2*w-g*L*M).reduce(),1)-mon(1,0,1)
    W=mon(ell/2,2)+mon(b,1,1)+mon(Q(1,2),0,2)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    data={(3,2):vv['h'],(3,3):vv['v'],(4,3):vv['s']}
    units={};out=[]
    for m in range(3,n+1):
        started=monotonic();j=m-2
        top,rows,piv=frame(m,ell,b,w,L)
        free=[i for i in range(4) if i not in piv]
        assert free==[i for i in range(4) if (m,i) in data],(m,free)
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        def closure():
            T,U,N=aux(W,A,Z)
            return simplify((T.dy()-U.dx()+U*Ri*rho-N.dy()*(g*L)+Z.dx()*Ri*L
                             -(Z*L+M)*Ri*Ri*(1+rho)).hom(j))
        T,U,N=aux(W,A,Z)
        A+=simplify(integrate(A*Ri*rho-T*(g*L)+R*N.dx()*g,(Z*L+M)*Ri*(g*L)-U*(g*L)+R*N.dy()*g,m-1))
        Z+=simplify((-A.dx()-N*g).hom(j).int_y())
        q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
        W+=simplify(poisson(m,(Ri*q-compose(S,W)*(1+sq)-compose(V,W)*(R*R-1-sq)).hom(j)))
        F=closure()
        res=[F.get((j-i,i),cast(0)) for i in range(j+1)]
        rhs=[(-sum((v*z for v,z in zip(res,row[4:]) if z),cast(0))).reduce() for row in rows]
        ans=[data.get((m,k),cast(0)) for k in range(4)]
        for i,k in enumerate(piv):
            ans[k]=(rhs[i]-sum((ans[t]*rows[i][t] for t in free if rows[i][t]),cast(0))).reduce()
        for k in (0,1,3):W+=simplify(top[k]*ans[k])
        W=simplify(W);Z+=mon(ans[2],m-1);(V if m%2 else S)[j//2]=ans[3]
        if verify:
            F=closure()
            res=[F.get((j-i,i),cast(0)) for i in range(j+1)]
            for i,row in enumerate(rows):
                left=sum((v*z for v,z in zip(res,row[4:]) if z),cast(0))
                assert not (left if i<len(piv) else left+rhs[i])
        for z in rhs[len(piv):]:
            if z:out.append((m,norm(z.n,p)))
        for row in rows:
            for v in row:
                if not v.d.is_constant():
                    for f,_ in v.d.factor()[1]:units[str(f)]=f
        if not quiet:
            print('m',m,'new',[(len(f),tuple(map(int,f.degrees()))) for j0,f in out if j0==m],
                  'seconds',round(monotonic()-started,2),flush=True)
    return names,out,list(units.values())

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=10);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--fixed',default='ell=3,b=1,g=2,L=0');ap.add_argument('--no-verify',action='store_true')
    a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    Poly.scalar=staticmethod(Rat.cast)
    nm,rows,den=build(a.n,a.prime,fixed,not a.no_verify)
    print('names',nm,'pivot factors',list(map(str,den)),flush=True)
    print('PASS')
