"""Grid-level numerical checks of volume.py. No projection of the diagnostics.

Run via the lane runner as in meridian.py. The optional CLI arguments select
the volume calculation.
"""
import numpy as np
from meridian import av, diff, dot, maxabs, rot
from volume import build, get_args, increments


def cartesian(x, v, t, a, Bs, Bv, Bt, Ba, sv, sa, zeta):
    det = dot(v, np.cross(t, a))
    gr = np.cross(t, a)/det
    gt = np.cross(a, v)/det
    ga = np.cross(v, t)/det
    J = np.cross(gr, Bv)+np.cross(gt, Bt)+np.cross(ga, Ba)
    F = np.cross(J, Bs)
    d = dot(gr, Bv)+dot(gt, Bt)+dot(ga, Ba)
    G = zeta*(sv*gr+sa*ga)
    return det, d, F-G, G, J


def check(model):
    m = model
    S = m.S
    h, z = m.h, m.z
    u = m.rad.integral(h)
    a = m.alpha(u)
    s = m.v+u
    zeta = S.zeta+increments(m.dzeta, u)
    beta = -m.ref.d*s**m.power-zeta*(S.Q+increments(m.dQ, u))
    y = z+m.P*u
    yp = m.rhs+m.P*h+m.Pp*u
    X = S.X+y
    v = S.Xs+yp
    t = S.T+diff(y)
    U = rot(X)+m.alpha(y)
    tt = S.Tt+diff(y, 2)
    ta = rot(t)+m.alpha(diff(y))
    tv = S.Ts+diff(yp)
    det, div, f, force, current = cartesian(X, v, t, U, t, tv+beta*(1+h)*t, tt,
                                          ta+beta*a*t, 1+h, a, zeta)
    rem = dot(tt, U)-dot(t, ta)-(zeta+beta*dot(t, t))*a
    eq = dot(tt, v)-dot(t, tv)-(zeta+beta*dot(t, t))*(1+h)
    rhs, residual, _ = m.forces(h, z)
    ratio = (m.ref.d*s**m.power+zeta*increments(m.dQ, u))/m.F
    print("minimum s_v", np.min(1+h), "max |s-v|", maxabs(u),
          "min proxy", np.min(ratio))
    print("radial/force summary at collocation nodes")
    print("   v        u          h        det-1       div        tang       norm      rhs-gt"
          "       cstr      force_abs   force_rel")
    for j in np.r_[np.arange(m.rad.deg//2,len(s),m.rad.deg),len(s)-1]:
        fields = [u,h,det-1,div,rem,eq,rhs-m.rhs,residual,f]
        print(f"{m.v[j].item(): .5f}", " ".join(f"{maxabs(x[j]):.3e}" for x in fields),
              f"{maxabs(f[j])/maxabs(force[j]):.3e}")
    for label, x, axis in (("t spectrum RHS", rhs, 2), ("alpha spectrum RHS",rhs,1),
                           ("alpha spectrum residual",residual,1), ("alpha spectrum h", h, 1)):
        z = np.fft.rfft(x, axis=axis)/x.shape[axis]
        z = np.moveaxis(z, axis, 0)
        print(label, " ".join(f"{maxabs(row):.1e}" for row in z[::4 if axis==2 else 1]))
    print("maximum force error", maxabs(f), "relative max", maxabs(f)/maxabs(force))
    print("maximum determinant error", maxabs(det-1), "maximum div error", maxabs(div))
    print("last h correction", model.last_change)


if __name__ == "__main__":
    check(build(get_args()))
