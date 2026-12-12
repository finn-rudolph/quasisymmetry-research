"""Exact checks of the rational coefficients in nested.md. From repository root:
swarm/sw run X142 swarm/X142/certify.py
"""
import sys
from fractions import Fraction as Q

def check(yes, what):
    if not yes:
        print("INCOMPLETE:", what)
        sys.exit(3)
    print("ok", what)

f = list(map(Q, [
    "0", "100",
    "-12.0526531804871430377736356084749629017857059808226337549",
    "0.606511224362343059703598634465709900032201054123633230569",
    "-0.0122333171527661614776024329259991642416198582957982798107",
    "0", "0"
]))
for j in range(1,5):
    print("f_%d ="%j, f[j])
check(sum(abs(f[j])*j*2**(j-1) for j in range(2,5)) < 60, "derivative tail < 60 at 2")
def norm(r):
    return sum(abs(f[j])*r**j for j in range(1,5))
check(norm(2) < 260, "norm at 2 < 260")
check(norm(Q(1,100)) < 2 and norm(100)<10**7, "norms at 1/100 and 100 < 2 and 10^7")

# b = exp(f), b' = f' b
b = [Q(1)]
for k in range(1,7):
    b.append(sum(j*f[j]*b[k-j] for j in range(1,k+1))/k)
s0 = sum(f[j]*b[j] for j in range(1,5))
s1, s2 = [sum(f[j]*b[j+k] + f[j+k]*b[j] for j in range(1,5)) for k in (1,2)]
check(Q('0.99e-36') < s0 < Q('1.01e-36'), "0.99e-36 < S0 < 1.01e-36")
check(abs(s1) < Q('1e-45') and abs(s2) < Q('1e-45'), "abs(S1), abs(S2) < 1e-45")
print("all checks passed in Q")
