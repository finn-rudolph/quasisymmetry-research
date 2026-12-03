"""Exclude the translational Jordan mode at fixed Hessian shape and every nonzero strength."""
import argparse
from fractions import Fraction as Q
from tilted_jordan import run,setup
from qslib import singular as S

ap=argparse.ArgumentParser()
ap.add_argument('--prime',type=int,default=0)
ap.add_argument('--n',type=int,default=9)
ap.add_argument('--timeout',type=int,default=90)
ap.add_argument('--ell',default='3')
ap.add_argument('--tau',default='1')
ap.add_argument('--rss',type=float,default=1.65)
a=ap.parse_args()
cast,(h,v,s,g)=setup(['h','v','s','g'],a.prime)
_,_,_,_,_,rr=run(a.n,cast,[cast(Q(a.ell)),h,v,s,cast(Q(a.tau)),g])
body=S.ring(a.prime,['h','v','s','g','u'])+S.ideal([f for _,_,f in rr if f])
body+='I=I,u*g-1;option(redSB);ideal G=std(I);'+S.emit('basis','G')
print('ell,tau',a.ell,a.tau,'all nonzero g; pressure unrestricted; characteristic',a.prime,flush=True)
ans=S.run(body,timeout=a.timeout,max_rss_gb=a.rss)
print(ans.summary(),flush=True)
if not ans.ok:
    print('NO ANSWER.',flush=True);raise SystemExit(3)
print('basis:',ans.value('basis'),flush=True)
if ans.value('basis')!='1':
    print('Stage retains some data.',flush=True);raise SystemExit(3)
print('PASS: no tilted translational Jordan mode at this shape, for ANY nonzero g.',flush=True)
