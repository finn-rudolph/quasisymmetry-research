"""Shorter equivalent forms: P4 = P2 + i P1, and P3 combined with Re/Im P1 and derivatives of the M3-equation.
Run: swarm/sw run X59 swarm/X59/brief/combos.py"""
import os, sys, pickle
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
A = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'appendix.pkl'), 'rb')).items()}
c = lambda x: P.const(Fr(x))
V = P.var
d1 = A['ReP2'] - A['ImP1']
d2 = A['ImP2'] + A['ReP1']
print("Re(P2 + i P1):", d1.nterms(), "terms:", d1)
print("Im(P2 + i P1):", d2.nterms(), "terms:", d2)
for sg in (1, -1):
    print("sign", sg, (A['ReP2'] + sg * A['ImP1']).nterms(), (A['ImP2'] - sg * A['ReP1']).nterms())
