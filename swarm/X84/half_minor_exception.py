"""Radial transport on the cubic profile-minor curve of the finite-F0 wall."""
from pathlib import Path
import re
from flint import fmpq_mpoly_ctx, fmpq
import sympy as s

def main():
    root=Path(__file__).resolve().parent
    r,h,o=s.symbols('r h omF')
    loc=dict(r=r,h=h,omF=o)
    m=next(y.split('minor ',1)[1] for y in (root/'half_rates.txt').read_text().splitlines() if y.startswith('coeff first'))
    R=next(y.split(' ',1)[1] for y in (root/'half_radial_quick_review.txt').read_text().splitlines() if y.startswith('polynomial '))
    phi=next(p for p,k in s.factor_list(s.sympify(m,locals=loc))[1] if s.degree(p,r)>1)
    K=fmpq_mpoly_ctx.get(('r','h','omF'))
    def conv(a):return K.from_dict({e:fmpq(int(z.p),int(z.q)) for e,z in s.Poly(a,r,h,o,domain='QQ').terms()})
    p=conv(phi);rad=conv(s.sympify(R,locals=loc))
    D=rad.derivative('h')*p.derivative('r')-rad.derivative('r')*p.derivative('h')
    a=rad.resultant(D,'omF')
    print('profile-minor factor',p,flush=True)
    print('resultant degrees',a.degrees(),'gcd on singular profile minor',a.gcd(p),flush=True)
    assert a.gcd(p).is_constant()
    print('complete',flush=True)
if __name__=='__main__':main()
