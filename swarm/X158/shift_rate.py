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
    print('done')


if __name__=='__main__':check()
