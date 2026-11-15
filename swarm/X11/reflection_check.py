"""Numerical sanity check of the proved reflection involution, not a proof."""
from unit_chart import *
S=unit_mk(11,.3);y=load_vec('swarm/X11/runs/pin_curve_coefficients.txt')
z=reflect_unit(S,y);A=S.A
l1=A.monos[:S.n1,2];l2=A.monos[:S.n2,2]
sign=(-1.)**np.r_[l1,l1,l2,l2+1,l2+1]
Fy=np.asarray(S.residual(jnp.asarray(y)));Fz=np.asarray(S.residual(jnp.asarray(z)))
es=lambda v:float(A.d(S.e_series(S.parts(jnp.asarray(v))),2)[0])
my=magnetic_metrics(y,S);mz=magnetic_metrics(z,S)
rec=dict(residual_sign_error=float(np.linalg.norm(Fz-sign*Fy)),
    involution_error=float(np.linalg.norm(reflect_unit(S,z)-y)),
    es=[es(y),es(z)],rank=[low_metrics(S,y),low_metrics(S,z)],
    K4=[my['physical'][4]['ratio'],mz['physical'][4]['ratio']])
(OUT/'reflection_check.json').write_text(json.dumps(rec,indent=2))
print(json.dumps(rec),flush=True)
