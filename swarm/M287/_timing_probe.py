import time, runpy, sys
t=time.time()
try:
    runpy.run_path('swarm/M287/obs_order_j.py', run_name='__main__')
except SystemExit as e:
    print('exit status', e.code)
print('elapsed seconds', round(time.time()-t,2))
