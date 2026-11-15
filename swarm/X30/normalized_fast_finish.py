"""Finish order4 generic elimination with recorded-denominator arithmetic."""
import gzip,pickle,json,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra
start=time.time();prefix='swarm/X30/runs/normalized_mode2_branch'
d=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
old=pickle.load(gzip.open(prefix+'_stage3.pkl.gz','rb'));sub=old['sub']
loc={v:s.Symbol(v) for v in d['variables']};x,y,p,w=s.symbols('x y p w')
guards=['x','y','-w+2*y-1','-w+2*y-2','-w+y-1']
A=Algebra(['x','y','p','w'],guards)
env={v:A.from_expr(f) for v,f in sub.items()}
env.update({v:A.from_expr(v) for v in (x,y,p,w)})
rr=[s.sympify(r['equation'],locals=loc) for r in d['equations'] if r['order']==4]
high=s.symbols('c40 c42 c44 Q');mat,rhs=s.linear_eq_to_matrix(rr,high)
ids=(0,1,2,3);inv=mat[list(ids),:].inv(method='DM')
bb=[]
for i,f in enumerate(rhs):
 b=A.evaluate(f,sorted(f.free_symbols,key=str),env);bb.append(b)
 print('rhs',i,'terms',len(b.num),'den',b.den,'seconds',time.time()-start,flush=True)
sol=[]
for j,v in enumerate(high):
 r=A.constant(0)
 for k,i in enumerate(ids):r=r+A.from_expr(inv[j,k])*bb[i]
 r.normalize();sol.append(r);sub[v]=r.expression()
 print('solved',v,'terms',len(r.num),'den',r.den,'seconds',time.time()-start,flush=True)
for i in range(5):
 r=-bb[i]
 for k in range(4):r=r+A.from_expr(mat[i,k])*sol[k]
 r.normalize()
 if i in ids:assert not r.num,(i,'nonzero pivot residual')
 else:compat=[r.expression()];print('compatibility','terms',len(r.num),'den',r.den,flush=True)
out={'sub':sub,'dets':{**old['dets'],4:s.factor(mat[list(ids),:].det())},
     'pivots':{**old['pivots'],'4':list(ids)},'compat':compat}
blob=gzip.compress(pickle.dumps(out),mtime=0);assert len(blob)<2000000
Path(prefix+'_stage4.pkl.gz').write_bytes(blob)
record={'parameters':['x','y','p','w'],'substitutions':{str(k):str(v) for k,v in sub.items()},
        'compatibilities':[str(f) for f in compat],'guards':guards,'method':'exact sparse guarded rational arithmetic',
        'seconds':time.time()-start}
blob=gzip.compress(json.dumps(record,indent=2).encode(),mtime=0);assert len(blob)<2000000
Path(prefix+'_stage4.json.gz').write_bytes(blob)
print('COMPLETE',time.time()-start,flush=True)
