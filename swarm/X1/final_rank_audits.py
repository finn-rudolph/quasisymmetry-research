import runpy,time
t=time.monotonic()
for script in ('more_ranks.py','inflection_audit.py','rank_planar_stratum.py'):
    print('AUDIT',script,flush=True)
    runpy.run_path('swarm/X1/'+script,run_name='__main__')
print('ALL AUDITS DONE seconds',time.monotonic()-t,flush=True)
