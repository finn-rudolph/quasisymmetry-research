"""Exact similarity formulas; see scale_normalization.md."""
import numpy as np

def scale(tw,x,q):
 r=tw.r;y=x.copy()
 for nm,sz in tw.lay:
  if nm in ('sig','q'):weight=0
  elif nm in ('kap','tau'):weight=1
  elif nm[0] in ('f','g','c','j'):weight=int(nm[1:])-1
  elif nm.startswith('lam'):weight=int(nm[3:])
  elif nm.startswith('P'):weight=int(nm[1:])+1
  else:raise ValueError(nm)
  for k in range(sz):
   exponent=weight+(k if sz==tw.K+1 else 0)
   v=pow(int(q),exponent,tw.p) if tw.p else q**exponent
   y[tw.sl[nm].start+k]=r.red(x[tw.sl[nm].start+k]*v)
 return y
