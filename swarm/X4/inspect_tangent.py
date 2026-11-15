"""Inspect z-degrees of the physical tangent; small exact rational reconstruction is heuristic."""
import sys,math
import numpy as np
from fractions import Fraction
from mhs_tangent import OUT,P,monos,rank,rref

M=int(sys.argv[1]);L=5
d=np.load(OUT/f'mhs_kernel_M{M}_p{P}.npz')
T=d['Tb'];bl=monos(L)
print('prime',P,'M',M,'B low dimension',rank(T))
for q in range(1,5):
    rows=[c*len(bl)+i for c in range(3) for i,m in enumerate(bl) if m[2]>=q]
    print('rank coefficients z-degree >=',q,rank(T[rows]) if rows else 0)

def rational(x):
    x=int(x)%P
    if x==0:return '0'
    bound=math.isqrt(P//2)
    r0,r1=P,x;s0,s1=0,1
    while abs(r1)>bound:
        a=r0//r1
        r0,r1=r1,r0-a*r1
        s0,s1=s1,s0-a*s1
    if s1 and abs(s1)<=bound and math.gcd(r1,s1)==1:
        return str(Fraction(r1,s1))
    return 'mod:'+str(x)

order=[c*len(bl)+i for i,m in enumerate(bl) for c in range(3)]
rr,piv,R=rref(T[order].T.copy())
print('heuristic rational reconstruction of a B tangent basis, degree <=1:')
for i in range(rr):
    print(i,[rational(x) for x in R[i,:12]])
