"""Audit the saved exact mixed-pencil certificate; no floating point.

To regenerate the minors first run pencil_analyze.py, pencil_minors.py.
This checks denominators, exact Q point equations and matrix ranks,
then replays the short Q-reduction and F_p Hilbert certificate in Singular.
"""
import json,re,subprocess,time
from pathlib import Path
from fractions import Fraction as F
from flint import fmpq,fmpq_mat
T=time.time();p=32003
D=json.loads(Path('swarm/X19/runs/pencil_minors.json').read_text())
assert len(D['minors'])==25
for x in D['minors']:
 for denominator in re.findall(r'/([0-9]+)',x['poly']):assert int(denominator)%p
names=','.join(f'p{i+1}' for i in range(len(D['minors'])))
setup=[f'poly p{i+1}={x["poly"]};' for i,x in enumerate(D['minors'])]
candidate=['ring r=0,(a,b,c),dp;','option(redSB);',*setup,f'ideal I={names};',
 'ideal K=13095*b^2+249340*a-278976*b,7275*a*b-142480*a-8603*b,36375*a^2-107335*a+44244*b,c-1;',
 'ideal G=std(K);','print("CANDIDATE_GB");print(G);',
 'print("ALL_MINOR_REMAINDERS");print(reduce(I,G));',
 'print("INFINITY_REMAINDERS");print(reduce(I,std(ideal(c,b-1,120*a-23))));','quit;']
hilbert=['ring r=32003,(a,b,c),dp;','option(redSB);',*setup,f'ideal I={names};','ideal G=std(I);',
 'print("PROJECTIVE_DIM");print(dim(G));','print("PROJECTIVE_MULT");print(mult(G));',
 'print("HILBERT_2");print(hilb(G,2));','quit;']
for name,lines in [('pencil_verify_candidate',candidate),('pencil_hilbert',hilbert)]:
 Path(f'swarm/X19/{name}.sing').write_text('\n'.join(lines)+'\n')
P=json.loads(Path('swarm/X19/runs/pencil_L11.json').read_text());Bs=[fmpq_mat([[fmpq(x) for x in row] for row in block]) for block in P['blocks']]
checks=[]
for w,expected in [([0,0,1],19),([fmpq(23,120),1,0],19),([fmpq(2,3),fmpq(40,9),1],18),([1,0,0],20)]:
 M=sum((Bs[i]*w[i] for i in range(3)),fmpq_mat(Bs[0].nrows(),Bs[0].ncols()))
 rank=M.rref()[1];assert rank==expected;checks.append({'direction':list(map(str,w)),'rank':rank})
# Gaussian-rational arithmetic, represented by pairs.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(t,x):return (t*x[0],t*x[1])
a=(F(31,15),-F(24,5));b=(F(184,9),F(14,3))
for q in [add(add(scale(13095,mul(b,b)),scale(249340,a)),scale(-278976,b)),add(add(scale(7275,mul(a,b)),scale(-142480,a)),scale(-8603,b)),add(add(scale(36375,mul(a,a)),scale(-107335,a)),scale(44244,b))]:assert q==(0,0)
outputs={}
for name in ['pencil_verify_candidate','pencil_hilbert']:
 r=subprocess.run(['taskset','-c','0-5','timeout','60','Singular','-q',f'swarm/X19/{name}.sing'],text=True,capture_output=True,check=True)
 assert '?' not in r.stdout and 'error' not in r.stdout.lower(),r.stdout
 Path(f'swarm/X19/runs/{name}.txt').write_text(r.stdout+r.stderr)
 outputs[name]=r.stdout
qout=outputs['pencil_verify_candidate'];qparts=qout.split('ALL_MINOR_REMAINDERS\n')[1].split('INFINITY_REMAINDERS\n')
for part in qparts:assert re.sub(r'[0,\s]','',part)==''
assert 'PROJECTIVE_DIM\n1\n' in outputs['pencil_hilbert']
assert 'PROJECTIVE_MULT\n4\n' in outputs['pencil_hilbert']
h=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,-6,-30,-54,-77,0]
assert ','.join(map(str,h)) in outputs['pencil_hilbert'] and sum(h)==4
rec={'exact_Q_point_and_rank_checks':checks,'minor_count':25,'denominator_units_prime':p,'hilbert_numerator':h,'projective_dimension':0,'projective_degree_bound_over_Q':4,'distinct_Qbar_candidates':4,'real_candidates_for_full_mixed_rank_drop':3,'seconds':time.time()-T}
Path('swarm/X19/runs/pencil_certificate.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec),flush=True)
