"""Compare the frozen angular rows and their derivatives with the actual fixed-valuation referee field."""
import sys
from pathlib import Path
import sympy as sy
from flint import fmpq
sys.path.insert(0,str(Path(__file__).resolve().parent/'review'/'c2'))
from own_conic import build
from own_lib import raw_table
from angular_system import angular,w,a,l,f,j,o,K
from stationary_chart import TOP

def test(N,M,speed,unitpow,profile,reflect=False):
    order=5*unitpow
    r,ch,lam=build(N,M,speed,order,unitpow,2*unitpow,profile,reflect)
    g=r.g;q,P,z,vv=g['q'],g['P'],g['z'],g['w']
    b=ch.row('W31')
    zp=r.part(b.derivative('z'),0)
    inv=r.inv_monomial(zp)
    zz=r.zero
    for i in range(2*unitpow,order+1):zz=r.red(zz-inv*r.part(r.subs(b,{'z':zz}),i))
    assert not r.subs(b,{'z':zz})
    def on(v):return r.subs(v,{'z':zz})
    field={k:on(v) for k,v in ch.field.items() if k!='z'}
    def D(v):return r.red(sum((v.derivative(k)*sc for k,sc in field.items()),r.zero))
    def ordinary(key):
        i0,j0=TOP[key];i0+=int(key not in ('C3','H30','H40'))
        sh=min(N*i-M*x-speed*y for i,x,y,*_ in raw_table(key))+speed*j0-N*i0
        assert sh==0,(key,sh)
        sign=-1 if reflect and key in ('W30','H41') else 1
        return sign*on(ch.row(key))
    rows={'W':(ordinary('W30'),5,4),'B':(r.red(g['d']*ordinary('H41')),6,4),
          'B2':(r.red(g['d']*ordinary('H42')),6,4),
          'Z':(r.red((on(ch.field['z'])-D(zz))*g['id']),3,4)}
    if profile!='omF4':rows['H']=(ordinary('H30'),4,3)
    for key in list(rows):
        v,grade,weight=rows[key]
        rows['D'+key]=(r.red(D(v)-speed*grade*lam*v),grade+1,weight+1)
    if 'DH' in rows:
        v,grade,weight=rows['DH']
        rows['DDH']=(r.red(D(v)-speed*grade*lam*v),grade+1,weight+1)
    # At c=d=V=1 the units removed by reduce_dim equal 1.
    eq=angular('review',5,2)
    oval=4 if profile=='omF4' else 0
    def face(power,value):
        assert power>=0
        return value if power==0 else 0
    x=sy.Symbol('X')
    fs=face(2*(speed-M)-N-unitpow,(4-oval)*x*x) if oval!=4 else 0
    sub={o:oval,K:0,a:face(speed-M-unitpow,x),l:face(speed-N-unitpow,1),
         f:fs,j:face(speed-2*unitpow,1)}
    for key,(v,grade,weight) in rows.items():
        zero={u:r.one for u in ['c','ic','d','id','V','iV']}
        scaled=r.subs(v,{'P':q**unitpow*vv})
        for t in range(weight*unitpow):assert not r.coeff(scaled,'q',t),(key,t)
        val=r.subs(r.coeff(scaled,'q',weight*unitpow),zero)
        act=sy.sympify(str(val).replace('^','**'),locals={'X':x,'w':w,'iX':1/x})
        expect=eq[key].subs(sub)
        assert sy.cancel(act-expect)==0,(N,M,speed,profile,key,sy.factor(act-expect))
    print('verified',N,M,speed,'scale',unitpow,profile,'reflected',reflect,'rows',list(rows),flush=True)
if __name__=='__main__':
    test(1,1,2,1,'fixed')
    test(1,2,3,1,'fixed',True)
    test(2,1,4,2,'omF4')
    test(4,3,6,2,'fixed')
    print('complete',flush=True)
