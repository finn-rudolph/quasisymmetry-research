# A ruled-out singular meridional mode ansatz

An inverse search tested a complex, rotation-invariant mode with meridional
physical components `(a,i a)`, allowing arbitrary toroidal twist. This
polarization includes possible essential functions of one meridional null
coordinate. It gives no nonzero mode on a real elliptic tokamak near the
axis, even on a patch excluding the axis. The conjugate polarization follows
by conjugation. This is a restricted ansatz and is not needed for the
continuation result.

Indeed put `u=R-rho+i z`, `v=R-rho-i z`, `p=s_u`, `q=s_v` with normalized
flux `s`. Divergence forces `a=H(u)/R` locally. The toroidal strain equation
from `axis_spectrum.md` with angular exponent zero gives

    (4R H'/H-2)q²+2pq=-1.

For physical toroidal component `R eta` the two other strain equations give

    eta_v=-i q H/R³,         eta_u=4i q H'/R²+i(p-2q)H/R³.

Their crossed derivatives, followed by elimination of `H'/H` and `s_uv`
using the preceding algebraic equation and its `v` derivative, give

    R s_vv=-5q/4+q²(q-p).

Reality of `s` supplies the swapped equation `R s_uu=-5p/4+p²(p-q)`.
All identities extend to the axis as analytic identities on the flux alone.
In particular the Hessian is round there (`s_uu=s_vv=0`). Write the two
right sides as `B,A` respectively, `h=R s_uv`, `X=R partial_u`,
`Y=R partial_v`, `[X,Y]=(Y-X)/2`. Apply the commutator to `p,q` to obtain
`Xh=U=A_p h+A_q B+(h-A)/2` and `Yh=V=U(q,p,h)`. Thus the commutator
on `h` requires `C=XV-YU-(V-U)/2=0`. The recorded exact polynomial
calculation gives

    XC|(p=q=0)=h(256h²+5)/32.

At a real round elliptic axis `h` is real nonzero. This contradiction
excludes the ansatz. See `check_null_mode.py` and `check_null_mode.txt`.
