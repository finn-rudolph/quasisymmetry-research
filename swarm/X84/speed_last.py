"""Direct actual-field check of the only candidate left by the strict-speed columns."""
import sys
from pathlib import Path
from flint import fmpq as Q
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent/'review'/'c2'))
import own_conic
from own_lib import Chart as Base
oval=Q(521955,110880)
x0=Q(256,9)
hj=Q(2048,2187)*(9513-2304*oval)
# H/j = -16 r + hj j.  For p=3/2, r/j=1/(16(cV)^2).
sigma2=1/hj

class Selected(Base):
    def __init__(self,r,N,M,K,prof):
        prof['omF']=r.ctx.constant(oval)
        prof['lFG']=r.red(-oval*prof['omG']/2)
        super().__init__(r,N,M,K,prof)

class LaneRows(Selected):
    def row(self,key,order=None):
        from stationary_chart import table
        r=self.r;g=r.g
        out=r.zero
        for h,l,a,fac,cf in table('lane',key):
            power=self.N*h+(self.K-self.N)*l+(self.K-self.M)*a
            assert power>=0
            if power>r.order:continue
            v=r.red(cf*g['q']**power*g['X']**a)
            for name,degree in fac:
                if name in self.prof:p=self.prof[name]
                elif name in self.jets:p=self.jets[name]
                elif name[0] in ('s','y'):
                    i=name[1:] or '0'
                    p=self.jets['c'+i]+(1 if name[0]=='s' else -1)*self.jets['d'+i]
                else:raise ValueError(name)
                for _ in range(degree):v=r.red(v*p)
            out+=v
        return r.red(out)

def run(order,profile,reflect,lane=False):
    own_conic.Chart=LaneRows if lane else Selected
    r,ch,lam=own_conic.build(2,1,3,order,1,2,profile,reflect)
    g=r.g;q,P,z,X,V,sg=[g[n] for n in ('q','P','z','X','V','S1')]
    print('o, (cV)^2',oval,sigma2,flush=True)
    idx=r.names.index('S1');old=r.red
    def red(y,order=None):
        p=old(y,order)
        if not p or p.degrees()[idx]<2:return p
        data={}
        for ex,cf in p.terms():
            m=list(ex);v=m[idx]//2;m[idx]%=2;k=tuple(m)
            data[k]=data.get(k,Q(0))+cf*sigma2**v
        return r.ctx.from_dict(data)
    r.red=red
    def coeff(y,n):return r.coeff(y,'q',n)
    def inverse(y):
        y0=coeff(y,0);iv=r.inv_monomial(y0)
        h=r.red((y-y0)*iv);v=t=r.one
        for _ in range(order):
            t=r.red(-t*h)
            if not t:break
            v+=t
        return r.red(v*iv)
    # Ensure negative powers of the unramified square root are reduced too.
    oldred=r.red
    def use_s(y):
        return oldred(r.subs(y,{'iS1':r.red(sg/sigma2)}))
    def replace(y,key,val):
        return use_s(r.subs(y,{key:val,'i'+key:inverse(val)}))
    W31=ch.row('W31')
    idxz=r.part(W31.derivative('z'),0);z0=r.zero
    for k in range(2,order+1):
        z0=r.red(z0-r.inv_monomial(idxz)*r.part(r.subs(W31,{'z':z0}),k))
    assert not r.subs(W31,{'z':z0})
    W=r.subs(ch.row('W30'),{'z':z0})
    if reflect:W=-W
    pp=q/16
    op,pt=r.low(r.subs(W.derivative('P'),{'P':pp}));assert op==3
    inv=r.inv_monomial(coeff(pt,op))
    for k in range(op+1,order+1):pp=r.red(pp-inv*coeff(r.subs(W,{'P':pp}),k)*q**(k-op))
    assert not r.subs(W,{'P':pp})
    zn=r.subs(z0,{'P':pp});norm={'P':pp,'z':zn}
    def on(y):return r.subs(y,norm)
    rows={k:on(ch.row(k)) for k in ['H30','H41']}
    if reflect:
        rows['H41']=-rows['H41']
    hx=rows['H41']
    Xn=r.red(x0*g['c']*V)
    # Ordinary Laurent derivative in an independent unit with its inverse.
    def diff(y,key):return r.red(y.derivative(key)-g['i'+key]**2*y.derivative('i'+key))
    ox,px=r.low(replace(diff(hx,'X'),'X',Xn));assert ox==6
    inv=r.inv_monomial(coeff(px,ox))
    for k in range(ox+1,ox+3):
        r.order=k
        Xn=r.red(Xn-inv*coeff(replace(hx,'X',Xn),k)*q**(k-ox))
    assert not replace(hx,'X',Xn)
    r.order=7
    rows={k:replace(v,'X',Xn) for k,v in rows.items()}
    Vn=r.red(sg*g['ic'])
    H=rows['H30'];print('radial coefficient',coeff(H,5).factor(),flush=True)
    assert not coeff(replace(H,'V',Vn),5),(coeff(replace(H,'V',Vn),5),sigma2)
    ov,pv=r.low(replace(diff(H,'V'),'V',Vn));assert ov==5
    inv=use_s(r.inv_monomial(coeff(pv,ov)))
    # One degree is lost here through X before V is solved, so use only order-1.
    for k in range(ov+1,ov+3):
        r.order=k
        Vn=use_s(Vn-inv*coeff(replace(H,'V',Vn),k)*q**(k-ov))
    r.order=2
    Xn=replace(Xn,'V',Vn)
    def both(y):return replace(replace(y,'X',Xn),'V',Vn)
    pp,zn=both(pp),both(zn)
    field={k:both(on(v)) for k,v in ch.field.items() if k not in ('z','P','X','iX','V','iV')}
    # The selected root of (cV)^2=sigma2 is a complex scalar.
    def D(y):return use_s(sum((y.derivative(k)*v for k,v in field.items()),r.zero))
    ff={'TP':use_s(D(pp)-both(on(ch.field['P']))),'TZ':use_s(D(zn)-both(on(ch.field['z']))),
        'TX':use_s(D(Xn)-both(on(ch.field['X']))),'TV':use_s(D(Vn)-both(on(ch.field['V'])))}
    for k,v in rows.items():
        if k not in ('H41','H30'):ff[k]=replace(v,'V',Vn)
    ans={}
    for k,v in ff.items():
        ww,y=r.low(v)
        pr=2
        if ww is not None and ww<=pr:
            p=coeff(y,ww);ans[k]=(ww,p)
            print(k,'order',ww,'determined to',pr,'terms',len(p),'factor',p.factor() if len(p)<25 else 'large',flush=True)
        else:print(k,'no obstruction through',pr,flush=True)
    print('complete',flush=True)
    return r,ans
if __name__=='__main__':
    run(min(8,int(sys.argv[1])),sys.argv[2],'reflect' in sys.argv[3:],'lane' in sys.argv[3:])
