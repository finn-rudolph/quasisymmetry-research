"""Independent sparse pseudo-division audit of all pressure-reduced minors.
No Groebner computation; runs alongside parent's bounded Q calculation.
"""
import pickle,json,re,time
import sympy as s
from sympy.polys.rings import ring
start=time.time();R,X,P,W=ring('x,P,w',s.QQ)
old=pickle.load(open('swarm/X28/runs/circular_parametric_normalized.pkl','rb'))
obj=json.load(open('swarm/X28/runs/circular_parametric_reduced_pressure.json'))
def parse(exp):
 out=R.zero
 for term in re.findall(r'[+-]?[^+-]+',exp.replace(' ','')):
  sign=-1 if term.startswith('-') else 1
  term=term.lstrip('+-').replace('**','^');co=s.QQ(sign);powers=[0,0,0]
  for atom in term.split('*'):
   if not atom:continue
   name=atom.split('^')[0]
   if name in ('x','P','w'):
    powers[('x','P','w').index(name)]+=int(atom.split('^')[1]) if '^' in atom else 1
   else:co*=s.QQ(atom)
  key=tuple(powers);out[key]=out.get(key,s.QQ.zero)+co
 return out
f=R.from_expr(old['F']);assert parse(obj['F'])==f
assert obj['guard']=='x*w*(w-1)'
assert obj['method']=='pseudo-remainder in P modulo F'
a=sum((R.from_dict({(i,0,k):co}) for (i,j,k),co in f.items() if j==3),R.zero)
assert a==9*W**3 and max(mon[1] for mon in f)==3
assert s.sympify(obj['F_leading_coefficient_in_P'])==9*s.Symbol('w')**3
print('F degreeP3; leading9w³ exactly; guardx*w*(w−1)',flush=True)
assert [tuple(row['indices']) for row in obj['rows']]==old['indices']
for idx,(expr,row) in enumerate(zip(old['minors'],obj['rows'])):
 pol=R.from_expr(expr);m=max(mon[1] for mon in pol);rem=pol
 for k in range(m,2,-1):
  lc=R.from_dict({(i,0,l):co for (i,j,l),co in rem.items() if j==k})
  rem=a*rem-lc*P**(k-3)*f
 assert max((key[1] for key in rem),default=-1)<3
 exported=parse(row['polynomial']);assert exported
 quotient,r=rem.div(exported);assert not r
 powers=[]
 for allowed in (X,W,W-1):
  exp=0
  while True:
   new,r=quotient.div(allowed)
   if r:break
   quotient=new;exp+=1
  powers.append(exp)
 assert quotient.is_ground and quotient!=0
 print('minor',idx,tuple(row['indices']),'Pdegree',m,'pseudo exponent',m-2,'clean unit powers',powers,'constant',quotient,flush=True)
expected='ring r=0,(sat,x,P,w),dp;\nideal I='+',\n'.join([obj['F'].replace('**','^')]+[row['polynomial'].replace('**','^') for row in obj['rows']])+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=slimgb(I);\nsize(G);\nG;\nquit;\n'
assert open('swarm/X28/runs/circular_parametric_reduced_pressure.sing').read()==expected
print('Exact JSON/Singular agreement; all20pseudo-remainders independently verified; no extra divisors',flush=True)
print('PASS seconds',time.time()-start,flush=True)
