# A current-carrying exceptional family through the spherical vacuum resonance

Evidence level: exact rational jet obstruction, and written analytic construction, internally checked. No independent review yet. This is the direction-field deformation problem, in which the seed itself stays axisymmetric.

## The surviving line

Let r=(R²+z²)^(1/2), c=z/r, t=atanh(c), H=1-c² and k0²=1/11. The metric in (r,t,phi) is diag(1,m,m), m=r²H. For a spherical normalized flux s(r) put k=-s'(r). The magnetic direction is parallel to k(r) ∂t + ∂phi. Choose V=0, U(s)=k'(r)/(1+k²) wherever k is nonzero. Then Δ_*s=s''(r), and the normalized Grad–Shafranov equation holds. The physical profiles follow by d(log |I|)/ds=U, dpsi/ds=I and dP/ds=I²V. These are analytic on every sufficiently small real patch under consideration.

An invariant mode has components (P,Q,W) in this coordinate basis. Direct metric differentiation gives, with A=2P/r-2cQ,

    P_r+2P/r+Q_t-2cQ=0,
    k(P_t/m+Q_r)+W_r=0,
    k(A+2Q_t)+W_t=0,
    k W_t+A=0.

There is a family with Q=F(r)H, P=r D(k) F(r)cH, W=-delta(k)F(r)H+C(r), where

    D=(1-3k²)/(1-k²),      delta=2k/(1-k²).

The last two equations follow by substitution. Divergence gives (r d/dr)(D F)=(4-3D)F. In the radial strain equation the constant-in-H coefficient gives r C'=2kDF, and the H coefficient gives (k-delta)r F'-delta_k F r k'=-3kDF. The 2-by-2 determinant for r F'/F and r k' is -2(1+k²)/(1-k²)². Thus the equations are equivalent to

    r F'/F=(13k²+1)/(1+k²),
    r k'= k(k²-1)(11k²-1)/(1+k²),      r C'=2kDF.

At k=k0 one can take F=r², C=4k0 r²/5; this gives X19's mode exactly. Prescribe k(1) near k0 with F(1)=1 and fix C(1). The ordinary analytic ODE theorem gives a one-parameter analytic family. Its strain remains nonzero on a patch with c=1/2 by continuity; there the original mode has nonzero radial strain. Varying k(1) genuinely changes the direction and produces nonzero U. Differentiation of the right side of the k equation at k0 gives -5/3. Thus delta k is proportional to r^(-5/3); r delta U/k0 is nonzero and proportional to r^(-5/3). For a spherical flux any meridional critical point at R>0 has Hessian of rank at most one. This part of the exceptional locus cannot supply an elliptic critical point.

## Necessity at second order, allowing the angular eigenvalue to vary

Use x=log r and c=1/2+y. Write s=k0 r f. The physical direction, in the coordinate basis, is proportional to (k0 r T f,-k0 h,1) with T=H ∂c, h=(1+∂x)f. Write the mode as exp(k0 ell phi)(r³p,r²q,k0 r²w). Set g=k0², M=∂x+2, and define the dimensionless profiles by u(x)=r U(-k0 r)/k0 and v(x)=r³ V(-k0 r)/k0. At the background f=-1, ell=u=v=0 and (p,q,w)=(4cH,5H,4-11H), five times the mode used above.

The four strain and divergence equations are obtained from the Lie derivative of diag(1,m,m). They are

    2(3+∂x)p T f - h(Tp+H Mq) + ell p + H Mw=0,
    (p_c+Mq) T f - 2h(p-cq+Tq) + Tw + ell q=0,
    g(ell p f_c+Mw T f)-g h(Tw+ell q)+2(p-cq+g ell w)=0,
    (5+∂x)p+Tq-2cq+g ell w=0.

The GS equation, divided by k0/r, is

    ∂x h + H f_cc + u(x+log(-f))/(−f) [1+g(h²+H f_c²)]
                     + H v(x+log(-f))/(−f)³ = 0.

Indeed Δ_*s=s_rr+(H/r²)s_cc in (r,c). These formulas involve only rational coefficients in the new local coordinates. At each order K keep equations through spatial degree K-1, the three mode functions through K, f through K+1 and the profiles through K-1. Treat ell as a scalar. The explicit verifier is sphere_exact.py. It uses polynomial differentiation for the first and second variations and ordinary Taylor coefficients throughout. Each rectangular column-space calculation uses a modular pivot suggestion, a square solve over Q, and an exact check that every remaining column belongs to the selected span. Thus both rank bounds and all compatibility equations are over Q.

