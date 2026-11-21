Last updated 2026-11-21 14:59 by X39 (Codex, symbolic-structure subagent)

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

For completeness, the constant symbol kernel at level n is

    chi=f(x,y)+z k(x,y),
    u=(z k_x+psi_y, z k_y-psi_x, -k),

with f,k planar harmonic of degrees n,n-1 and psi arbitrary planar degree n. Indeed the bracket gives d_z(grad chi-u)=0; combined with u_z+chi_z=0 it gives chi_zz=0, and the remaining equations give harmonicity and a divergence-free planar remainder. In the invariant sector f is odd in y, k and psi even in y. Thus the symbol dimension is floor(n/2)+3. The first transfer is z-free and

    T(stream psi)=2d_y Delta_2 psi, T(G)=0,
    T(kk(k))=8(h+s)k_xy.

The stream map is onto the odd planar polynomials of degree n-3, a space of dimension floor(n/2)-1; hence ker T has dimension four. An explicit basis is G=g(Im zeta^n), SH=stream(Re zeta^n), SB=stream(x^n), and K=kk(Re zeta^(n-1))-stream((h+s)r2 Re zeta^(n-2)). The cancellation for K follows from Delta_2(r2 Re zeta^(n-2))=4(n-1)Re zeta^(n-2). This supplies the dimension and basis used in the next paragraph.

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

These are polynomial identities in all background parameters and rational identities in N. The only possible N-poles introduced by the explicit inverses are -1,0,1,2 (printed by the script); in particular none occurs for N>=6. Passing to the normalized D_m additionally divides by p_X and therefore excludes N=3 and hs=0; N=3 is also outside the claimed range. The raw comparison clears the hs denominator in D_m, so it does not introduce a hidden background guard. For hgs!=0 the displayed nonzero scalings and triangular supports prove equality of the five-column image with CF. After multiplication by hs, specialization gives the s=0 image as well.

The final script also checks the specialization issue explicitly. Every constructed branch monomial is polynomial when N>=6: the smallest t exponent shifts in completed X0,K,G,SH are respectively -3,-2,-1,-1, and all w,z powers are nonnegative. For each coefficient q of t^(N+a)w^b z^c, it checks conjugate(q)=epsilon*(-1)^c*q, with epsilon=-1 for chi,u_x and +1 for u_y,u_z. This is exactly the required half-turn parity after adding the conjugate t,w-swapped branch. An initial assertion compared expressions syntactically; the final assertion compares in the exact rational-function field.

The G/SH/SB/K second-generation identities also specialize safely to N=5: their only possible poles are still -1,0,1,2, their completed harmonic branches have smallest t shifts at least -2, and the Cartesian SB branch has nonnegative powers at N=5 by its explicit one-response formula. This specialization gives the stage-8 second-generation rank used in the L=9 sliding-fibre argument. No all-stage X0 statement below L=9 is needed for that argument.

This is exact computational evidence for every integer L>=9, with a written algebraic construction explaining why symbolic-N specialization is valid. It is unrefereed. Earlier independent sparse-Cartesian checks through stage 17 provide a second engine at finite integer degrees; they are not the reason for the all-stage quantifier. No nonlinear compatibility ideal or moving connection is decided by this calculation.

## Why beta alone is the x-transfer defect

Set C=4alpha+30E-4beta, using the symbols of CF. Then

    c_m=beta+C/(m+1),
    c_m r2 R_m = beta r2 R_m + 4C Delta_2^(-1)R_m,
    Delta_2^(-1)R_m := r2 R_m/(4(m+1)).

The inverse here is this particular homogeneous branch, not an unspecified inverse modulo arbitrary harmonic functions. It is the real sum of the positive-branch inverse used in the script. The x derivative of the inverse term differs from the corresponding lower-degree inverse by a harmonic polynomial:

    d_x(r2 R_m/(m+1)) - r2 R_(m-1) = R_(m+1)/(m+1).

Thus it produces no defect modulo the harmonic image column. The y^2 R_m part, and the z^2/z^3 parts of D_m, also differentiate directly to m times the lower column. Only beta r2 R_m contributes the surviving beta*p_(m-1). This identifies the one-dimensional transfer failure as the non-integrated r2 harmonic mode, rather than the jet-dependent inverse-Laplacian term.

## Failed implementation path

The first symbolic run expanded irrelevant homogeneous products of the background before truncating Phi. It was stopped with Ctrl-C (exit130). Filtering each product by the requested homogeneous degree reduced the complete five-column verification to about nine seconds. This is a computational optimization; the defining residual is unchanged.

## The h=s stratum: no finite constant-operator generation (hand proof, unrefereed)

Freeze the low jet over a characteristic-zero field k, and assume h=s and hg!=0. Then E=0, H=3h, beta=27hg!=0. This section concerns the graded frozen annihilator K of CF at stages L>=9. It is not a statement that actual nonlinear jets exist at every stage.

Let b=xi^2+eta^2, A=k[xi,eta^2], and let the parity-preserving constant-coefficient operator ring be

    R0=k[xi,eta^2,eta*zeta,zeta^2].

