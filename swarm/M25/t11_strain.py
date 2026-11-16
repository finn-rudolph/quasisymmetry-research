"""The strain on the line in the real variables, and R1 as an ODE for s."""
import sys, time
from tower import *
from realvars import *
R, S, gens = generators(5)
G = {g['name']: g['f'] for g in gens}
E1 = G['D^0_1'] + (R.L0 + R.M0) * G['T^0_1']
RR = RealRing(R, 3)
img = RR.images()
J10 = RR.convert(S['J'].get(1, 0), img)
re, im = RR.reim(J10)
print('J10 = re + I im; re =', re.factor(), '\n   im =', im.factor())
# r = -Re(J10)/(g k);   t = a' + h - k a ;  s = (r + t)/2
k0, h0, a0, g0, k1, h1, a1 = [RR.v(n) for n in ('k0', 'h0', 'a0', 'g0', 'k1', 'h1', 'a1')]
num_r = -re      # r = num_r/(g0 k0)
print('r * (g k) =', num_r.factor())
twos_num = num_r + (a1 + h0 - k0*a0)*g0*k0       # 2 s g k
print('2 s g k =', twos_num.factor())
