Last updated 2026-11-21 14:40 by X39 (Codex, symbolic-structure subagent)

# All-stage image work

Status: deriving an explicit constant-symbol right inverse in a symbolic harmonic degree. No all-stage PDE identity is claimed yet.

## Finite algebra for an indeterminate degree

Put t=x+iy, w=x-iy. A high-degree positive harmonic branch and its corrections can be represented as a finite sum of t^(N+a) w^b z^c, with N indeterminate and fixed integer shifts a,b,c. Background coefficients have degree at most four. Differentiation and multiplication by this background preserve this finite-shift form. The negative branch is its complex conjugate with t,w interchanged.

The planar Laplacian has a rational right inverse on each branch monomial:

    Delta_2^(-1)(t^(N+a) w^b) = t^(N+a+1) w^(b+1) / (4(N+a+1)(b+1)).

The y derivative also has a finite right inverse because b is bounded:

    d_y^(-1) = (1/i) sum_{j=0}^b d_t^(-(j+1)) d_w^j.

Applying i(d_t-d_w) telescopes. All possible denominator roots in N must be listed, and low degrees excluded by them must be checked separately. This is an identity computation with N indeterminate, not interpolation.

## Explicit symbol completion

Let R_i be the desired right-hand side of the three symbol bracket equations, and R_0 that of the dot equation. At B0=u0=e_z the equations are

    d_z d_i X - d_z v_i = R_i,   v_z+d_z X=R_0,
    Delta X=0, div v=0.

Set T=(R_z+d_z R_0)/2, integrate Xp=d_z^(-2)T, and add planar F+z K. Choose Delta_2 F=-T|z=0 and Delta_2 K=-(d_z T)|z=0; the remaining Laplacian coefficients are compatibility conditions to check. Set v_z=R_0-X_z and v_i=X_i-integral_z R_i+C_i for i=x,y, where div_2 C=R_z|z=0. A possible C is grad_2 Delta_2^(-1)(R_z|z=0). Direct substitution checks all equations.

The first response of X0 may leave a z-free next-stage obstruction Phi. Add a level-(N+1) stream with potential psi=-Delta_2^(-1)d_y^(-1)Phi/2 before taking the second response. This uses the exact first transfer T(stream psi)=2d_y Delta_2 psi.

## Scope

Even an all-stage five-column identity does not show that these columns exhaust the full fibre. A separate induction must specify which lower jet is fixed, that the top-level symbol is onto the z-free rows, and that no older persistent direction remains. The rank-four five-column block alone does not rule out older directions without a starting-fibre statement and compatibility induction.

## Generic sliding-fibre exhaustion: precise statement and argument

There is a simpler local statement than an induction over a fixed low-order base. For L>=9, fix all levels <=L-4 at an invariant crossing jet with hgs nonzero, and assume the fibre of stage-(L-1) solutions over that truncation is nonempty. Put n=L-3. Quotient the fibre direction space by the unrestricted top symbol at level n+2=L-1. Then its dimension is five: four level-(n+1) directions in ker T_(n+2), and one persistent level-n direction F_n=(2h+s)G_n-s SH_n with its completion.

The direction equations are affine. The bracket/dot equations at stage k have quadratic level sums k+1. Two varying levels >=L-3 cannot occur through stage L-1 when 2(L-3)>L, valid L>=7. Phi_(L-4) has cubic level sum L+2; two varying levels and a third level >=1 have sum >=2L-5>L+2 for L>=8. Thus Phi itself is affine on this fibre for L>=9.

At level n the direction starts in the symbol K_n. Extending one level forces the first transfer T_(n+1) to vanish. Its image is entirely z-free, and its stream part 2d_y Delta_2 is onto the odd planar rows; its invariant kernel has dimension four, represented by G, SH, SB, K. At the next step the z-type images of these four directions have rank three: G and SH are proportional to z Re(zeta)^(n-3), SB is a nonzero multiple of z x^(n-3), and K has nonzero harmonic z^2 leading term. These three are independent when hgs!=0 and n>=6. Their kernel is precisely the line F_n. Its remaining z-free residual can be killed by a level-(n+1) stream. Once this is done, the level-(n+1) choices differ by ker T_(n+2), dimension four, and all remaining choices are the top symbol. Hence the reduced fibre has dimension 1+4.

This argument requires the all-stage first- and second-generation transfer formulas, but not the third-generation CF formula. The first transfer and the G/SH/SB terms have existing hand proofs; K's leading z^2 term is the outstanding symbolic-N check. The argument is about the sliding projection Z_(L-1)->Z_(L-4). It does not identify a fibre over fixed levels <=6 for all L; those fibres acquire lower compatibility conditions.

The explicit symbol inverse above supplies all-stage sufficiency without relying on M18's finite rank checks: if div R=0 and Delta(R_z+d_z R_0)=0, then T is harmonic. Consequently Delta_2 integral_z^2 T = -T+T|0+z(d_zT)|0, so the chosen F,K make X harmonic. Also R_z+integral_z(div_2 R)=R_z|0; the chosen C makes div v=0. Direct substitution proves the bracket and dot equations. These are precisely the automatic divergence syzygy and scalar compatibility condition at a crossing.
