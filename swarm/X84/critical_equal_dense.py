"""Check the two lower time-graph coefficients identically on the dense ordinary affine chart."""
from contextlib import redirect_stdout
from io import StringIO
from critical_actual import calculate
import sys
with redirect_stdout(StringIO()):_,fs=calculate(sys.argv[1],2,False,True)
for h in (1,2):
    assert not fs[h]['DH30'].n and not fs[h]['W31'].n
print('E H30 vanishes identically at A and A^2 for all regular r,t/A^2 and profiles on the physical W graph')
print('complete')
