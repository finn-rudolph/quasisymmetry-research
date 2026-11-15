"""Independent exact audit of the normalized full-minor ideal export.
This does not compute a Groebner basis; it certifies the input and implication.
"""
import sympy as s,pickle,json,itertools,time
from sympy.polys.rings import ring
start=time.time();nu,z,P,x,w,sat=s.symbols('nu z P x w sat')
raw=pickle.load(open('swarm/X28/runs/circular_parametric_obstruction.pkl','rb'))
obj=json.load(open('swarm/X28/runs/circular_parametric_normalized.json'))
normalized=pickle.load(open('swarm/X28/runs/circular_parametric_normalized.pkl','rb'))
br=json.load(open('swarm/X28/runs/circular_parametric_branch_order4.json'))
assert obj['definitions']=={'x':'nu**2','w':'z/nu','second_torsion':'t2=nu*T2'}
assert obj['guard']=='x*w*(w-1)'
def permitted(expr,allowed):
 cc,factors=s.factor_list(s.factor(expr))
 for f,e in factors:
  assert any(s.cancel(f/a).is_number for a in allowed),(expr,f)
 return [(str(f),e) for f,e in factors]
for key,value in br['substitutions'].items():
 permitted(s.denom(s.cancel(s.sympify(value))),[nu,z,z-nu])
for key in ['order3_determinant','order4_determinant','compatibility_denominator']:
 print('first-order',key,s.factor(s.sympify(br[key])),permitted(s.sympify(br[key]),[nu,z,z-nu]),flush=True)
M=normalized['matrix'];assert [[str(e) for e in row] for row in M]==obj['matrix']
for i,(line,meta) in enumerate(zip(raw['matrix'],obj['row_scalings'])):
 den=s.sympify(meta['clearing_denominator']);shift=meta['nu_power_removed'];fac=permitted(den,[nu,w,w-1])
 for j,orig in enumerate([line[0],nu*line[1],line[2]]):
  err=s.cancel(M[i][j].subs(x,nu**2)-den*orig.subs(z,nu*w)/nu**shift)
  assert err==0,(i,j)
 print('normalized row',i,'exact all3entries; denominator factors',fac,'nu shift',shift,flush=True)
f=s.sympify(obj['F']);ratio=s.factor(raw['F'].subs(z,nu*w)/f.subs(x,nu**2));assert s.cancel(raw['F'].subs(z,nu*w)-ratio*f.subs(x,nu**2))==0
print('compatibility exact factor',ratio,permitted(ratio,[nu,w,w-1]),flush=True)
R,X,PP,W=ring('x,P,w',s.QQ);MM=[[R.from_expr(e) for e in row] for row in M]
expected=list(itertools.combinations(range(6),3));assert [tuple(e['rows']) for e in obj['minors']]==expected
for index,(ids,item) in enumerate(zip(expected,obj['minors'])):
 a,b,c=[MM[i] for i in ids]
 det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
 exported_expr=normalized['minors'][index];assert str(exported_expr)==item['polynomial'];exported=R.from_expr(exported_expr);assert exported
 quotient,remainder=det.div(exported);assert not remainder
 powers=[]
 for allowed in (X,W,W-1):
  power=0
  while True:
   qq,rr=quotient.div(allowed)
   if rr:break
   quotient=qq;power+=1
  powers.append(power)
 assert quotient.is_ground and quotient!=0,(ids,quotient)
 print('minor',ids,'exact; removed powers(x,w,w−1)',powers,'constant',quotient,flush=True)
expected_sing='ring r=0,(sat,x,P,w),dp;\nideal I='+',\n'.join([obj['F'].replace('**','^')]+[a['polynomial'].replace('**','^') for a in obj['minors']])+',\nsat*x*w*(w-1)-1;\noption(redSB);\nideal G=std(I);\nsize(G);\nG;\nquit;\n'
actual=open('swarm/X28/runs/circular_parametric_normalized.sing').read();assert actual==expected_sing
print('Singular export exactly F+all20minors+sat*x*w*(w−1)−1; Q coefficient field; no H pivot guard',flush=True)
print('PASS seconds',time.time()-start,flush=True)
