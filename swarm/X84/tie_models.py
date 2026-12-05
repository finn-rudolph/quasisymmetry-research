"""Evaluate full raw and divided faces on both forced-tie residue families."""
from functools import lru_cache
from fractions import Fraction as F
import sympy as sp
from super_faces import tie, polys,group,NAMES,R
from extra_faces import extra
c,d,u,v,J,X,o=sp.symbols('c d u v J X o',nonzero=True)
@lru_cache(None)
def evalmodel(expr,shape):
    f=(4-o)*X**2
    if shape=='quadratic':
        a,b,uc,vd=0,-f/(8*c),0,v
    elif shape=='reflected':
        a,b,uc,vd=-f/(8*d),0,u,0
    else:
        a,b,uc,vd=0,0,u,-f/(16*u)
    vals={'s':c+d,'y':c-d,'x':X,'omF':o,'s1':uc+vd,'y1':uc-vd,'s2':a+b,'y2':a-b}
    for j in range(3,9):
        vals['s'+str(j)]=vals['y'+str(j)]=0
    return sp.factor(sp.sympify(expr.replace('^','**'),locals=vals))
def main():
    for k,pol in {**polys(),**extra()}.items():
        ps=group(pol)
        slope=max(a+j for i,a,j in ps)
        off=min(2*i+a for i,a,j in ps if a+j==slope)
        assert all(2*i+a-2*(a+j)>=off-2*slope for i,a,j in ps)
        f=sum((p for (i,a,j),p in ps.items() if (2*i+a,a+j)==(off,slope)),R.constant(0))
        values=[evalmodel(str(f),shape) for shape in ('quadratic','reflected','affine')]
        assert values==[0,0,0],(k,values)
        print(k,values,flush=True)
    print('complete')
if __name__=='__main__':main()
