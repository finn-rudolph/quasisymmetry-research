"""Proved local radial gauge; see radial_gauge.md."""
import numpy as np
from exact_tower import harms

def transform(tw,x,a):
 y=x.copy();r=tw.r
 def embed(src,dst):
  h1=harms(src,kmin=1);h2=harms(dst,kmin=1)
  out=np.full(len(h2),r.scalar(0),dtype=x.dtype)
  for j,h in enumerate(h1):out[h2.index(h)]=x[tw.sl[f'c{src}']][j]
  return out
 y[tw.sl['g4']]+=2*a*x[tw.sl['g2']]
 y[tw.sl['P3']]+=4*a*x[tw.sl['P1']]
 y[tw.sl['lam4']]+=2*a*x[tw.sl['lam2']]
 y[tw.sl['j3']]+=4*a*x[tw.sl['j1']]
 y[tw.sl['j5']]+=6*a*x[tw.sl['j3']]+3*a*a*x[tw.sl['j1']]
 y[tw.sl['c3'].start+harms(3,kmin=1).index((1,'s'))]-=a
 y[tw.sl['c4']]+=2*a*embed(2,4)
 y[tw.sl['c5']]+=3*a*embed(3,5)
 return r.red(y)
