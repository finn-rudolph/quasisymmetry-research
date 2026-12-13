"""Exact comparison at e=d=0, and recentered R21 including a free pure cubic."""
from lmom import *
from disk import Disk
if __name__=='__main__':
    rhs=r.sub(D(n*G-C*y)-2*n*y*D(S),
              g=2*E**2-2*I**2*E,lam=2*I,C=2*I-P)
    diff=red(R/8-Xi+rhs)
    print('moment R/8',diff)
    assert not diff
    print('moments S,S prime,R21,R32,R31 passed')
    class Full(Disk):
        def make_H(self):
            super().make_H()
            self.H[3]+=self.g['j']*(self.z-self.s*self.x)**3/6
    a=Full('L',2)
    a.run()
    k,v,d,e,j,s,x,y=a.get('K r d e j s p0 t0')
    z=a.red(a.rows[2,1]-4*a.D(x*x+y*y+k/4)-k*(d-2*e*s+j*s*s)-v*j)
    print('recentered R21',a.rows[2,1])
    assert not z
    print('recentered R21 passed')
