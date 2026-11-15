# Vacuum tower and controls

All numerical searches here are in the stellarator-symmetric class, with B0=1 and
psi=r^2/2, using P2's rotating Cartesian frame and coefficients. The vacuum specialization is
I=0, p'=0, beta=0, G=G0>0 constant. E5 then vanishes identically. A residual zero
of P_N imposes quasisymmetry through order N-1; it is only a finite formal expansion.

## Residual compression

For QS data, E1 at r^k has theta degree <=k+1 and toroidal degree <=2nf;
E2 and E3 have theta degree <=k and toroidal degree <=2nf;
E4 has theta degree <=k+1 and toroidal degree <=3nf. Their theta parity is
respectively k+1,k,k,k+1. The inverse B^2 series has no toroidal dependence,
so it does not increase these toroidal degrees. Under (theta,phi)->(-theta,-phi),
E1 is odd and E2,E3,E4 are even on stellarator-symmetric data. This follows by
applying diag(1,-1,-1) to x, with an extra minus for theta/phi derivatives;
the rotation generator in x_phi respects the same rule.

Project each residual onto the indicated products of unit-L2 real Fourier bases
(1,sqrt(2)cos,sqrt(2)sin), keeping its symmetry parity. The projection is an
isometry because these polynomials have exactly this finite support and the
uniform grids integrate their squared products exactly: ntheta=2(N+3)+1 and
nphi=6nf+3. Parseval therefore gives exactly P2's full-grid squared residual
norm (excluding the identically zero E5). This also applies to directional
derivatives along the symmetric parameter space. No residual equations are
relaxed. For non-QS B used in first-order validation, the toroidal support bound
is enlarged; only P2 is used in this mode.

`validate_projection.py` checks these identities on randomly perturbed vacuum
states at N=2,3,4,5 and checks a doubled phi grid. Norm and directional-norm
relative differences are <=4.5e-16; coefficient differences <=2.4e-15.

## Exact circular control (resonant; not a candidate)

Put u=r cos(theta), v=r sin(theta), R=1+a u, Z=-Rv/a, phi=phi, with a!=0.
In cylindrical coordinates the magnetic field is B=e_phi/R. This is vacuum
away from R=0. The toroidal coordinate derivative is x_phi=R e_phi,
so Dx=x_phi when iota=0. Let G=1, I=beta=0 and B=1/R.
Then Dx.x_r=Dx.x_theta=0 and Dx.x_phi=R^2=G^2/B^2.
Since R_u=a and Z_v=-R/a, the coordinate determinant is
x_r.(x_theta cross x_phi)=r R^2=rG/B^2. Thus E1-E5 vanish identically.
Expanding B=(1+a r cos(theta))^-1 and x (quadratic in r) supplies an exact
formal control at every order. For sufficiently small r the surfaces are nested
tori. The field is axisymmetric and iota=0: this is a resonant Boozer control,
not a nonresonant weak-QS field with a smooth normalized symmetry field, and
not an answer to the search problem.

`circular_control.py` checks N=3,4,5 and then starts the solver at iota=.3.
It returns |iota|<=1.7e-16 in one Newton step and residual<=1.7e-15.
