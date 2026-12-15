"""Homogenize the algebraic row in the high projection chart.

Run from the root with swarm/sw run X201 swarm/X201/chart.py [--check].
"""
import sys
check_chart = '--check' in sys.argv
sys.argv.append('--check')
from balance import *
pull.check=check_chart
X,U,Bb=s.symbols('X U Bb')
def weight(a):
    powers=a.as_powers_dict()
    return sum(powers.get(r,0)*k0 for r,k0 in [(G,2),(x,1),(y,1),(T,1),(k,2),(m,1)])
def homogenize(f):
    return sum(term.xreplace({x:X,y:Y,T:U,k:Bb,m:t,G:q})*h**(4-weight(term))
        for term in f.as_ordered_terms())
BH=homogenize(B)
assert BH.is_polynomial()
BB=BH.xreplace({X:1,Y:i*Y,U:i*u,Bb:i*b})
BQ,Bi=s.div(BB,i**2+1,i)
print('terms',len(BH.as_ordered_terms()),len(Bi.as_ordered_terms()),len(BQ.as_ordered_terms()))
cargs0=cvars+' L l g'
head=bhdr.replace('MixedArcPullRate','MixedArcPolynomial').replace('balance.py','chart.py')
out=head+"""
set_option linter.unusedVariables false

-- Each homogeneous polynomial is the simultaneous scaling of 154 terms.
set_option maxHeartbeats 1100000 in
"""+def0('scaled',cargs0+' X Y t U Bb h q',BH)+"""
-- Collection of the even and odd imaginary powers in the same row.
set_option maxHeartbeats 1100000 in
"""+def0('angular',cargs0+' i Y t u b h q',Bi)
out+=f"""
variable ({cargs0} : K)

-- Equal weights give a direct monomial comparison.
set_option maxHeartbeats 3800000 in
theorem homogenize (G m x y T k h : K) :
    h^4*poly {Bargs} =
    scaled {cargs0} (h*x) (h*y) (h*m) (h*T) (h^2*k) h (G*h^2) := by
  unfold poly scaled
  ring

-- Reduce each power of i using the chosen square root.
set_option maxHeartbeats 4400000 in
theorem orient (i Y t u b h q : K) (hi : i^2 = -1) :
    scaled {cargs0} 1 (i*Y) t (i*u) (i*b) h q =
      angular {cargs0} i Y t u b h q := by
  unfold scaled angular
  linear_combination ({lean(BQ)}) * hi
"""
output('Chart',out+tail)

