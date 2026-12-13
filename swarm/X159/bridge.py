"""Interface for transporting X159's oscillator change with a first pair present."""
import sys
sys.path.insert(0,'swarm/X152')
import full,rates
from transfer import delta

def check():
    r,F=full.build()
    a,b,p,n=r.get('a b P0 n')
    assert 3*delta(r,F['Q'])==2*(a*p+b*n)
    print('first pair correction to 3 Q',3*delta(r,F['Q']))
    for key,f in F.items():
        h=delta(r,f,'c d')
        cross=delta(r,h,'a b')
        assert not cross
        print('raw reduced',key,'second terms',len(h),'mixed count',len(cross),cross if len(cross)<8 else '-',flush=True)
    r,R=rates.build()
    for key,f in [('DA',r.d['A']),('D2W',r.d['W1']),('Q3',R)]:
        h=delta(r,f,'c d')
        cross=delta(r,h,'a b')
        assert not cross
        print('on polar flow',key,'second terms',len(h),'mixed count',len(cross),cross if len(cross)<8 else '-',flush=True)
    p,x,Y,W,G,gi,k,n,L,I,c,d=r.get('p X Y W G Gi k n L I2 c d')
    gain=2*c*(p-x)+d*(-8*Y*L**2+2*x*p*r.h-2*W*L**2+7*n*L**4+2*n-2*I*L**2)
    assert not delta(r,r.d['A'],'c d')
    assert delta(r,r.d['W1'],'c d')==-d*gi/2
    assert not r.red(delta(r,R,'c d')-gain)
    print('second-pair additions to the polar field and Q3 unchanged')
if __name__=='__main__':
    try:check()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

