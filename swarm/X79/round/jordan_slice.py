"""Exact necessary equations after fixing ell,tau,g. Only h2,V0,S1 remain free."""
import argparse
from fractions import Fraction as Q
from tilted_jordan import run,setup
from qslib import singular as S
ap=argparse.ArgumentParser()
ap.add_argument('--n',type=int,default=9)
ap.add_argument('--prime',type=int,default=0)
ap.add_argument('--ell',default='3')
ap.add_argument('--tau',default='1')
ap.add_argument('--g',default='4')
ap.add_argument('--timeout',type=int,default=15)
p=ap.parse_args()
cast,v=setup(['h','v','s'],p.prime)
vals=[cast(Q(p.ell)),v[0],v[1],v[2],cast(Q(p.tau)),cast(Q(p.g))]
W,A,Z,SS,V,rr=run(p.n,cast,vals)
print('ell,tau,g',p.ell,p.tau,p.g,'degree',p.n,'characteristic',p.prime,
      'equations',[(m,j,f.total_degree()) for m,j,f in rr if f],flush=True)
body=S.ring(p.prime,['h','v','s','u'])+S.ideal([f for _,_,f in rr if f])+'I=I,u*v-1;ideal G=std(I);'+S.emit('basis','G')
ans=S.run(body,timeout=p.timeout,max_rss_gb=2)
print(ans.summary(),flush=True)
if not ans.ok:print('NO ANSWER.',flush=True);raise SystemExit(3)
print('basis:',ans.value('basis'),flush=True)
if ans.value('basis')!='1':
    print('This stage does not exclude every initial triple in the slice.',flush=True);raise SystemExit(3)
print('PASS: no tilted Jordan translation in the entire stated slice.',flush=True)
