import sympy as s
from pathlib import Path
c,b,k,A,D,beta=s.symbols('c b k A D beta');d=k-b*c;ss=1-c*c
p=A*d*d-D;n=beta-3*A*k*k*c+3*A*k*b*c*c-A*b*b*c**3+3*D*c
poly=s.Poly(s.expand(2*b*b*D*ss**2+(b*b*ss+2*d*d+1)*p*ss-(1+d*d)*c*n),c)
coeff=list(reversed(poly.all_coeffs()))
M=s.Matrix([[s.diff(f,x) for x in (A,D,beta)] for f in coeff])
print('coefficient rows',M.rows)
for j,row in enumerate(M.tolist()):print(j,[s.factor(x) for x in row])
import itertools
mins=[]
for inds in itertools.combinations(range(M.rows),3):
 d0=s.factor(M[list(inds),:].det())
 if d0!=0:mins.append(d0)
g=s.groebner(mins,b,k,order='lex')
print('minor basis', [s.factor(x) for x in g.polys])
pout=Path('swarm/X19/runs/profiles_log_family.txt');pout.write_text(str(M)+'\n'+str(g)+'\n')
