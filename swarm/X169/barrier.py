"""Exact rational certificate of the quadratic integral inequalities in wide.md.

All 2 by 2 symmetric matrices are triples (11,12,22). The six entries
on a single line are (K,M). No floating-point input or solver required.
Run with SW_MEM_GB=1 swarm/sw run X169 swarm/X169/barrier.py
"""
from fractions import Fraction as F
from itertools import product

BARRIERS = [None, """
-.3026429204 -.2699311583 -.1745559691 0 1.9115969239 .8727548455
-.4307297367  .4739050919  .2527673837 0 -.5384146712 -.1612739483
""", """
-.0733631629 -.0943827273 -.0631396388 0 1.4418061036 .7576412143
-.1004357094  .0791357735  .0155856917 0 -.4017436728 -.0364866016
""", """
-.1215776356 -.0022226331 -.0085470132   .4971527297  .0665317547  .1570337417
-.1217789279 -.0022589441 -.0085639027   .5009488299  .0672522816  .1571704395
 .5611224600  .1594960835  .0300121595 -12.3041400516 -2.9431281578 -.5548480195
-.1260188304  .0172563827  .0005444030  1.4672221489 -.0826977570  .0402219586
 .0432538180  .0511553239  .0072409662 -1.8525219360 -.7435660677 -.0895227026
-.0495465333  .0306465963  .0029551609 0 -.3302393648 -.0029068935
-.0500725510  .0338562534  .0041910075 0 -.3943217570 -.0253864997
"""]

def add(*args):
    return tuple(map(sum, zip(*args, strict=True)))

def mul(c, x):
    return tuple(c*a for a in x)

def diff(u, v):
    return add(u, mul(-1, v))

def positive(x):
    # Strict verification with an extra rational margin
    a,b,c=x
    a-=F(9,1000000)
    c-=F(9,1000000)
    if min(a,c,a*c-b*b)<=0:
        raise ValueError(x)

def verify(p):
    C=p*(p+2)
    B=C*C-4*p*p
    gamma=F(63,100)
    lc=F([0,340,508,606][p],1000)
    if p*p-C*lc+lc*lc/4<=0:
        raise ValueError('critical barrier')
    z0=F(1,C+2*p)
    zl=F([0,239730762,90822057,50384716][p],10**9)
    zr=F([0,834269238,229386277,105012109][p],10**9)
    f=lambda z:1-(2*C-gamma)*z+B*z*z
    if not (z0<zl<zr and f(zl)<0 and f(zr)<0):
        raise ValueError('root bounds')
    def R(U,ll,z,DU=(0,)*6):
        # Integrand minus exact derivative of the test form, divided by rho*E*exp(-2x).
        # z=None specifies the coefficient of z at infinity.
        K,M=U[:3],U[3:]
        def D(V):
            a,b,c=V
            return (-2*p*a+2*(C-p)*b,
                    -ll*(a+b)+(C-p)*c, -2*ll*b+2*(p-ll)*c)
        A=add(mul(C-2,K),D(K),M,DU[:3])
        G=add(mul(-B,K),mul(ll-C-2,M),D(M),DU[3:])
        if z is None:
            return mul(-1,G)
        Q=[None,(F(12,5),9*ll/10,0),
           mul(F(1,120),(93,(53*ll+12)/2,2*ll)),
           mul(F(1,189),(88,(39*ll+16)/2,2*ll))][p]
        return diff(Q,add(A,mul(z,G)))
    U=[tuple(map(F,line.split())) for line in BARRIERS[p].strip().splitlines()]
    if not all(len(u)==6 for u in U) or len(U)!=(7 if p==3 else 2):
        raise ValueError('matrix count')
    left=(z0,zl)
    for ll,z in product((F(0),gamma),left):
        positive(R(U[0],ll,z))
    print('p',p,'past OK')
    if p==3:
        for z in left:
            jump=diff(U[0],U[1])
            positive(add(jump[:3],mul(z,jump[3:])))
        # Degree-4 Bernstein polynomials on the final left interval of length 2.
        P=U[1:6]
        for i,Ui in enumerate(P):
            Di=mul(F(1,2),add(mul(4-i,diff(P[min(i+1,4)],Ui)),
                              mul(i,diff(Ui,P[max(i-1,0)]))))
            for ll,z in product((lc,gamma),left):
                positive(R(Ui,ll,z,Di))
        print('p',p,'jump and last interval OK')
    for ll,z in product((lc,gamma),(zr,None)):
        positive(R(U[-1],ll,z))
    gap=U[-2][0]-U[-1][0]
    if U[-2][3]!=0 or U[-1][3]!=0 or gap<=0:
        raise ValueError('endpoint sign')
    print('p',p,'right OK, strictly positive gap',gap)

if __name__=='__main__':
    for p in [1,2,3]:
        verify(p)
    print('all quadratic form tests passed')