At first order K=17 the matrix has rank 721 of 765 by 738. Its projection through degree 13 (all field and profile terms which can enter the quadratic at K=13) has dimension nine. The script verifies ell'=0. Its first four dual coordinates are a=u_1(0), b=u_1'(0), d=v_1(0), e=v_1'(0), where subscripts 1 indicate first deformation coefficients. Five other coordinates describe the remaining projected freedom. At order two K=13 the same linear operator on the second correction has rank 445 of 455 by 462. The quadratic term on all nine coordinates, modulo its column span, has exactly the following row space of homogeneous equations:

    (a+3b/5)² = (a+3b/5)d = (a+3b/5)e = d² = de = e² = 0.

This includes the five gauge coordinates in the computation, and allows arbitrary second-order profiles, mode, flux and eigenvalue. Over either R or C it requires d=e=0 and b=-5a/3. The same necessary conditions hold at every nearby radial centre: x-translation preserves the normalized background and equations, so a genuine second-order germ has v_1 identically zero and (∂x+5/3)u_1=0. The ODE family realizes this whole line. In particular none of the three transverse first-order profile directions can be the leading velocity of an analytic ED branch with a second-order lift. The calculation bounds jets of any genuine first variation; establishing the existence of the three obstructed directions as full spatial first variations is unnecessary for this obstruction.

Reproduce with

    SW_MEM_GB=2 swarm/sw run X81 swarm/X81/sphere_exact.py 13

The exact output is sphere_exact.txt. sphere_obstruction.py independently evaluates the quadratic terms in cylindrical coordinates using the brief's linear assembly (sphere_40031.txt and sphere_40039.txt); the projective surviving set again has one point. Those two modular calculations do not supply the rational proof. This eliminates first-order pressure onset at this seed. By itself it leaves open pressure onset at higher contact with the current-carrying family.

## The same current family passes through the P2 mode at k²=1

The apparent singularity of D and delta at k=1 is removable in the physical mode. Near k=1 put A=D F, taking A(1)=1. Then

    F=(1-k²)A/(1-3k²),       W=-2k A H/(1-3k²)+C,
    P=r A cH,                 r A'=(1+5k²)A/(1-3k²),
    r C'=2k A,                r k'=k(k²-1)(11k²-1)/(1+k²).

Everything here is regular near k=1. At k=1 take A=r^(-3), C=-2r^(-3)/3. The mode is (P,Q,W)=(r^(-2)cH,0,r^(-3)(1/3-c²)). This is precisely the elementary quadrupole in X17/rotation_spectrum.md, up to scale. Vary k(1); the linear pitch variation now equals a nonzero multiple of r^10, and delta U is nonzero. Thus the assertion of infinitesimal ED rigidity at k²=1 in the brief, if read for all modes, is false. Its finite kernel test selected a representative on a multidimensional mode space. Meridional reflection gives the negative-pitch counterpart.

In fact the interval 1/sqrt(11)<k<1 is a single orbit of the autonomous pitch ODE under translations of log r. Its velocity is negative, with simple zeros at both endpoints. Separation of variables makes the travel time infinite at each simple zero, so the pitch tends to 1 as r tends to zero and to 1/sqrt(11) as r tends to infinity. The F equation is regular where 1-3k²=0, so that intermediate value causes no physical obstruction. The two vacuum resonance pairs are limiting homogeneous directions of this one current-carrying solution up to scale, flux offset and mode normalization.

At the P2 pair the exact first-order calculation with both Jordan sources has rank 797 in an 855-by-819 matrix at K=18. Both sources and the angular-eigenvalue variation vanish. Its degree-14 projection has dimension 14, with six independent profile coordinates at this cutoff. The same finite-jet reasoning as on the line in spherical_rigidity.md bounds the full analytic tangent from above. The induced dilation on the profile coordinates has six simple eigenvalues: 10, −1, −2, −4 and the two roots of w²−19w−84. On the full 14 coordinates all of these except −1 have multiplicity one. At K=14 the second correction matrix has rank 505 of 525 by 527. Its quadratic obstruction has rank 20 on 105 monomials. Restriction to either conjugate simple eigenline is nonzero, as checked in Q(sqrt(697)); hence neither pure eigenline can be the tangent of an ED arc. The pure weight 10, −4 and −2 restrictions vanish at this cutoff. The ODE constructs an actual arc of weight 10. Existence at −4, −2 and on the non-simple −1 space is undecided. This endpoint calculation does not classify all tangents or higher-contact arcs.

Reproduce with `SW_MEM_GB=2 swarm/sw run X81 swarm/X81/sphere_exact.py 14 --seed p2 --jordan`. The output is p2_exact.txt. The script checks that derivatives of the six profile coordinates are independent of all other low coordinates, evaluates the quadratic row space on each listed simple eigenline, and uses Galois conjugation for the second quadratic root.
