# Last updated 2026-11-26 23:48 by X47
"""Factor the exact boundary coefficients of the native chart."""
import sys
from scaled import scale,polynomials
from functools import reduce
_,_,ps=polynomials(sys.argv[1])
ctx,qs=scale(ps)
for f in qs[:-1]:
    f=f.subs({'t':0})
    print(''.join(str([(str(q) if len(q)<5 else (len(q),q.degrees()),e) for q,e in f.factor()[1]])),flush=True)
