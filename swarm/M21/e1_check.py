"""E1: X3's certified stage-9 centre (float64): residual, Phi_6, strain form (Lemma A) check, base-point data."""
import numpy as np
from lib21 import *

X = load_x3_center()
S9 = Stage(9)
print('nunk', S9.nunk, 'len X', len(X), 'max residual', np.abs(S9.residual(X)).max())
R = S9.R
chi, u = S9.fields(X)
Phi, uF, F, B = phi_series(R, chi, u)
for d in range(0, 7):
    print('deg', d, 'max |Phi_d|', np.abs(deg_part(R, Phi, d)).max(), ' max |[u.gradF]_{d+2}|', np.abs(deg_part(R, uF, d + 2)).max())
Xi = strain_form(R, chi, u)
for d in range(0, 7):
    print('deg', d, 'max |Xi_d|', np.abs(deg_part(R, Xi, d)).max(), 'max |Phi_d - Xi_d|', np.abs(deg_part(R, Phi, d) - deg_part(R, Xi, d)).max())
print('B0', [B[k][0] for k in range(3)], 'u0', [u[k][0] for k in range(3)])
Sm, Am = strain(R, u)
print('S(0):'); print(np.array([[Sm[i][j][0] for j in range(3)] for i in range(3)]))
h = hess(R, chi)
print('H:'); print(np.array([[h[i][j][0] for j in range(3)] for i in range(3)]))
