# The unrestricted invariant sector in physical flux coordinates

Written derivation with internal polynomial checks. This uses the up-down symmetry forced by a strict invariant non-Killing displacement at a class-T axis (X26, axis_conditions.md), its nonzero shear normalization, and continuation to the axis as in result_1.md. All Cauchy data are otherwise free. The axis radius and axis current are set to one. Write the physical flux as d t, where d is its vertical second derivative at the axis, g=d², and ell is the radial-to-vertical Hessian ratio. In class T, g,ell>0. The physical GS equation becomes

    Δ_* t + C(t)+(R²−1)V(t)=0,           I²=1+gJ(t),      J'=2(C−V), J(0)=0.

Indeed V=P'(d t)/d and C=(I I'+P')/d evaluated at d t. At the axis C(0)=−ell−1 and V(0)≠0. These C,V are physical-flux coefficients and differ from the normalized direction-flux profiles in the first report.

## Two scalar equations and their meaning

Write w=psi for this paragraph only, q=w_R, r=w_z, and let the invariant displacement have components (A,R eta,Z) with A odd, Z even in z. The meridional divergence is A_R+A/R+Z_z=0. The toroidal contraction fixes

    I² A/R = r² A_R−qr(A_z+Z_R)+q² Z_z.

The two twist derivatives are T/(I R) and U/(I R), with T=q(A_z+Z_R)−2r A_R and U=−r(A_z+Z_R)+2q Z_z. Their sole compatibility condition has a useful independent form. For m=Aq+Zr,

    I R [∂z(T/(I R))−∂R(U/(I R))] = Δ_* m + [(I I')'+R² P'']m.

To verify, differentiate the products on the left. The derivatives of I give 2I'A/R by the toroidal equation with the appropriate factor I, namely 2I I'A/R. Replace Z_z by −A_R−A/R, and use the two derivatives of the GS equation for w. The remaining difference is 2A[Δ_*w+I I'+R²P']/R, zero identically. physical_shear.py implements the twist and the GS linearization as separate coefficient expressions and checks their equality at each degree in physical_probe.txt.

Thus the flux variation induced by this displacement satisfies the scalar GS linearization with **both physical profiles held fixed**. The vertical translation solution w_z satisfies the same linear equation. Their ratio

    h=m/w_z=Z+A w_R/w_z

is analytic and even near the axis, since w_z/z is a unit and A is odd. The Jacobi equation is equivalently div[(w_z²/R) grad h]=0 in the meridional plane, by subtracting h times the equation of w_z. The ratio is defined by analytic continuation on z=0. Adding an axial translation adds only a constant to h.

## A regular system at the axis

Return to t=psi/d and use x=R−1,t as independent variables. The even local analytic ring in x,z is exactly the analytic ring in x,t, since t=z²/2+ell x²/2+higher terms. The statement also holds for formal series. In expressions below a subscript x differentiates at fixed t. Put

    q=t_R in physical coordinates, r=t_z, D=r², S=q²+D,
    a=A/r,       v=h_t,       b=h_x+q h_t.

The three scalars q,D,h and both mode scalars b,v are even, and a is regular. Differentiation at fixed physical z is ∂x+q∂t, while vertical differentiation is r∂t. Equality of the two physical mixed derivatives of t gives D_x=2D q_t−qD_t. GS gives the second equation below. The compatibility v_x=(b−qv)_t, and the preceding weighted Jacobi equation, give the next pair:

    D_x=2D q_t−qD_t,                 D_t=2(q/R−C−(R²−1)V−q_x−q q_t),
    v_x=b_t−q_t v−q v_t,            b_x=b/R−2q_t b−q b_t−D v_t−3D_t v/2.

In these formulas b is the physical horizontal derivative of h. Divergence and the toroidal equation become

    a_x+a/R+v=0,
    a[1+g(J+S−R S_x/2)]+gR(q b+D v)=0.                                  (1)

For the first, substitute A=r a and Z=h−q a, then use r_x/r=q_t−qD_t/(2D); the divisions cancel. For the second, the meridional strain along (r,−q) gives S a_x+S_x a/2−q h_x. Substitute divergence and I²=1+gJ. The coefficient of a in (1) is one at the axis. These equations recover the displacement: integrate h_x=b−qv,h_t=v, then put A=r a and Z=h−q a. The Jacobi identity recovers the twist by closed-form integration on a simply connected meridional patch. The geometry has no extraneous formal branches near the normalized initial conditions. Solve t_R=q(R,t) from the Cauchy data on R=1 supplied by t_z²=D(1,t), t(0)=t_z(0)=0, t_zz(0)=1. The latter inverse is obtained by integrating dt/sqrt(D(1,t)) after taking the square root local coordinate. The geometric D equation transports t_z²=D. This provides a converse for formal solutions, and locally for convergent solutions.

## A recursion with sparse fresh columns

Assign weights 1,2 to x,t. The terms of lowest weight are q=ell x, D=2t−ell x², b=1 and a has no constant. The displacement normalization Z_x(0)=1 gives b(0)=1 since A starts in physical degree two. In step n≥1 use (1) to find a of weight n, divergence to obtain v of weight n−1, and the v evolution to integrate b in t to weight n. The Jacobi equation divided by 2b(0) determines the t derivative of q of weight n+1, and GS gives the t derivative of D of weight n+2. Integrating introduces only the pure-x constants h,p,d0 in b,q,D. The new profile coefficient F enters as C_(n/2) for even n and V_((n−1)/2) for odd n. Enforce D_x−2D q_t+qD_t at weight n+1.

The fresh corrections after the integrations are

    delta b = h x^n,
    delta q = p x^(n+1) − n h x^(n−1)t/2,
    delta D = d0 x^(n+2)+[−2(n+1)p+ell n h]x^n t
                +n(n−1)h x^(n−2)t²/2 + profile column.

The last column is −2F t^(k+1)/(k+1) for n=2k, and −4F x t^(k+1)/(k+1) for n=2k+1. It follows that h has pivot n(n−1)(n−2)/2 at the t² slot of the geometric equation, p has pivot −2n(n+1) at the t slot, and d0 has pivot n+2 at t^0. For n≥5 the highest slot fixes F, with pivot −4/(k+1) at odd n and −2ell at even n. In particular the new profile requires at most one division by ell in each step, independent of n. This arises from the independence of the flux coordinate t and the physical radial coordinate x.

Keep h1,V0,h2,C1,V1,C2 free through n=4, using available lower slots, and write C2=g c on the physical guard. Every other slot is a necessary polynomial identity after clearing powers of ell. Taking all slots at all orders is sufficient for a formal pair. hodograph.py implements this recursion with the optional equation checks enabled by default. The first unused slot is at flux degree nine, and the first nine rows are reached at flux degree thirteen. hodo_round.txt and hodo_universal.txt give the supports at fixed and symbolic ellipticity. The exact two upper-coefficient columns through degree ten, including the unit multiple of V1*c in the first equation, are in hodo_columns.txt.
