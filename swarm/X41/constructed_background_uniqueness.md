Last updated 2026-11-23 01:00 by X41 (Codex)

# Unique constructed background at every exceptional parameter pair

The constructed stage11 incidence has exactly one lower symmetric background
at each of its1612 parameter pairs. Its coordinates are the explicit RUR of
`rational_rur.md`; the top a8 coordinate remains free. This strengthens the
parameter count in `constructed_norm_completeness.md`. It does not exclude
noncandidate backgrounds at the same parameters or elsewhere in full Gamma11.

## Proof from the reduced norm parameter scheme

Work over an algebraically closed characteristic-zero field. All constructed
failure parameters belong to g(6h+g)(2h-g)!=0 and h!=0, by the previously checked
boundary exclusions. The F/G algebra A is finite free of rank9 there, with the
explicit basis in `candidate_free_basis.md`. Let H1,H2 be its two genuine
stage11 obstruction classes. The determinant

    N(lambda)=det(multiplication by H1+lambda*H2)

has degree at most9. Its coefficient ideal equals the ideal of the ten values
N(0),...,N(9), by the invertible rational Vandermonde matrix. Every scalar and
parameter factor removed in the ten primitive equations is a unit at the
parameters now considered, so those equations generate the same local ideal.

The independently checked length argument proves this parameter ideal reduced
at each of its806(r,z) points. The map(h,g)->(r=g/h,z=h^-2) is etale on h!=0;
therefore after pullback it is the maximal ideal m at each of the1612(h,g)
points. Complete the regular local parameter ring to S. The ideal remains mS.

The finite free algebra A over S splits into a product of finite free factors
A_i indexed by the distinct geometric backgrounds in its closed fibre.
Indeed, the closed fibre is a finite Artin algebra and hence splits into its
local factors; its idempotents lift over the complete local base. Each factor
is a direct summand of a finite free S-module and thus is free because S is
local. No assumption that the F/G fibre is reduced or etale is needed.

If a background is a common zero of H1,H2, both elements belong to the maximal
ideal of its closed Artin factor. That ideal is nilpotent. Consequently the
closed-fibre determinant of H1+lambda*H2 on this factor is the zero polynomial,
so every coefficient of the corresponding factor N_i(lambda) belongs to mS.

If two distinct backgrounds were common zeros, the product decomposition
N=product_i N_i would imply that every coefficient of N belongs to(mS)^2.
This contradicts the already proved coefficient ideal mS, since mS is the
nonzero maximal ideal of a regular local ring and mS!=(mS)^2. There is at most
one background. The explicit RUR supplies one, so it is the unique one.

The four-core source Jacobian is nonzero at the certified37-adic seed and
therefore at every RUR conjugate. Thus the finite constructed four-core
incidence is reduced at all of these unique points. With the exact regular
reconstruction and top-coordinate product, this describes its full lower
background support and its local reduced structure.

## Consequence for the T branch

The exact native-rational evaluation in `runs/rur_seed_TE.json` gives T=28 and
E=13 modulo37 at(A,B,r,z)=(13,33,19,1). Their denominators are37-units. Thus T
and E are nonzero at the corresponding characteristic-zero point and at all
its Galois conjugates. The irreducibility and seed identification are already
independently checked in `rur_galois_audit.md`.

Every constructed stage11 background therefore avoids T=0 (and E=0). On any
separately exact T-chart representation offsets=delta*pi, a solution with
delta=0 would be a constructed stage11 background on T=0, which is impossible.
If the chart has already made Q a unit and its scalar row forces delta=-L/Q,
actual full solutions must have L nonzero on their own background factor.
One need not invert Norm(L), since zeros of L on unrelated cubic sheets do
not exclude a full solution on another sheet. Such sheets must be filtered
factor by factor, or retained in the common-zero algebra.

Status: independent proof and native-rational seed audit PASSED; see
`constructed_background_audit.md` and `runs/check_constructed_background.json`.
