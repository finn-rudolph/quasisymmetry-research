"""Type (iii) in the M4 chart: the E1 of cell (1,1,1,1) (hF = 1) split into C = D (w < 1) and C != D (w = 1);
compare with the pole table (L = -2X; 5247 L^4 + 2152 L^2 - 80; 14476 L^2 + 3711, 14476 Z^2 + 119795, Z = 2(C - D))."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from qslib import singular as sg
E1 = ("L+C+D,2*X-C-D,64*C^2*D-64*C*D^2-29*C+29*D,231616*C^3-231616*D^3+164327*C-164327*D,"
      "441923328*D^4-146667213*C^2-175135486*C*D+367115211*D^2-421120,1343232*C*D^3+162855*C^2+420670*C*D-445797*D^2-1280")
s = [sg.ring(0, ['X', 'L', 'C', 'D', 'Z', 'w'], 'dp'), 'LIB "elim.lib";',
     'ideal I = %s;' % E1,
     'ideal I1 = std(I + ideal(C - D));', 'def S2 = sat(I + ideal(Z - 2*C + 2*D), C - D); ideal I2 = std(S2);',
     sg.emit('w_lt_1_L', 'eliminate(I1, X*C*D*Z)'), sg.emit('w_lt_1_X', 'eliminate(I1, L*C*D*Z)'),
     sg.emit('w_eq_1_L', 'eliminate(I2, X*C*D*Z)'), sg.emit('w_eq_1_Z', 'eliminate(I2, X*L*C*D)'),
     sg.emit('contained1', 'reduce(5247*L^4+2152*L^2-80, I1)'),
     sg.emit('contained2', 'reduce(14476*L^2+3711, I2)'), sg.emit('contained3', 'reduce(14476*Z^2+119795, I2)')]
r = sg.run('\n'.join(s), timeout=300)
assert r.ok, r.reason
for k, v in r.values.items():
    print(k, ':', v.strip())
