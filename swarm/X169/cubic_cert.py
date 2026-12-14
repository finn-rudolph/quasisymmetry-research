"""Rational certificates for the pressure cubic stress comparison."""
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
# Quadratic tuples are the (11,12,22) matrix entries.
rows="""-0.0383824800 0.0329191464 -0.0282351951
0.0052335331 0.0457907195 -0.0162106826
0.0596030343 0.0614338873 -0.0025234015
0.1282213059 0.0815544765 0.0133268711
0.2066848689 0.1047131579 0.0318371869
0.2818102945 0.1287673103 0.0531194534
0.3473358815 0.1479848630 0.0745803966
0.4153090498 0.1624284055 0.0943929898
0.6314991494 0.2216379589 0.1413119954
0.9418514809 0.3153781188 0.2064245126
1.3904568545 0.4711521275 0.3050701497
2.0079977320 0.7270551437 0.4654827219
2.6912153857 1.0854825436 0.7382383184
3.3128176265 1.4334373969 1.0850876150
4.1373305646 1.7481145558 1.4928725982"""
P=[tuple(map(F,a.split())) for a in rows.splitlines()]
def add(*terms):return tuple(map(sum,zip(*terms,strict=True)))
def scale(c,x):return tuple(c*a for a in x)
def difference(a,b):return add(a,scale(-1,b))
def rate(M,l):
    a,b,c=M
    return -2*a+4*b, -l*(a+b)+2*c, -2*l*b+2*(1-l)*c
def pos(M):
    a,b,c=M
    if min(a,c,a*c-b*b)<=0:raise ValueError(M)
E=tuple(map(F,('2','.7','.6')))
Q=(F(0),F('2.5'),F(1))
R=(F(1),F(0),F(0))
pos(scale(-1,P[0]))
for start,L,lo,m in ((0,F('1.5'),F('.57'),0),(7,F('2.5'),F('.606'),F('-.15'))):
    for i in range(8):
        a=start+i
        d=scale(1/L,add(scale(7-i,difference(P[min(a+1,14)],P[a])),
                        scale(i,difference(P[a],P[max(a-1,0)]))))
        for l,mu in product((lo,F('.63')),(F('-.2'),m)):
            pos(difference(scale(F('.6')+F('.9')*mu,R),add(d,rate(P[a],l),scale(mu,P[a]))))
    print("energy primitive through piece",start//7+1,"OK")
pos(difference(P[-1],scale(F('.9'),E)))
pos(difference(P[-1],add(scale(F('.9'),E),scale(F(5,7),Q))))
pos(difference(scale(F('.85'),E),R))
for l in (F('.57'),F('.63')):
    pos(scale(-1,add(rate(E,l),scale(F('.4'),E))))
print("endpoints and forward energy OK")
# Earlier interval at W1=0: rigorous lower Taylor polynomial
# for exp(.315s)(cos(w s)+.685 sin(w s)/w)
a=F('.315')
b=F('.63')*3-1-a*a
C=[(-b)**(i//2)*(1-a if i%2 else 1)/factorial(i) for i in range(8)]
for i in range(8):
    if sum(C[k]*2**k*F(comb(i,k),comb(7,k)) for k in range(i+1))<=0:raise ValueError('Taylor sign')
I=sum(ck*cl*(2*a)**j/factorial(j)*F(2**(k+l+j+1),k+l+j+1)
      for k,ck in enumerate(C) for l,cl in enumerate(C) for j in range(7))
print("backward .42 integral lower bound",I*F('.42'))
if I*F('.42')<F('1.8'):raise ValueError('integral too small')
print("all tests passed")
# Forward comparison not restricted to the high slope window
P0=tuple(map(F,('1.75','-.25','2.2')))
pos(P0)
pos(add(P0,Q))
for l in (F('.34'),F('.63')):
    pos(difference(scale(F('3.8')-l,P0),add(rate(P0,l),scale(F('4.5'),R))))
print("forward long test passed")
