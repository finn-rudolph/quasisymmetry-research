"""First normal compatibility at a generic finite-t position pole on a threefold."""
from super_faces import polys,NAMES
from position_transverse import pieces
from flint import fmpq_mpoly_ctx
import sympy as sp
K=fmpq_mpoly_ctx.get(('e','n','m','z','A','B'))
e,n,m,zz,A,B=K.gens();one,zero=K.constant(1),K.constant(0)
DEG=14
def red(f):
    return K.from_dict({ex:co for ex,co in f.terms() if ex[0]<=DEG and sum(ex[1:])<=1})
def rev(f):
    lead=f.subs(dict.fromkeys(('e','n','m','z','A','B'),0));assert lead and lead.is_constant()
    p=red(one-f/lead);term=one;total=one
    for _ in range(DEG+2):
        term=red(term*p);total+=term
    assert not red(total*f/lead-one)
    return red(total/lead)
def supports():
    for key,p in polys().items():
        degrees=[]
        for ex,co in p.terms():
            high=sum((i+1)*ex[NAMES.index(k if i==0 else k+str(i))] for i in range(11) for k in 'sy')
            degrees.append((high,int(ex[1])))
        top=max(a for a,b in degrees)
        assert all(a+b<=top for a,b in degrees),key
class Local:
    def __init__(self,j0):
        j=e+j0;den=rev(j*j-2)
        self.r=red((j*j+2)*den);v0=red(2*(j*j+2*j+2)*den)
        u0=red(self.r*v0);z0=red((4*self.r**2+2)*v0-2*self.r*(self.r**2+1))
        self.U=u0+n;self.V=v0+m;self.Z=z0+zz
        dj=red((self.V-self.r*self.U)*rev(self.r.derivative(0)))
        self.field=[dj,zero,red(self.Z-2*self.U*self.V-v0.derivative(0)*dj),zero,
                    red(-self.U*A+2*self.r*B),red((2-self.U)*B)]
        self.field[1]=red(-self.row('C3',2)/4)
        self.field[3]=red(-self.row('L4_W11',3)*rev(8*(one-self.r**2)))
        for k in ('C3','L4_W11'):assert not self.row(k,3).subs({'e':0})
    def E(self,f):
        return red(sum((f.derivative(j)*v for j,v in enumerate(self.field)),zero))
    def row(self,key,mx=6):
        ss=[one];yy=[self.r]
        for j in range(mx):
            ss.append(red(self.E(ss[-1])+(j+1)*self.U*ss[-1]))
            yy.append(red(self.E(yy[-1])+(j+1)*self.U*yy[-1]))
        out=zero
        for depth,b,x,ps,py,co in pieces(key):
            f=co*A**x*B**b
            for j,degree in enumerate(ps):
                if degree:f=red(f*ss[j]**degree)
            for j,degree in enumerate(py):
                if degree:f=red(f*yy[j]**degree)
            out+=f
        return red(out)
def main():
    supports()
    found=False
    for j0 in (1,3,4,5):
        loc=Local(j0);rows=[];labels=[]
        for key in ('H30','W30','W31','H40','H41','H42','H43','H44'):
            p=loc.row(key)
            for j in range(3):
                val=p.subs({'e':0})
                vec=[val.derivative(i) for i in range(1,6)]
                assert val==sum((x*v for x,v in zip(K.gens()[1:],vec)),zero)
                rows.append([sp.Rational(str(v)) for v in vec]);labels.append((key,j))
                p=loc.E(p)
        mm=sp.Matrix(rows);rr,piv=mm.rref(); print('j',j0,'rank',len(piv),'reduced',rr[:len(piv),:].tolist(),flush=True)
        chosen=mm.T.rref()[1];print('independent',[labels[i] for i in chosen],flush=True)
        if len(piv)==5:
            determinant=mm[list(chosen),:].det()
            assert j0==1 and determinant==sp.Rational(16306921761159243628544,27)
            print('det',determinant,flush=True);found=True;break
    assert found
    print('complete')
if __name__=='__main__':main()
