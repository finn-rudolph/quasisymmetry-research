# Spatial normalization and the stage10 objective

LEMMA (algebraic). Let chi and u be finite jets, B=grad chi, and s>0.
Define chi_s(x)=chi(s*x)/s and u_s(x)=u(s*x). Then B_s(x)=B(s*x),
B_s(0)=B(0), u_s(0)=u(0), and the coefficient at level L of every retained
witness residual is multiplied by s^(L-1). Here level L means degree L-2
for div u and [u,B], and degree L-1 for u.B-1. Also
h_s=||Hess chi_s(0)||=s*h, where h=||Hess chi(0)||.

Proof. The chain rule gives div u_s(x)=s*(div u)(s*x) and
[u_s,B_s](x)=s*[u,B](s*x). A homogeneous monomial of degree L-2 therefore
gets factor s*s^(L-2)=s^(L-1). The dot residual is
u(s*x).B(s*x)-1, so its degree L-1 coefficient gets the same factor.
The harmonic equation is preserved by the chain rule. Finally
Hess chi_s(0)=s*Hess chi(0). QED.

Consequently stage9 zeros are preserved under this dilation, and for any
fixed row-weight matrix W10 the normalized stage10 objective

    Phi = ||W10 * F10||_2^2 / (2*h^18), h>0,

is invariant under s. The search on h=1 evaluates precisely this quotient
objective. A positive local minimum for Phi cannot be removed by uniformly
shrinking all derivatives: the division by h^18 cancels that effect. Any
other smooth transversal to the same dilation orbits gives the identical
local minimum question if Phi is kept as the objective. This is coordinate
invariance of that question, not evidence that a minimum has been found,
and not robustness to changing the relative equation weights themselves.

The U diagnostics scale as G_s=s*G and E_s=s^3*E, where
E=|grad F cross grad G|. Thus |G|/h and E/h^3 are also invariant under this
dilation. The numerical guards in the h=1 slice are guards on these ratios.
Killing-matrix singular ratios depend on the length convention used to scale
translations relative to rotations; the h=1 convention fixes that choice.
Nonexistence of a Killing generator is unchanged by dilation.
