"""Bounded local algebra runner. Run only through swarm/sw run X30."""
import argparse,hashlib,json,os,resource,subprocess,time
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--prefix',required=True)
ap.add_argument('--tool',choices=['msolve','std','slimgb'],default='msolve')
ap.add_argument('--pairs',type=int,default=0);ap.add_argument('--extra',action='append',default=[])
ap.add_argument('--gb',type=int,choices=[1,2],default=1)
a=ap.parse_args();assert 0<a.seconds<=10800;assert Path(a.prefix).is_relative_to(Path('swarm/X30'))
source_text=Path(a.source).read_text();src=source_text.splitlines();names=src[0].strip();oldprime=int(src[1]);assert oldprime in (0,a.prime)
polys='\n'.join(src[2:]).strip().rstrip(',')
assert '(' not in polys and ')' not in polys,'msolve inputs must be expanded'
if a.extra:
 import sympy as s
 local={v:s.Symbol(v) for v in names.split(',')}
 polys+=',\n'+',\n'.join(str(s.expand(s.sympify(f,locals=local))).replace('**','^') for f in a.extra)
original_polynomials_sha256=hashlib.sha256(polys.encode()).hexdigest()
modular_reduction=None
if a.prime:
 # msolve's finite-field reader misparses sufficiently large integer
 # coefficients. Always reduce with arbitrary-precision arithmetic first.
 # Regression: (x-(2^100+7),x-4856) over F32003 is NOT the unit ideal.
 from flint import fmpq_mpoly,fmpq_mpoly_ctx
 varnames=names.split(',');ctx=fmpq_mpoly_ctx.get(tuple(varnames),ordering='lex')
 emitted=[];row_records=[]
 for rowno,txt in enumerate(polys.split(',')):
  original=fmpq_mpoly(txt.strip().replace('\n',''),ctx).to_dict();expected={}
  for mon,c in original.items():
   assert int(c.q)%a.prime,'coefficient denominator is not invertible at prime'
   v=int(c.p)%a.prime*pow(int(c.q),-1,a.prime)%a.prime
   if v:expected[mon]=v
  terms=[]
  for mon,c in expected.items():
   factors=[str(c)]
   for name,e in zip(varnames,mon):
    if e:factors.append(name+('^'+str(e) if e!=1 else ''))
   terms.append('*'.join(factors))
  literal='+'.join(terms) if terms else '0'
  # Verify the emitted text independently by a bounded-coefficient literal
  # parser, not by trusting the external solver or a second FLINT parse.
  actual={}
  if literal!='0':
   for term in literal.split('+'):
    fs=term.split('*');c=int(fs[0]);assert 0<c<a.prime;mon=[0]*len(varnames)
    for fac in fs[1:]:
     name,sep,power=fac.partition('^');mon[varnames.index(name)]+=int(power) if sep else 1
    mon=tuple(mon);actual[mon]=(actual.get(mon,0)+c)%a.prime
  assert actual==expected
  emitted.append(literal);row_records.append({'row':rowno,'input_terms':len(original),'output_terms':len(expected),
   'max_numerator_bits':max((abs(int(c.p)).bit_length() for c in original.values()),default=0),
   'max_denominator_bits':max((int(c.q).bit_length() for c in original.values()),default=0)})
 polys=',\n'.join(emitted)
 modular_reduction={'prime':a.prime,'arbitrary_precision_reduction':True,'verified_literal_roundtrip':True,
  'original_polynomials_sha256':original_polynomials_sha256,'emitted_polynomials_sha256':hashlib.sha256(polys.encode()).hexdigest(),
  'rows':row_records}
 Path(a.prefix+'.coefficient_audit.json').write_text(json.dumps(modular_reduction,indent=2))
base=Path(a.prefix);os.environ['TMPDIR']=str(Path('swarm/X30/runs').resolve())
if a.tool=='msolve':
 source=Path(a.prefix+'.ms');source.write_text(names+'\n'+str(a.prime)+'\n'+polys+'\n')
 cmd=['msolve','-f',str(source),'-o',a.prefix+'.answer.txt','-t','6','-v','2','-g',str(a.gb)]
 if a.pairs:cmd+=['-m',str(a.pairs)]
else:
 source=Path(a.prefix+'.sing')
 source.write_text('ring r=%d,(%s),dp;\nideal I=\n'%(a.prime,names)+polys+';\noption(redSB);\nideal G='+a.tool+'(I);\nprint("BASIS_DONE");size(G);\nG;\nquit;\n')
 cmd=['Singular','-q',str(source)]
assert source.stat().st_size<2000000
def limits():
 resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
 resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.time();print('RUN',cmd,'timeout',a.seconds,flush=True)
with open(a.prefix+'.txt','w') as out:
 try:rc=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
record={'source':a.source,'source_sha256':hashlib.sha256(source_text.encode()).hexdigest(),
 'original_polynomials_sha256':original_polynomials_sha256,'prime':a.prime,'command':cmd,'rc':rc,
 'seconds':time.time()-start,'extra':a.extra,'modular_coefficient_audit':a.prefix+'.coefficient_audit.json' if modular_reduction else None}
Path(a.prefix+'.status.json').write_text(json.dumps(record,indent=2));print(record,flush=True)
if rc==0:
 ans=Path(a.prefix+'.answer.txt')
 if ans.exists():print('answer_tail',ans.read_text()[-1500:],flush=True)
 else:print('output_tail',Path(a.prefix+'.txt').read_text()[-1500:],flush=True)
