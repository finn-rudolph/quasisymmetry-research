"""Numerical nonlinear S4 correction, never an existence certificate.
All accepted points must be evaluated with every physical S5 equation.
"""
from decimal import Decimal
import numpy as np
from flint import arb,arb_mat,ctx

def right_inverse(J,scales,weights,rows,digits):
 ctx.dps=digits+30
 A=J[rows]*scales[None,:]*weights[rows,None]
 a=arb_mat([[arb(str(v)) for v in row] for row in A]);at=a.transpose()
 B=at*(a*at).inv()
 dec=lambda v:Decimal(v.mid().str(digits+5,radius=False,more=True))
 return np.array([[dec(B[i,j])*scales[i]*weights[rows[j]] for j in range(len(rows))] for i in range(len(scales))],dtype=object)

def correct(x,res,idx,B,rows,weights,values,target,guard_ok,max_steps=6):
 def norm4(r):return sum(v*v for v in r[rows]*weights[rows]).sqrt()
 initial=old=norm4(res);count=0
 for _ in range(max_steps):
  if old<=target:break
  trial=x.copy();trial[idx]-=B@res[rows]
  if not guard_ok(trial):break
  try:newres=values(trial)
  except (ZeroDivisionError,ArithmeticError):break
  new=norm4(newres)
  if new>=old:break
  x,res,old=trial,newres,new;count+=1
 return x,res,dict(steps=count,before=str(initial),after=str(old),target=str(target),target_met=old<=target)
