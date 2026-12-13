"""Supplement to translation.py, cross-checking with the submitted full row generator.
Change only the radial profile and expose the two determinant coefficients.
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

base = Path('swarm/M186/checks')
sys.path.insert(0, str(base))
s = (base/'eight_indep.py').read_text()
for before, after in (
    ('phi = rho*Fr(phi0)', 'phi = (rho*rho*rho-rho)*Fr(1,2)'),
    ('    return ["%s: rho0=', '    return p8, a21, pred, v0(dd)\n    return ["%s: rho0=')
):
    assert s.count(before) == 1
    s = s.replace(before,after)
ns = {'__name__':'extra'}
exec(compile(s,'extra_translation','exec'),ns)
p8, a21, pred, slow = ns['run'](1,1,None,1,'nonvacuum')
print('psi = Z + rho^4/8 - rho^2/4, A = 1, rho = 1')
print('degree =',len(p8)-1,' [D^21] =',a21,' predicted =',pred,' slow =',slow)
print('value at D=2i =',sum(x*(-4)**(j//2) for j,x in enumerate(p8) if j%2==0),
      '+ i *',sum(2*x*(-4)**(j//2) for j,x in enumerate(p8) if j%2==1))
assert len(p8) == 22 and abs(a21) == abs(pred) == 480050675712 and slow == -Fr(1256,3)
