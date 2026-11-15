"""Compact geometry-growth table from series_diagnostics JSON lines."""
import json
import sys
print('nf F tau_max ||x4|| ||dphi x4|| ||dphi^3 x4|| mean_mode upper_half_fraction')
for fn in sys.argv[1:]:
    for line in open(fn):
        d=json.loads(line);g=d['geometry'][-1];n=g['derivative_norms']
        print('%2d %.9g %.6g %.6g %.6g %.6g %.5g %.5g'%
            (d['nf'],d['F'],d['tau_max'],n[0],n[1],n[3],g.get('mean_fourier_mode',-1),
             g['upper_half_norm']/n[0]))
