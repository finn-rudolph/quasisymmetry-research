"""Export all exact-Q X29/X27 characteristic-zero lift jobs, without solving.
Python entry only via swarm/sw run X34 locally. On the cluster use its Python.
"""
import importlib.util,sys
from pathlib import Path
spec=importlib.util.spec_from_file_location('sorted_lift','swarm/X34/x29/sorted_lift.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
jobs=[('x27_generic','swarm/X27/runs/inv_loc_Q_L11.json'),
      ('a0_line','swarm/X29/runs/a0_s_Q_L11_compact.json'),
      ('h0_Wm2','swarm/X29/runs/restart_h0_redundant_reduced.json')]
jobs += [(f'random{i}',f'swarm/X29/runs/random{i}_Q_L11.json') for i in range(1,7)]
for tag,model in jobs:
 assert Path(model).exists()
 sys.argv=['sorted_lift',model,'--tag','cluster_'+tag,'--prime','0','--export-only']
 m.main()
