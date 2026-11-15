"""Sequential bounded algebra probes; one external heavy process at a time.

Run through swarm/sw run X30 with sufficient SW_TIMEOUT. Each child is the
local algebra executable; Python stays in this already-pinned interpreter.
"""
import argparse,contextlib,json,runpy,sys,time
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('charts',nargs='*',default=['exception2','pivotchart','z0','generic_h'])
ap.add_argument('--seconds',type=int,default=90);a=ap.parse_args()
sources={'exception2':'scope_exception2_system','pivotchart':'scope_pivotchart_system',
         'z0':'scope_z0_system','generic_h':'generic_h','torsion':'scope_torsion_reduced_system',
         'exception1':'scope_exception1_system','raw':'scope_eta_mode2_e2'}
rows=[];start=time.time()
for chart in a.charts:
 source='swarm/X30/runs/'+sources[chart]+'.ms'
 for p in (32003,65521,0):
  prefix='swarm/X30/runs/probe_'+chart+'_p'+str(p)
  seconds=a.seconds if p else min(a.seconds,45)
  print('BEGIN',chart,p,'cap',seconds,flush=True)
  sys.argv=['solve_local.py',source,'--prime',str(p),'--seconds',str(seconds),'--prefix',prefix]
  with open(prefix+'_driver.txt','w') as stream,contextlib.redirect_stdout(stream),contextlib.redirect_stderr(stream):
   runpy.run_path('swarm/X30/solve_local.py',run_name='__main__')
  status=json.loads(Path(prefix+'.status.json').read_text());answer=Path(prefix+'.answer.txt')
  ans=answer.read_text() if answer.exists() else ''
  unit=status['rc']==0 and '#length of basis:      1 element' in ans and '\n[1]:' in ans
  status.update(chart=chart,unit_reported=unit);rows.append(status)
  Path('swarm/X30/runs/probe_charts_summary.json').write_text(json.dumps(rows,indent=2))
  print('END',chart,p,'rc',status['rc'],'unit',unit,'seconds',round(status['seconds'],3),flush=True)
  # Two primes are attempted even after a timeout; Q follows only a completed
  # finite-field result, so an enormous failed modular calculation is not
  # blindly repeated over the rationals.
  if p==65521 and status['rc']!=0:break
print('ALL_COMPLETE',time.time()-start,flush=True)
