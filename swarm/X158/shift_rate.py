"""Clock pole with exceptional constant shifted residue, first oscillator active."""
from first import build as rates
from signed import signed,normal
from flint import fmpq


def check():
    s,ff=signed()
    F=normal(s,ff)
    m,H,L,W,A,D,R,h=s.get('v U G V A D Z m')
    zeros={'P'+str(i):s.z for i in range(1,7)}
    env=dict(V=s.z,D=s.z,Z=s.z)
    for k in 'CMN':
        z=s.sub(F[k],**env)
        print(k,'only A',s.sub(z,G=-s.one,A=4*m,U=s.z,**zeros).factor())
        for r in [2,-1,-2]:
            print(k,r,'constant',s.sub(z,v=s.one*r,**zeros))
            der=s.diff(z,'v')+sum((-h)**i*s.diff(z,'P'+str(i)) for i in range(1,6))
            print(k,r,'indicial',s.sub(der,v=s.one*r,**zeros).factor())
    def change(nm,m,l,w,d,H=0):
        return s.sub(F[nm],v=m*s.one,G=l*s.one,U=H*s.one,V=w*s.one,
                     Z=s.z,D=d*s.one,A=s.z,**zeros)
    assert not change('C',-1,1,3,-20)
    assert change('M',-1,1,3,-20)==-112*s.one
    assert change('M',-2,1,4,0)==-576*s.one
    assert not change('C',fmpq(-2,3),0,0,fmpq(8,27),1)
    assert change('N',fmpq(2,3),1,fmpq(4,3),0)==-4096*s.one/243
    print('Euler ties at -1,-2,-2/3,2/3 checked')
    print('done')


if __name__=='__main__':check()
