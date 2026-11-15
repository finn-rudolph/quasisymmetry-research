"""Four lowest Phi6 equations on the fixed control, affine in two c4 constants."""
import ast
from decimal import Decimal,getcontext
getcontext().prec=90
lines=open('swarm/X1/runs/phi6_c4_probe.txt').read().splitlines()
b=list(map(Decimal,ast.literal_eval(lines[0][5:])))
cols=[[Decimal(v) for v in row] for row in ast.literal_eval(lines[1][14:])]
a,c=cols
# Fit the two s^1 harmonics (rows 0 and 2), then report the two s^2 equations.
det=a[0]*c[2]-a[2]*c[0]
x=(-b[0]*c[2]+b[2]*c[0])/det
y=(-a[0]*b[2]+a[2]*b[0])/det
res=[b[i]+a[i]*x+c[i]*y for i in range(4)]
print('c4 shifts',x,y)
print('remaining equations',res)
# 3x3 augmented minor, rows 0,1,2. Nonzero excludes any simultaneous affine fit.
minor=(a[0]*(c[1]*b[2]-c[2]*b[1])-c[0]*(a[1]*b[2]-a[2]*b[1])+b[0]*(a[1]*c[2]-a[2]*c[1]))
print('augmented minor',minor)
