"""M151: the two random rational instances used by jsl_derive.py and jsl_vs_c3.py."""
from fractions import Fraction as Fr

DATA = [dict(nu=Fr(2, 3), kap0=Fr(5, 4), kap1=Fr(1, 3), kap2=Fr(-2, 7), sig0=Fr(1, 5), tau_poly=[Fr(1, 2), Fr(1, 3), Fr(-1, 4)],
             b20=Fr(1, 3), b11=Fr(-1, 5), b02=Fr(2, 7)),
        dict(nu=Fr(-3, 5), kap0=Fr(2, 3), kap1=Fr(-1, 2), kap2=Fr(3, 4), sig0=Fr(-2, 3), tau_poly=[Fr(-1, 3), Fr(2, 5), Fr(1, 6), Fr(-1, 7)],
             b20=Fr(-1, 4), b11=Fr(2, 3), b02=Fr(1, 9))]
