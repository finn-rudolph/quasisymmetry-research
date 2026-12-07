"""M146 referee: is the lane's Theta3 (proof/inflection_theta3.txt) irreducible?  Theta3 = A*lFF + B with A = the
lFF-coefficient; it is irreducible over Q iff gcd(A, B) is a constant (A is a product of known factors).
Usage: SW_CORES=4-13 swarm/sw run M146 swarm/M146/review/theta3_irred.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from qslib import singular
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lane", "proof", "inflection_theta3.txt")).read()
script = """ring q0 = 0, (pa,pu,pe,px,py,dl,hF,hFF,omF,omG,lFF,lFG,lGG,mFGG,mGGG), dp;
""" + src + """
poly A = diff(Theta3, lFF); poly B = subst(Theta3, lFF, 0);
"Theta3 - (A*lFF + B) =", Theta3 - (A*lFF + B);
"factors of A:"; factorize(A);
"gcd(A, B) =", gcd(A, B);
"""
r = singular.run(script, timeout=600, cores="4-13")
print(r.output)
print("ok:", r.ok, r.reason)
