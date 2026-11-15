"""Export all retained equations with only eta/nu saturation.

This is a necessary system, including every first-order divisor. No lower
profile elimination and no restriction on second-order geometry pivots.
Run only via swarm/sw run X30; compressed source checkpoints from eta_generate.
"""
import gzip,pickle,json,sys,time
from pathlib import Path
import sympy as s
mode=int(sys.argv[1]) if len(sys.argv)>1 else 2
prime=int(sys.argv[2]) if len(sys.argv)>2 else 32003
prefix='swarm/X30/runs/eta_mode%d_etaNuP'%mode
raw=pickle.load(gzip.open(prefix+'_e2_n4.pkl.gz','rb'))
eta,nu,P,z,k2,t2,sat=s.symbols('eta nu P z k2 t2 sat')
names='sat,b40,b42,b44,P2,b31,b33,j,I4,b20,b2c,k2,t2,P,z,nu,eta'
vv=s.symbols(names.replace(',',' '));out=[];labels=[];dens=[]
for n,rs in raw['constraints']:
 for key,c in sorted(rs.items()):
  i,l,m,e=key
  if not ((e,m)==(0,0) or (e,m)==(1,1) or (e,m)==(2,2)):continue
  f=s.cancel(c/s.I if c.has(s.I) else c)
  num,den=s.fraction(f)
  assert s.simplify(den.subs({eta:1,nu:1})).is_number,(n,key,den)
  # Independently require denominator is a single eta/nu monomial.
  assert len(s.Poly(den,eta,nu).terms())==1,(n,key,den)
  poly=s.Poly(num,*vv).clear_denoms()[1].primitive()[1]
  out.append(poly.as_expr());labels.append([n,list(key)])
  dens.append(str(den))
out.append(sat*eta*nu-1)
path=prefix+'_raw_p%d'%prime
terms=[len(s.Poly(f,*vv).terms()) for f in out]
texts=[s.sstr(s.expand(f)).replace('**','^') for f in out]
for kind,txt in [('ms',names+'\n'+str(prime)+'\n'+',\n'.join(texts)+'\n'),
                 ('sing','ring r=%d,(%s),dp;\nideal I=\n'%(prime,names)+',\n'.join(texts)+';\noption(redSB);\nideal G=std(I);\nG;\nquit;\n')]:
 assert len(txt)<2000000,(kind,len(txt))
 Path(path+'.'+kind).write_text(txt)
data={'mode':mode,'prime':prime,'variables':names.split(','),'labels':labels,'denominators':dens,'term_counts':terms,'equations':[str(f) for f in out]}
blob=gzip.compress(json.dumps(data,indent=2).encode(),mtime=0)
assert len(blob)<2000000
Path(path+'.json.gz').write_bytes(blob)
print('exported',path,'equations',len(out),'variables',len(vv),'terms',terms,flush=True)
print('Only denominator guard eta*nu != 0. All first-order and geometry-pivot strata retained.',flush=True)
