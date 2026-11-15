"""Exact generic all-eta quadratic system, preserving both geometry unknowns."""
import gzip,pickle,json,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra
start=time.time();base='swarm/X30/runs/normalized_mode2_generic'
branch=pickle.load(gzip.open('swarm/X30/runs/normalized_mode2_branch_stage4.pkl.gz','rb'))
source=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
guards=['x','y','-w+2*y-1','-w+2*y-2','-w+y-1']
names=['K2','T','p','w','x','y'];A=Algebra(names,guards)
env={v:A.from_expr(f) for v,f in branch['sub'].items()}
env.update({v:A.from_expr(v) for v in s.symbols(' '.join(names))})
loc={v:s.Symbol(v) for v in source['variables']}
out=[];records=[]
for i,f in enumerate(branch['compat']):
 r=A.from_expr(f).normalize();out.append(r.integer_numerator());records.append({'kind':'first_compatibility','den':r.den})
for rec in source['equations']:
 if (rec['key'][3],rec['key'][2])!=(2,2):continue
 f=s.sympify(rec['equation'],locals=loc)
 r=A.evaluate(f,sorted(f.free_symbols,key=str),env)
 out.append(r.integer_numerator())
 records.append({'kind':'quadratic','order':rec['order'],'key':rec['key'],'den':r.den})
 print('quadratic',rec['order'],rec['key'],'terms',len(out[-1]),'den',r.den,'seconds',time.time()-start,flush=True)
assert len(out)==7
texts=[str(p).replace('**','^') for p in out]
guard=s.expand(s.Symbol('sat')*s.prod(s.sympify(g) for g in guards)-1)
texts.append(str(guard).replace('**','^'))
assert all('(' not in t and ')' not in t for t in texts)
varnames=['sat']+names
model={'variables':varnames,'guards':guards,'records':records,
       'equations':texts,'terms':[len(p) for p in out],
       'meaning':'generic branch; equivalent quadratic system; all second-geometry ranks retained',
       'excluded_first_order_divisors':['2*y-1-w','2*y-2-w','y-1-w'],
       'seconds':time.time()-start}
def chunk_write(path,data):
 blobs=[]
 for k,lo in enumerate(range(0,len(data),1000000)):
  p=path+'.part%d.gz'%k;pdata=gzip.compress(data[lo:lo+1000000],mtime=0)
  assert len(pdata)<2000000;Path(p).write_bytes(pdata);blobs.append(p)
 Path(path+'.manifest.json').write_text(json.dumps({'chunks':blobs,'uncompressed_bytes':len(data)},indent=2))
 return path+'.manifest.json'
encoded=json.dumps(model,indent=2).encode()
if len(encoded)<1900000:Path(base+'.json').write_bytes(encoded)
else:chunk_write(base+'.json',encoded)
ms=(','.join(varnames)+'\n0\n'+',\n'.join(texts)+'\n').encode()
if len(ms)<1900000:Path(base+'.ms').write_bytes(ms)
else:chunk_write(base+'.ms',ms)
print('COMPLETE equations8 variables7, msbytes',len(ms),'seconds',time.time()-start,flush=True)
