"""Rational inclusion tests for directed endpoint arithmetic, all sign cases."""
import random
from fractions import Fraction
from decimal import Decimal
from directed_interval import DI
rng=random.Random(7);DI.precision(40)
for trial in range(1000):
    aa=sorted(rng.randint(-10000,10000) for _ in range(2));bb=sorted(rng.randint(-10000,10000) for _ in range(2))
    a=[Fraction(v,1000) for v in aa];b=[Fraction(v,1000) for v in bb]
    A=DI([str(Decimal(v)/1000) for v in aa]);B=DI([str(Decimal(v)/1000) for v in bb])
    tests=[(A+B,[a[0]+b[0],a[1]+b[1]]),(A-B,[a[0]-b[1],a[1]-b[0]]),(A*B,[u*v for u in a for v in b])]
    if not b[0]<=0<=b[1]:tests.append((A/B,[u/v for u in a for v in b]))
    for X,truth in tests:
        assert Fraction(X.lo)<=min(truth) and Fraction(X.hi)>=max(truth),(trial,X,truth)
print('PASS: 1000 exact-rational sign/inclusion tests')
