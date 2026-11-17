import sys
from f0lib import load, Stair
import sympy as sp
fn = sys.argv[1]
sd, rows, extra = load(fn)
j, h0 = sd['j'], sd['h0']
St = Stair(sd, rows)
print('g series:', [sp.factor(x) for x in extra['g'][:3]])
# generation 0
for key in [('R1_im', -1), ('T11_im', -1), ('T11_re', -1), ('D11_re', -1), ('D11_im', -2)]:
    print(key, ':', St.show(St.row(*key)))
St.solve(St.row('R1_im', -1), 'sig0', 'R1[j-1]')
St.solve(St.row('T11_re', -1), 'nr0', 'T11_re[j-1]')
print('--- generation 1 (after sig0 = nr0 = 0)')
for key in [('R1_im', 0), ('T11_im', 0), ('T11_re', 0), ('D11_re', 0), ('D11_im', -1)]:
    print(key, ':', St.show(St.row(*key)))
St.solve(St.row('R1_im', 0), 'sig1', 'R1[j]')
St.solve(St.row('T11_re', 0), 'nr1', 'T11_re[j]')
print('sig1 =', St.show(St.sub['sig1']), ';  nr1 =', St.show(St.sub['nr1']))
print('--- generation 1 leftovers')
for key in [('T11_im', 0), ('D11_re', 0), ('D11_im', -1)]:
    print(key, ':', St.show(St.row(*key)))
print('--- generation 2')
for key in [('R1_im', 1), ('T11_im', 1), ('T11_re', 1), ('D11_re', 1), ('D11_im', 0)]:
    print(key, ':', St.show(St.row(*key)))
St.solve(St.row('R1_im', 1), 'sig2', 'R1[j+1]')
St.solve(St.row('T11_re', 1), 'nr2', 'T11_re[j+1]')
print('--- generation 2 leftovers (conditions on ni0, ni1)')
for key in [('T11_im', 1), ('D11_re', 1), ('D11_im', 0)]:
    print(key, ':', St.show(St.row(*key), cut=3000))
print('pivots:')
for w, p in St.pivots:
    print('   ', w, ':', p)
