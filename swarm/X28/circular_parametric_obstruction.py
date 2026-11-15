"""Exact four-component branchwise quadratic obstruction, eta=-1.
Read parameter branch and degree-two terminal coefficients; no numerical fitting.
"""
import sympy as s,pickle,json,time,itertools
start=time.time()
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.pkl','rb'))
br=pickle.load(open('swarm/X28/runs/circular_parametric_branch_order4.pkl','rb'))
sub=br['sub'];F=br['FN']
z,nu,P,k2,t2=s.symbols('z nu P k2 t2')
mat=[];labels=[]
def save(name,data):
 txt=json.dumps(data,indent=2);assert len(txt)<2000000,(name,len(txt))
 with open('swarm/X28/runs/circular_parametric_'+name+'.json','w') as fp:fp.write(txt)
 print('saved',name,len(txt),'time',time.time()-start,flush=True)
for n,rs in raw['constraints']:
 for key,c in sorted(rs.items()):
  if key[2:]!=(2,2):continue
  expr=s.expand(c/s.I if c.has(s.I) else c)
  po=s.Poly(expr,k2,t2);assert po.total_degree()<=1
  line=[]
  for mon in (k2,t2,s.S.One):
   ee=s.factor(po.coeff_monomial(mon).subs(sub,simultaneous=True))
   line.append(ee)
  mat.append(line);labels.append([n,list(key)])
  print('row',len(mat)-1,'ops',[s.count_ops(e) for e in line],'time',time.time()-start,flush=True)
  save('quadratic_matrix',{'parameters':['nu','P','z'],'rows':labels,'matrix':[[str(e) for e in line] for line in mat]})
assert len(mat)==6
pair=next(ids for ids in itertools.combinations(range(6),2) if s.factor(s.det(s.Matrix([mat[i][:2] for i in ids])))!=0)
A=s.Matrix([mat[i][:2] for i in pair]);den=s.factor(A.det())
rhs=-s.Matrix([mat[i][2] for i in pair]);x=A.inv(method='DM')*rhs
x=[s.factor(y) for y in x]
print('pivot rows',pair,'determinant',den,flush=True)
phis=[];remainders=[]
for k in range(6):
 if k in pair:continue
 phi=s.factor(s.cancel(mat[k][0]*x[0]+mat[k][1]*x[1]+mat[k][2]))
 nn,dd=s.fraction(phi)
 phis.append({'row':k,'rational':str(phi),'numerator':str(nn),'denominator':str(dd)})
 print('obstruction row',k,'numerator degree z',s.degree(nn,z),'ops',s.count_ops(nn),'time',time.time()-start,flush=True)
 save('obstruction',{'parameters':['nu','P','z'],'eta':'-1','F':str(F),'pivot_rows':list(pair),'pivot_determinant':str(den),'k2':str(x[0]),'t2':str(x[1]),'components':phis})
with open('swarm/X28/runs/circular_parametric_obstruction.pkl','wb') as fp:pickle.dump({'F':F,'matrix':mat,'labels':labels,'pair':pair,'det':den,'x':x,'components':[s.sympify(p['rational']) for p in phis]},fp)
# Export exact unsaturated equations and guard for an independent algebra system.
polys=[F]+[s.sympify(p['numerator']) for p in phis]
nu_sym=s.Symbol('nu');guard=nu*z*(z-nu)*s.fraction(den)[0]
# In the chosen pivot branch all rational denominators are recorded explicitly.
for p in phis:guard*=s.sympify(p['denominator'])
guard=s.factor(guard)
# Square-free product of irreducible denominator factors, plus pivot coefficient.
factors=s.factor_list(guard)[1];guard=s.prod(f for f,power in factors)
text='ring r=0,(sat,nu,P,z),dp;\nideal I='+',\n'.join(s.sstr(e).replace('**','^') for e in polys+[s.Symbol('sat')*guard-1])+';\noption(redSB);\nideal G=std(I);\nsize(G);\nG;\nquit;\n'
with open('swarm/X28/runs/circular_parametric_ideal.sing','w') as fp:fp.write(text)
print('saved Singular ideal bytes',len(text),'guard',guard,'time',time.time()-start,flush=True)
print('COMPLETE',time.time()-start,flush=True)
