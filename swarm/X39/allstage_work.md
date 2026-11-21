Last updated 2026-11-21 14:51 by X39 (Codex, symbolic-structure subagent)

# All-stage image work

Status: all five canonical column identities checked exactly with the harmonic degree N indeterminate. No process is running. Evidence: exact, unrefereed; `allstage_symbolic.py`, `runs/allstage_symbolic.txt` (9.14 seconds). This is not interpolation in N.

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

There is a simpler local statement than an induction over a fixed low-order base. For L>=9, fix all levels <=L-4 at an invariant crossing jet with hg nonzero, and assume the fibre of stage-(L-1) solutions over that truncation is nonempty. Put n=L-3. Quotient the fibre direction space by the unrestricted top symbol at level n+2=L-1. Then its dimension is five: four level-(n+1) directions in ker T_(n+2), and one persistent level-n direction F_n=(2h+s)G_n-s SH_n with its completion.

The direction equations are affine. The bracket/dot equations at stage k have quadratic level sums k+1. Two varying levels >=L-3 cannot occur through stage L-1 when 2(L-3)>L, valid L>=7. Phi_(L-4) has cubic level sum L+2; two varying levels and a third level >=1 have sum >=2L-5>L+2 for L>=8. Thus Phi itself is affine on this fibre for L>=9.

At level n the direction starts in the symbol K_n. Extending one level forces the first transfer T_(n+1) to vanish. Its image is entirely z-free, and its stream part 2d_y Delta_2 is onto the odd planar rows; its invariant kernel has dimension four, represented by G, SH, SB, K. At the next step the z-type images of these four directions have rank three: G and SH are proportional to z Re(zeta)^(n-3), with coefficient vector (s,2h+s), which is nonzero when h!=0. SB is a nonzero multiple of z x^(n-3), and K has nonzero harmonic z^2 leading term. These three are independent when hg!=0 and n>=6. Their kernel is precisely the line F_n. Its remaining z-free residual can be killed by a level-(n+1) stream. Once this is done, the level-(n+1) choices differ by ker T_(n+2), dimension four, and all remaining choices are the top symbol. Hence the reduced fibre has dimension 1+4.

This argument requires the all-stage first- and second-generation transfer formulas, but not the third-generation CF formula. The first transfer has an existing hand proof, and the G/SH/SB/K formulas are now checked with N indeterminate. The argument is about the sliding projection Z_(L-1)->Z_(L-4). It does not identify a fibre over fixed levels <=6 for all L; those fibres acquire lower compatibility conditions. It covers s=Omega0=0 when hg!=0: the five-dimensional reduced fibre remains the same, although its next obstruction image has rank three. At h=0 the preceding rank-three transfer fails and this proof does not apply.

The explicit symbol inverse above supplies all-stage sufficiency without relying on M18's finite rank checks: if div R=0 and Delta(R_z+d_z R_0)=0, then T is harmonic. Consequently Delta_2 integral_z^2 T = -T+T|0+z(d_zT)|0, so the chosen F,K make X harmonic. Also R_z+integral_z(div_2 R)=R_z|0; the chosen C makes div v=0. Direct substitution proves the bracket and dot equations. These are precisely the automatic divergence syzygy and scalar compatibility condition at a crossing.

## Exact indeterminate-N verification of CF

The coefficient domain is Q(i)(N)[h,g,s,a0,a1,a2,a3,c0,c1,c2,c3,c4]. N is an indeterminate, not an integer substituted by the script. The low background is the same general invariant four-jet used in the referee engine; that engine checks its equations through level four before it is converted to t,w coordinates. The script does not use its level-completion solver for any high level.

Set N=L-3=m+4. For X0 the positive branch of its initial direction is

    chi=(2h+s)t^N/(2i),  stream potential=-s t^N/2.

The explicit symbol inverse gives the level-(N+1) response. A stream correction kills the entire previous Phi, and the inverse then gives the level-(N+2) response. Every symbol bracket, dot, Laplace and divergence residual is checked exactly. The final z-type Phi has six positive-branch monomials. Every coefficient equals the corresponding coefficient of

    p_X D_m + c_C C_m + c_A A_m,
    p_X=(8/3)hs N(N-1)(N-2)(N-3),

with D,C,A as in `structure.md` (CF); c_C and c_A are real rational functions of N with polynomial low-jet coefficients. Thus adding the conjugate branch gives the asserted real invariant column. The coefficient p_X is nonzero under hgs!=0 and N>=6.

The same inverse, with one response, verifies the K column as

    p_K C_m + k_A A_m,   p_K=8h N(N-1)(N-2),

and the G and SH columns as

    8s(N+1)N(N-1) A_m,
    8(2h+s)(N+1)N(N-1) A_m.

For SB, the script switches to Cartesian high branches x^(N+a)y^b z^c and uses a finite Neumann inverse for the planar Laplacian (the y degree is bounded). It checks

    SB -> -g(N+1)N(N-1) B_m.

These are polynomial identities in all background parameters and rational identities in N. The only possible N-poles introduced by the explicit inverses are -1,0,1,2 (printed by the script); in particular none occurs for N>=6. The raw comparison clears the hs denominator in D_m, so it does not introduce a hidden background guard. For hgs!=0 the displayed nonzero scalings and triangular supports prove equality of the five-column image with CF. After multiplication by hs, specialization gives the s=0 image as well.

The final script also checks the specialization issue explicitly. Every constructed branch monomial is polynomial when N>=6: the smallest t exponent shifts in completed X0,K,G,SH are respectively -3,-2,-1,-1, and all w,z powers are nonnegative. For each coefficient q of t^(N+a)w^b z^c, it checks conjugate(q)=epsilon*(-1)^c*q, with epsilon=-1 for chi,u_x and +1 for u_y,u_z. This is exactly the required half-turn parity after adding the conjugate t,w-swapped branch. An initial assertion compared expressions syntactically; the final assertion compares in the exact rational-function field.

This is exact computational evidence for every integer L>=9, with a written algebraic construction explaining why symbolic-N specialization is valid. It is unrefereed. Earlier independent sparse-Cartesian checks through stage 17 provide a second engine at finite integer degrees; they are not the reason for the all-stage quantifier. No nonlinear compatibility ideal or moving connection is decided by this calculation.

## Failed implementation path

The first symbolic run expanded irrelevant homogeneous products of the background before truncating Phi. It was stopped with Ctrl-C (exit130). Filtering each product by the requested homogeneous degree reduced the complete five-column verification to about nine seconds. This is a computational optimization; the defining residual is unchanged.
