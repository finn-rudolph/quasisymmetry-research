import sys, os
import numpy as np
import sympy as sp
sys.argv = ['x', '6', '0']
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'x7_tangent.py')).read()
src = src.split("S3 = Stage(3, p)")[0]
exec(src)
S, X = seed(6)
res = S.residual(X) % p
bad = np.nonzero(res)[0]
print(len(bad), [S.rows[i] for i in bad[:8]])
R = S.R
chi, u = S.fields(X)
print('lap chi zero:', not np.any(lap(R, chi)))
B = grad(R, chi)
print('B0', [int(b[0]) for b in B], 'u0', [int(c[0]) for c in u])
