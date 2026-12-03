# Inverse equations for a centred angular shear on a tilted axis

Consider an angular eigenmode with real nonzero exponent, vanishing axis
value and non-Killing first jet. X26 axis_conditions.md (19)-(20) forces
the exponent to be `-2b_phys` in unit-radius normalized-flux coordinates.
The meridional mode then starts with `A_1=0`, `Z_1=x` after normalizing
its shear. Indeed the first derivatives at the axis, except `Z_x`, vanish
by X26 (19), and uniqueness of a zero-value mode with prescribed shear
permits a real normalization. This is a distinct local sector with
nonperiodic toroidal angle dependence. The following are necessary
algebraic conditions for it.

Write `W=int dpsi/I(psi)=d w`, `Hess w=[[ell,beta],[beta,1]]`, `g=d²`,
`l=-2 beta`, so `lambda=d l`. The permitted open real set has `g>0`,
`ell>beta²`, `beta!=0`, normalized `V0!=0`. The normalized profile
coefficients in `inverse/axis.md` are rescaled by `d^(k-1)` at degree k.
With `q=w_x,r=w_y`, `S=S(w)`, `V=V(w)`, use

    Delta w = q/R - S(1+g(q²+r²)) - V(R²-1-g(q²+r²)).

Put `T=q(A_y+Z_x)-2rA_x`, `U=-r(A_y+Z_x)+2qZ_y`,
`N=r²A_x-qr(A_y+Z_x)+q²Z_y`. The first-order mode equations give

    A_x=(1+g l²)A/R-g l T+g R N_x,
    A_y=g l² Z/R-g l U+g R N_y,   Z_y=-A_x-g N.

Crossed derivatives of A yield the necessary equality

    0=T_y-U_x+(1+g l²)U/R-g l N_y+l Z_x/R-l(2+g l²)Z/R².

At degree `m-2` of this last equation the fresh part is

    2 (w_m)_xy+(m-1)(m-2)[beta x^(m-2)+x^(m-3)y] h,

where `h=[x^(m-1)] Z`. This specializes the columns of `inverse/axis.md`.
First integrate the crossed derivative in both directions leaving both
pure powers zero. The new h contributes to w_m the polynomial

    -(m-2) beta x^(m-1)y/2 -(m-1) x^(m-2)y²/4.

In the degree `m-2` GS residual the other new column is `x^e w_2^k`
times `1` or `2` for even and odd m respectively (`k=floor((m-2)/2)`,
`e=m mod 2`). The h column is the Laplacian of the preceding polynomial.
The as yet unset pure powers of w_m eliminate the y-degree 0 and m-2
coefficients. The other slots are y-degrees `1,...,m-3`.

At m=3 there are no interior slots, giving two free numbers `h2,V0`.
At m=4 the y-degree 1 slot fixes h via its `-6 beta` coefficient; `S1`
is free. At m=5 the two h entries are `-18 beta,-6` and the profile
entries `2 beta,1`, with determinant `-6 beta`. For m>=6 the profile
has nonzero coefficient at y-degree m-3, proportional to beta for even
m and a nonzero integer power of 1/2 for odd m. The h column vanishes
there. After fixing the profile, the y-degree 2 slot fixes h, whose
coefficient there is `-(m-1)(m-2)(m-3)/4`. Every division is by a
nonzero rational number or a power of beta.

Thus there are only six free scalars `ell,h2,V0,S1,beta,g`. The unused
interior slots give `1,2,3,4` necessary polynomials at m=6,7,8,9
respectively. The generator `tilted_shear.py` uses exact polynomial
arithmetic and checks the original strain and GS through the last freely
solvable degree at a separately evaluated rational input. Its reported
polynomial counts and calculation evidence are in the adjacent output
files when available. The recursion does not assert existence of an
analytic solution from a truncated root.
