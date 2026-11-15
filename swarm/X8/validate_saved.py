"""Independent larger angular grid and geometry checks of saved terminal data."""
import sys
import json
import pickle
import numpy as np
from vacuum_tower import TerminalTower, VacuumTower, load, metrics

for fn in sys.argv[1:]:
    raw=pickle.load(open(fn,'rb'))
    a=raw['meta']['args']
    cls=TerminalTower if a.get('terminal') else VacuumTower
    p=load(fn)
    pr=cls(a['N'],a['nf'],nfp=a['nfp'])
    high=cls(a['N'],a['nf'],nfp=a['nfp'],oversample=2)
    r=np.array(pr.residual(p)); rh=np.array(high.residual(p))
    m=metrics(high,p)
    g=high.axis_geometry(p)
    axis=np.array(high.F)@np.array(p['x'][0][0])
    tangent=np.array(high.F)@g['c1']
    radius2=axis[:,0]**2+axis[:,1]**2
    azimuth_rate=(axis[:,0]*tangent[:,1]-axis[:,1]*tangent[:,0])/radius2
    report=dict(file=fn,N=a['N'],nf=a['nf'],F=float(np.linalg.norm(r)),
                double_grid_F=float(np.linalg.norm(rh)),grid_difference=float(np.linalg.norm(r-rh)),
                iota=m['iota'],eta=m['eta'],section_jac_min=m['section_jac_min'],
                kappa_min=m['kappa_min'],tau_max=m['tau_max'],speed_var=m['speed_var'],
                maxcoef=m['maxcoef'],iota_all=m['iota_all'],
                axis_cylindrical_radius_min=float(np.sqrt(radius2.min())),
                axis_azimuth_derivative_min=float(azimuth_rate.min()))
    assert report['grid_difference']<1e-10
    print(json.dumps(report),flush=True)