Claim 1. The full stabilizer algebra of K inside R0 is

    S={q in R0 : q(xi,eta,0) belongs to k+bA}.

In particular every positive-degree planar stabilizer is divisible by b; there is no anisotropic quartic restoring the finite-ring argument of structure.md Sec. 4a.

Proof. Write D_m=D_m^0+beta*p_m, with p_m=z r2 R_m and with D_m^0 obtained by replacing c_m=beta+C/(m+1) by C/(m+1). This is an auxiliary polynomial model, not another physical low jet with beta=0. Its c recurrence has zero defect; since t=12H^2, its Delta_2 defect is also zero. The unsimplified yy defect is the difference 24mE-2m beta_formal, hence zero for this auxiliary model. Its yz/zz identities are unchanged. Therefore I_m^0=span(A_m,B_m,C_m,D_m^0) is stable under x,yy,yz,zz derivatives, and thus under every operator in R0. One must not substitute beta=0 into the physically simplified coefficient -6mgP while retaining the physical hg!=0.

Consider a homogeneous planar symbol P(xi,eta), even in eta, of positive degree d. Put p=P(1,i), adjoining i to k for the calculation if necessary. On harmonic polynomials, P(d_x,d_y)R_m=p*(m)_d R_(m-d), where (m)_d is the falling factorial. Product differentiation gives

    P(d)(r2 R_m)
      =p*(m+1)*(m)_(d-1) r2 R_(m-d) + a harmonic polynomial.

To verify the latter, the product rule has the three terms r2*P(d)R_m,
2(x P_xi(d)+y P_eta(d))R_m, and (P_xixi+P_etaeta)(d)R_m. The last is harmonic. The r2 component of the middle term is
(m)_(d-1)*(P_xi(1,i)+i P_eta(1,i))*R_(m-d)
=d*p*(m)_(d-1)*R_(m-d), by Euler's identity. The identities 2xR_j=R_(j+1)+r2 R_(j-1) and 2yS_j=r2 R_(j-1)-R_(j+1) justify that component calculation.

The coefficient of D_(m-d)^0 in P(d)D_m^0 is p*(m)_d, as is seen in its z^3 layer. Replacing D^0 by D therefore leaves precisely

    beta*d*(m)_(d-1)*p*p_(m-d)       mod I_(m-d).

For m>=d+2, p_(m-d) is outside I_(m-d), so stability forces p=0. Since P is even in eta, P(1,i)=P(1,-i); homogeneous divisibility then gives b|P. The converse follows from the same calculation.

Every operator in R0 containing a zeta factor is stable: it kills the z-positive projection of p_m, while its action on I_m^0 has z-degree at most two and hence lies in span(A,B,C), which is common to I and I^0. Adding the planar and zeta-containing parts proves Claim 1. For a nonhomogeneous symbol, distinct homogeneous parts act into distinct graded components, so the criterion applies separately to each positive degree.

Claim 2. K is not finitely generated as a module over S, and therefore not over any algebra of constant-coefficient operators that preserves K.

Here there is no omitted odd-parity operator: multiplication of any nonzero odd-parity symbol by any nonzero element of K has even parity and is nonzero in the polynomial ring, so cannot preserve K. Every stabilizing constant-coefficient symbol must therefore belong to R0.

Proof. Project a dual polynomial in K to its zeta^1 coefficient. The image is exactly

    J=eta^2*b*A.

Indeed that coefficient must annihilate both the harmonic A-column and the x-only B-column. The first condition is divisibility by b; the second is divisibility by eta^2, since the polynomial is even in eta. Those factors are relatively prime. Conversely, every homogeneous multiple of eta^2*b can be completed by zeta^2 and zeta^3 coefficients to annihilate C and D: their nonzero leading z^2 and z^3 components give two successive scalar pivots. This applies in every degree >=5, exactly the degrees of the tail K, so the full image is J.

The S-action on this quotient factors through S_planar=k+bA: positive zeta powers cannot contribute to the zeta^1 layer. Multiplication by eta^2*b is an S_planar-module isomorphism A->J. But A is not finite over k+bA. Modulo bA, the latter algebra acts only by constants, whereas

    A/bA = k[xi,eta^2]/(xi^2+eta^2) is isomorphic to k[xi],

an infinite-dimensional k-vector space. Finite generation would give a finite-dimensional quotient, a contradiction. Thus J and hence K are not finite over S. Finite generation over any smaller stabilizing algebra would imply finite generation over S with the same generators, also impossible. QED.

This is an exact structural distinction between h!=s (the mixed-operator Noetherian argument) and h=s. It does not preclude degree-dependent operators, a moving connection, weak containment using individually inadmissible lifts, or finite nonlinear differential closure. It explains why merely searching for another planar quartic cannot repair the h=s case.

Independent analytic check: the independent-check subagent re-derived the product-rule defect, the stabilizer criterion, and the zeta^1 quotient argument; it found no mathematical error. This is internal cross-checking, not a formal swarm referee grade.
