"""New third-order transforms on the parent's high-precision closed D=1 axes."""
import json
from pathlib import Path
import sympy as s
import mpmath as mp
import numpy as np

mp.mp.dps=60
d=json.loads(Path('swarm/X31/runs/pressure_frequency_solutions.json').read_text())
A,J,nu,om=s.symbols('A J nu om')
H=s.cancel(s.sympify(d['residuals'][0])/nu)
coef=s.Poly(H,nu).all_coeffs()
getcoef=s.lambdify((A,J,om),coef,'mpmath')
profiles={k:s.lambdify((A,J,om,nu),s.sympify(v),'mpmath')
          for group in ['Q2','Q3'] for k,v in d[group].items()}
out=[]
for geom in json.loads(Path('swarm/X31/runs/closure_mp.json').read_text()):
    av,jv,ov=[mp.mpf(geom[k]) for k in ['A','I2','nu']]
    coeff=getcoef(av,jv,ov)
    seeds=np.roots([float(c) for c in coeff])
    roots=[]
    for seed in seeds:
        if abs(seed.imag)>1e-7:
            continue
        fun=lambda x:mp.polyval(coeff,x)
        root=mp.findroot(fun,mp.mpf(float(seed.real)),solver='newton')
        if any(abs(root-r)<mp.mpf('1e-40') for r in roots):continue
        roots.append(root)
    print('rho',geom['rho'],'real transforms',len(roots),flush=True)
    for nv in sorted(roots):
        assert abs(nv)>mp.mpf('1e-20') and abs(nv-ov)>mp.mpf('1e-20')
        vals={k:mp.nstr(f(av,jv,ov,nv),55) for k,f in profiles.items()}
        entry={'rho':geom['rho'],'A':str(av),'omega':str(ov),'J':str(jv),
               'nu':mp.nstr(nv,55),'I2':mp.nstr(jv+(nv-ov)*av,55),
               'profiles':vals,'H_over_nu_residual':mp.nstr(mp.polyval(coeff,nv),8),
               'H_over_nu_derivative':mp.nstr(mp.polyval([coeff[i]*(len(coeff)-1-i) for i in range(len(coeff)-1)],nv),20),
               'transform_per_axis_turn':mp.nstr(nv*mp.mpf(geom['length'])/(2*mp.pi),30)}
        out.append(entry)
        print(' nu',entry['nu'],'nu/omega',mp.nstr(nv/ov,15),
              'I2',entry['I2'],'pp',vals['pp'],'H',entry['H_over_nu_residual'],flush=True)
Path('swarm/X31/runs/pressure_closed_branches.json').write_text(json.dumps(out,indent=2))
