"""Verify a simple real zero of the five stage-9 residuals by a rational contraction bound."""
from fractions import Fraction as Q
from math import prod
import sys
from alg_macaulay import read_residuals
polynomials=read_residuals(sys.argv[1],1)
assert len(polynomials)==5
c=list(map(Q,['-108.4240270101665','53.2220184699672','11.03198287829699','3.355987594619102','-1.615667612534587']))
def evaluate(q,x):
    return sum(v*prod(xi**mi for xi,mi in zip(x,m)) for m,v in q.items())
def differentiate(q,j):
    return {m[:j]+(m[j]-1,)+m[j+1:]:v*m[j] for m,v in q.items() if m[j]}
grad=[[differentiate(q,j) for j in range(5)] for q in polynomials]
def inverse_jacobian(c):
    augmented=[[evaluate(a,c) for a in f]+[Q(i==j) for j in range(5)] for i,f in enumerate(grad)]
    for j in range(5):
        i=next(k for k in range(j,5) if augmented[k][j])
        augmented[i],augmented[j]=augmented[j],augmented[i]
        augmented[j]=[v/augmented[j][j] for v in augmented[j]]
        for i in range(5):
            if i!=j:
                augmented[i]=[x-augmented[i][j]*v for x,v in zip(augmented[i],augmented[j])]
    return [row[5:] for row in augmented]
def correction(c,A):
    b=[evaluate(q,c) for q in polynomials]
    return [sum(x*y for x,y in zip(row,b)) for row in A]
delta=correction(c,inverse_jacobian(c))
c=[Q(round((x-y)*10**25),10**25) for x,y in zip(c,delta)]
A=inverse_jacobian(c)
res=max(map(abs,correction(c,A)))
rad=Q(1,10**12)
bound=[abs(x)+rad for x in c]
hess=[sum(evaluate({m:abs(v) for m,v in differentiate(rowj,k).items()},bound)
          for rowj in jq for k in range(5)) for jq in grad]
L=rad*max(sum(abs(x)*y for x,y in zip(row,hess)) for row in A)
print('Displacement < 1e-18:',res < Q(1,10**18))
print('Lipschitz bound < 1/100:',L < Q(1,100))
assert L<1 and res+L*rad<rad
print('The radius-1e-12 cube contracts into itself.')
