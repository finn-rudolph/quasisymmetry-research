"""Triangular exact elimination at eta=-1 with parameters nu,P,z.
Uses circular_parametric checkpoints; writes only circular_parametric_branch*.
Run via swarm/sw run X28, with SW_TIMEOUT and captured output.
"""
import sympy as s, pickle,json,time,itertools,gzip,sys
start=time.time()
mode=int(sys.argv[1]) if len(sys.argv)>1 else 2
prefix='swarm/X30/runs/eta_mode%d_etaNuP'%mode
raw=pickle.load(gzip.open(prefix+'_e1_n4.pkl.gz','rb'))
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
eta=s.Symbol('eta')
E={n:[s.expand(c/s.I if c.has(s.I) else c) for key,c in sorted(rr.items()) if (key[3]==0 and key[2]==0) or (key[3]==1 and key[2]==1)] for n,rr in raw['constraints']}
def concise(label,expr):
 print(label,'ops',s.count_ops(expr),'denominator',s.factor(s.denom(expr)),flush=True)
def checkpoint(data,tag):
 p=prefix+'_branch_'+tag
 encoded=json.dumps(data,indent=2)
 assert len(encoded)<2000000,('too large',len(encoded))
 with open(p+'.json','w') as fp:fp.write(encoded)
 print('saved',p+'.json','bytes',len(encoded),'time',time.time()-start,flush=True)
base2=next(e for e in E[2] if not e.has(z))
sub={b20:s.factor(s.solve(base2,b20)[0])}
lin2=next(e for e in E[2] if e.has(z))
sub[b2c]=s.factor(s.solve(s.cancel(lin2.subs(sub)),b2c)[0])
print('order2',sub,flush=True)
e3=[s.cancel(e.subs(sub,simultaneous=True)) for e in E[3]]
A3,r3=s.linear_eq_to_matrix(e3,[b31,b33,j,I4])
det3=s.factor(A3.det())
print('order3 determinant',det3,flush=True)
x3=A3.inv(method='DM')*r3
for sym,value in zip((b31,b33,j,I4),x3):
 sub[sym]=s.factor(value)
 concise(str(sym),sub[sym])
checkpoint({'parameters':['eta','nu','P','z'],'substitutions':{str(k):str(v) for k,v in sub.items()},'order3_determinant':str(det3)},'order3')
for e in e3:
 assert s.cancel(e.subs({k:sub[k] for k in (b31,b33,j,I4)},simultaneous=True))==0
print('all order3 equations independently substituted to zero',flush=True)
e4=[]
for i,e in enumerate(E[4]):
 ee=s.cancel(e.subs(sub,simultaneous=True)); e4.append(ee)
 print('e4 substitute',i,'ops',s.count_ops(ee),'time',time.time()-start,flush=True)
A4,r4=s.linear_eq_to_matrix(e4,[b40,b42,b44,P2])
rows=next(ids for ids in itertools.combinations(range(len(e4)),4) if s.factor(A4[list(ids),:].det())!=0)
AA=A4[list(rows),:];rr=r4[list(rows),:];det4=s.factor(AA.det())
print('order4 pivot rows',rows,'determinant',det4,flush=True)
x4=AA.inv(method='DM')*rr
for sym,value in zip((b40,b42,b44,P2),x4):
 sub[sym]=s.factor(value)
 concise(str(sym),sub[sym])
remaining=next(i for i in range(len(e4)) if i not in rows)
F=s.factor(s.cancel(e4[remaining].subs({k:sub[k] for k in (b40,b42,b44,P2)},simultaneous=True)))
FN,FD=s.fraction(F)
print('compatibility numerator degree z',s.degree(FN,z),'ops',s.count_ops(FN),'denominator',s.factor(FD),'time',time.time()-start,flush=True)
print('compatibility numerator:',FN,flush=True)
data={'parameters':['eta','nu','P','z'],'substitutions':{str(k):str(v) for k,v in sub.items()},'order3_determinant':str(det3),'order4_rows':rows,'order4_determinant':str(det4),'compatibility':str(F),'compatibility_numerator':str(FN),'compatibility_denominator':str(FD)}
checkpoint(data,'order4')
with gzip.open(prefix+'_branch_order4.pkl.gz','wb') as fp:pickle.dump({'sub':sub,'F':F,'FN':FN,'FD':FD,'rows':rows,'e4':e4},fp)
print('COMPLETE',time.time()-start,flush=True)
