# Last updated 2026-11-21 20:31 by X40
"""DVR image and actual affine source on the fixed-five-low-coordinate line cut.
Different fibre from the fixed Cartesian low-four-jet cut of arc_image.py.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json
from flint import nmod_mat as Mat
from arc_witness import P,ORDER,log
from arc_linear import kernel,image,mm,quotient,pivots,zeros

def null(A):
    R,r=A.rref();pc=pivots(R,r);free=[j for j in range(A.ncols()) if j not in pc]
    K=zeros(A.ncols(),len(free))
    for k,j in enumerate(free):
        K[j,k]=1
        for i,p in enumerate(pc):K[p,k]=-R[i,j]
    return K

def join(*AA):return Mat([[A[i,j] for A in AA for j in range(A.ncols())] for i in range(AA[0].nrows())],P)
def entries(A):return [[int(A[i,j]) for j in range(A.ncols())] for i in range(A.nrows())]
data=json.loads(Path('swarm/X40/work/line_affine_matrices.json').read_text())
assert data['order']==ORDER and data['prime']==P
B=[Mat(a,P) for a in data['B']];Q=[Mat(a,P) for a in data['P']]
b=[Mat([[c] for c in row],P) for row in data['b']]
K,lower_vals,N=kernel(B)
log('RAW LINE KERNEL','dimension',K[0].ncols(),'precision',N,'lower valuations',lower_vals)
support=[]
for i,name in enumerate(data['unknowns']):
    if any(K[k][i,j] for k in range(len(K)) for j in range(K[0].ncols())):support.append(name)
log('KERNEL SUPPORT THROUGH_KNOWN_ORDER',support)
A=mm(Q,K,N)
frame,pr,output_vals,M=image(A)
I0=Q[0]*null(B[0]);Ib=A[0];Il=frame[0]
log('RAW LINE IMAGE','bounded',Ib.rank(),'crossing',I0.rank(),'limit',Il.rank(),
    'cross+limit',join(I0,Il).rank(),'output saturation valuations',output_vals,'chart precision',M)
log('AFFINE CONSTANT AUGMENTED RANKS','crossing',join(I0,b[0]).rank(),
    'limit',join(Il,b[0]).rank(),'cross+limit',join(I0,Il,b[0]).rank())
c,complement=quotient(frame,pr,b)
log('QUOTIENT COMPLEMENT ROWS',[data['later_labels'][i] for i in complement])
for order,v in enumerate(c):log('SATURATED AFFINE SOURCE ORDER',order,[int(v[i,0]) for i in range(v.nrows())])
# A regular residual source outside the limiting image already fails at order0;
# no bounded-versus-meromorphic input distinction can repair that free class.
assert c[0].rank()==1
log('AFFINE LIMIT OBSTRUCTION_NONZERO',True)
log('DONE RAW LINE AFFINE')
