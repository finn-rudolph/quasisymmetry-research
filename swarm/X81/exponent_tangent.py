"""Projective boundary tangent of the finite lower-data system at the pure pressure point."""
import argparse
from real_exponent import build
from flint import fmpq_mat,nmod_mat
ap=argparse.ArgumentParser();ap.add_argument('--point',default='3,1,2,1,1')
ap.add_argument('--prime',type=int,default=0)
a=ap.parse_args()
nm,wt,rows=build(9,a.prime,*a.point.split(','))
assert wt==[1,1,2]
ts=[]
for m,f in rows:
    j=m-2;data=f.to_dict()
    one=data.get((0,j,0),0)
    assert not one
    co=[data.get(e,0) for e in [(1,j-1,0),(0,j-2,1),(0,j-1,0)]]
    ts.append(co)
    if m<=7:print('m',m,'d_h,d_s,d_z',list(map(str,co)),flush=True)
if a.prime:
    M=nmod_mat([list(map(int,row)) for row in ts],a.prime)
    ker,dim=M.nullspace();print('rank',M.rank(),'null dimension',dim,'first dir',str(ker),flush=True)
else:
    M=fmpq_mat(ts);print('rank',M.rank(),'rref',str(M.rref()[0])[:600],flush=True)
print('PASS')
