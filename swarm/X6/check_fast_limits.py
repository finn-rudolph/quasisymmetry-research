import runpy,sys
from fast_limits import get
ob=runpy.run_path('swarm/X6/certify_limits.py',run_name='__main__')
data=ob['ob'];ans=get(data['Afull'],data['Bc'],data['lay'],seed=6121)
assert ans['rankA']==ob['rank'](ob['A']) and ans['rankQ']==ob['rq']
assert ans['foundE']==ob['rd'] and ans['intersection']==0 and ans['augmented_rank']==472 and ans['certified']
print('FAST CHECK PASSED',ans,flush=True)
