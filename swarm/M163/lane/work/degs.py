"""Degrees of the six generators in each chart variable (numerators; constants numeric random)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fl import *
from zdim import six
S = Sys(random_consts(1)); R = six(S)
R["DR0"] = S.D(R["R0"]); R["DR3"] = S.D(R["R3"])
for k, (num, sh) in R.items():
    degs = [max(e[i] for e in num.monoms()) for i in range(7)]
    mins = [min(e[i] for e in num.monoms()) for i in range(7)]
    print("%4s terms %5d shift %s  deg in (t,c,d,a,u,v,e) = %s" % (k, len(num), sh, degs))
