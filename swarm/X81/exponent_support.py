"""Missing monomials at the upper edge of the real-exponent Macaulay matrix."""
import argparse
from real_exponent import build,monomials
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from flint import nmod_mat
ap=argparse.ArgumentParser();ap.add_argument('--point',default='3,1,2,1,0')
a=ap.parse_args()
p=40009;nm,wt,rows=build(10,p,*a.point.split(','))
for m,f in rows:
    absent=set(monomials(m-2,wt))-set(f.monoms())
    print(m,sorted(absent),flush=True)
D=9;mons=monomials(D,wt);idx={e:i for i,e in enumerate(mons)}
ne=[]
for m,f in rows:
    for q in monomials(D-m+2,wt):
        ne.append([idx[tuple(x+y for x,y in zip(v,q))] for v in f.monoms()])
ne.append([idx[(0,0,0)]])
r=[a for a,row in enumerate(ne) for _ in row];c=[j for row in ne for j in row]
sq=csr_matrix(([1]*len(c),(r,c)),shape=(len(ne),len(mons)))
mm=maximum_bipartite_matching(sq,perm_type='row')
print('observed universal-support candidate matching bound',sum(i>=0 for i in mm),'unmatched',[m for i,m in zip(mm,mons) if i<0])
print('PASS')
