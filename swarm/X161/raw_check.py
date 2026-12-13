"""Two separate full-speed contradictions from the raw norm equations."""
import traceback
from complex_disk import Disk
from raw_clock import Clock
from flint import fmpq as Q

def work(c,ans):
    equations={(i,j,k):f for k,v in ans.items() for (i,j),f in v.items()}
    n,h,A,A0,T,b,c12,W,B,d,J,pp2,e31,e13,e22,e04,F=c.get('n h A A0 T b20 c12 W B d J pp2 e31 e13 e22 e04 F')
    def pivot(row,var):
        f=equations[row]
        p=c.diff(f,var)
        assert p
        for iv in [a*b for a in [c.one,T] for b in [c.one,h]]:
            mul=c.red(iv*p)
            if mul.is_constant() and mul:
                v=c.red(c.g[var]-f*iv/mul)
                assert not c.diff(v,var)
                print('solve',row,var,'pivot',p)
                for tag,f0 in equations.items():
                    if c.diff(f0,var):equations[tag]=c.sub(f0,**{var:v})
                assert not equations[row]
                return v
        raise ValueError(p)
    def repl(**kw):
        for row,f in equations.items():equations[row]=c.sub(f,**kw)
    for i in range(c.i+1):
        for j in range(c.j+1):
            if i+j and i!=3:pivot((i,j,'Q2'),'K'+str(i)+(str(j) if c.j else ''))
    f=equations[2,0,'C32']
    print('limiting spin square',c.g0,'C32 at 2',f)
    if c.g0>0:
        assert f==-h/8-B/2
        return
    assert f==(3*d/4-13*c.one/2)*h-B/2
    repl(B=c.zero,d=c.one*26/3)
    if c.j:
        v=pivot((1,2,'C32'),'Y02')
        assert v==-22*T*n*c.g['Y01']**2/25
        pivot((2,1,'C32'),'Y11')
        pivot((2,2,'C32'),'Y12')
        ob=equations[2,2,'Q3']
        print('three fifths obstruction',ob)
        assert ob==-224*n**2*c.g['Y01']**2/625
        assert all(not f for k,f in equations.items() if k!=(2,2,'Q3'))
        return
    y=pivot((3,0,'C32'),'Y1')
    print('Y1',y)
    f=equations[3,0,'Q2']
    print('order three cubic',f)
    assert c.diff(f,'A0')==-Q(2,3)
    assert c.extract(f,'A',3)==Q(5,32) and f.degrees()[c.pos['A']]==3
    assert all(e<=0 or s in 'A A0 h c12 W b20 T'.split() for e,s in zip(f.degrees(),c.names))
    assert equations[3,0,'Q3']==T*h*(18*b+3)
    repl(b20=-c.one/6)
    assert equations[3,0,'C43']==-3*F/5
    repl(F=c.zero)
    get=lambda k:equations[4,0,k]
    expected=(3*J*h**2*e31/5-7*J*h**2*e13/5+22*T*A*W*h/15+2*T*A*h/45+31*A**2/30
              -2*W**2*h**2/3+22*W*h**2/45-88*h**2*c12/15-16*h**2*e22/15
              +8*h**2*e04/5-2*h**2*pp2/15-1196*h**2/135)
    obs=c.red(get('C43')-2*get('Q3')/15+4*n*get('C32')/15)
    print('quadratic',obs)
    print('difference from main comparison',obs-expected)
    assert obs==expected

def verify():
    d=Disk()
    rows=d.compute()
    for g0,i,j,keys in [(Q(1,2),2,0,['Q2','C32']),(-Q(1),2,2,['Q2','C32','Q3']),
                       (-Q(1),4,0,['Q2','C32','Q3','C43'])]:
        print('g=',g0,'p,q=',i,j,flush=True)
        c=Clock(g0,i,j)
        work(c,c.pull(d,rows,keys))
    print('PASS')
if __name__=='__main__':
    try:verify()
    except Exception:traceback.print_exc();raise SystemExit(3)
