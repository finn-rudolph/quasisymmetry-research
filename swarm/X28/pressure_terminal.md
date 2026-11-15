# Pressure extension of the terminal compatibility

Evidence: written algebraic proofs below. This is a statement about smooth formal near-axis coefficients with regular Boozer coordinates, not convergence or existence of a field.

## Conventions

Use P2's helical Boozer angle theta, toroidal angle phi of period 2pi, psi=r^2/2, B0=1, G0=g>0, I0=0. Write

    x = sum_(a>=0) r^a x_a(theta,phi),
    D x = x_phi + iota(r) x_theta = sum r^a D_a,
    S = (G+iota I)/B^2,
    beta = sum r^a beta_a,  iota = nu + iota2 r^2 + ...,
    G = g + G2 r^2 + ..., I = I2 r^2 + ..., p_psi = P + P2 r^2 + ... .

All x_a and beta_a are restrictions of homogeneous degree-a polynomials in (u,v)=(r cos theta,r sin theta), with smooth periodic coefficient functions of phi. B_a has the same theta support and is independent of phi. Coefficient brackets [ ]_a refer to powers of r. Negative coefficients vanish. E1-E5, with left side minus right side as residual, are

    E1 = D x . x_r - r beta S,
    E2 = D x . x_theta - I S,
    E3 = D x . x_phi - G S,
    E4 = x_r . (x_theta cross x_phi) - r S,
    E5 = D beta - G_psi - iota I_psi - p_psi S.

These signs agree with `swarm/P2/nae.py` and the local reference's force-balance equations.

## Proposition P1: exact terminal condition for MHS

For N>=2, suppose x0,...,x_(N-1) and the scalar coefficients satisfy E1 through N-2, E2/E3/E4 through N-1, and E5 through N-1. Prescribe B_N and the required scalar profile coefficients. Assume the axis tangent t=x0_phi is nonzero, the transverse x1 map is invertible, and axis curvature never vanishes. Then a smooth periodic x_N solving the remaining E1_(N-1), E2_N, E3_N, E4_N exists if and only if

    C_N^M = E2_N|xN=0 - (1/N) partial_theta E1_(N-1)|xN=0 = 0.

It has the explicit expression

    N C_N^M = K_N - N [I S]_N + partial_theta [beta S]_(N-2),       (P1)
    K_N = sum_(a+b=N; a,b>=1)
               (a D_a . x_(b,theta) - b D_(a,theta) . x_b).

Moreover C_N^M belongs to H_(N-2), the restrictions of homogeneous degree-(N-2) polynomials on the theta circle. There are N-1 real coefficient functions, before any further identities are imposed.

Proof. The x_N terms in E1_(N-1) and E2_N are respectively N t.x_N and t.x_(N,theta). Since I0=0, the term [IS]_N does not involve B_N; [beta S]_(N-2) does not involve B_N either. Thus E1 uniquely prescribes q=t.x_N and E2 is equivalent to C_N^M=0. Differentiating the finite coefficient sum gives (P1): each pair a+b=N contributes (N-b)D_a.x_(b,theta)-bD_(a,theta).x_b, and N-b=a. The scalar forcing terms give exactly -N[IS]_N+partial_theta[beta S]_(N-2).

For completion, the x_N contribution to E3_N is 2t.x_(N,phi)+nu t.x_(N,theta)=2q_phi+nu q_theta-2t_phi.x_N. Nonzero curvature lets this equation prescribe the curvature-normal component of x_N, for any prescribed B_N. The remaining displacement is H(u,v) b(phi) in the binormal direction. In E4_N it enters as a nonzero smooth multiple of c.grad H, where c=A^-1 b is nonzero and A maps the (u,v) plane to the first-order normal section. This directional derivative maps homogeneous degree-N polynomials onto homogeneous degree-(N-1) polynomials: choose eta=(c.(u,v))/|c|^2, zeta=(Jc).(u,v), integrate each forcing monomial in eta, and use c.grad eta=1, c.grad zeta=0. This right inverse is smooth and periodic. E5 and all lower equations are unaffected by x_N. This proves sufficiency and necessity, and preserves smoothness and periodicity. Averaging with a stellarator-symmetry involution preserves a symmetric completion when that symmetry is imposed.

For the harmonic assertion, write each x_a as a sum of modes m=-a,-a+2,...,a. A term in K_N of angular mode m+n has coefficient i(a n-b m). At the highest modes +/-N one has m=+/-a,n=+/-b, so the coefficient is zero. All remaining modes lie in H_(N-2). The scalar term IS begins at radial degree2, hence its degree-N coefficient lies in H_(N-2), as does [beta S]_(N-2). This proves the assertion. QED.

Without nonzero curvature, allowing a free (not necessarily QS) B_N gives the analogous completion: solve E4 by the onto normal divergence first, then determine B_N by E3. This weaker form is not the prescribed-QS completion used here.

## Proposition P2: pressure beta equations through third order

Assume nu!=0. Fix the Boozer flux gauge so the theta means of beta0 and beta2 vanish, and take the phi-independent particular beta branch. This branch is forced if there are no periodic homogeneous magnetic differential modes through degree3; a sufficient condition is m nu not in Z for 1<=m<=3 (period2pi in phi). Resonant alternatives are discussed below.

Write

    B1=eta cos theta,
    B2=b20+b2c cos(2theta)+b2s sin(2theta),
    h2=G2+nu I2.

Then E5 through degree2 is equivalent to

    h2 = -P g/2,
    beta0 = 0,
    beta1 = -(2 P g eta/nu) sin theta,
    beta2 = (P g/nu)[(3eta^2/4-b2c) sin(2theta)+b2s cos(2theta)],  (P2)

and the scalar profile condition

    4G4+4nu I4+2iota2 I2
       + P g(3eta^2/2-2b20-P/2) + P2 g = 0.                    (P3)

At degree3 the remaining coefficient is explicitly

    beta3=(1/nu) partial_theta^-1(P S3+P2 S1-iota2 partial_theta beta1),
    S1=-2g B1,
    S2=g(3B1^2-2B2-P/2),
    S3=g(-4B1^3+6B1 B2-2B3)+P g B1.                        (P4)

The inverse derivative in (P4) is the unique zero-mean trigonometric primitive; the argument has odd theta parity in radial degree, so its theta mean vanishes. beta3 has modes1,3.

Proof. Coefficient expansion of B^-2 gives 1,-2B1,3B1^2-2B2,-4B1^3+6B1B2-2B3. At degree0, periodicity in E5 gives 2G2+2nu I2+Pg=0, and beta0 is constant. At degree1, nu partial_theta beta1=P S1. At degree2, nu partial_theta beta2=4G4+4nu I4+2iota2 I2+P S2+P2g; separating the theta mean and integrating the two remaining harmonics proves (P2)-(P3). At degree3 the iota2 partial_theta beta1 term moves to the right side, giving (P4). Flux-dependent changes of phi alter beta by a nonzero G multiple of their psi derivative (with the corresponding helical coordinate convention), allowing the flux-function means to be fixed. QED.

The precise magnetic differential solvability at a resonance is not omitted: for a theta coefficient y_m(phi) at order k, the equation is

    y_m' + i m nu y_m = f_m(phi),
    (exp(i m nu T)-1)y_m(0) = integral_0^T exp(i m nu s) f_m(s) ds, T=2pi.

If exp(i m nu T)=1, the integral must vanish and the homogeneous constant is free. If not, the displayed relation fixes y_m(0) uniquely. At m=0 this is the ordinary mean-zero condition. For the phi-independent forcing above, a nonzero-m particular solution exists whenever nu!=0 even at resonance, but additional resonant homogeneous terms could change later geometric compatibility. Hence the particular-branch formulas alone must not be used to exclude those other branches. The full Proposition P1 remains valid for them.

## Explicit pressure correction at second and third physical order

With (P2)-(P3), condition C3^M=0 is

    K3 = (2 P g^2/nu - 6 g I2) eta cos theta.                (P5)

Condition C4^M=0 is K4=Q40+Q4c cos(2theta)+Q4s sin(2theta), with

    Q40 = 4g[I4+I2(3eta^2/2-2b20-P/2)],
    Q4c = 4g I2(3eta^2/2-2b2c)
                    -(P g^2/nu)(11eta^2/2-2b2c),
    Q4s = -8g I2 b2s + (2P g^2/nu)b2s.                     (P6)

Proof. In (P1), move the scalar terms to the right: K_N=N[IS]_N-partial_theta[beta S]_(N-2). For N=3, this is 3I2 S1-g beta1_theta. For N=4 it is 4(I2 S2+g I4)-partial_theta(g beta2+S1 beta1). In the last derivative, g beta2 contributes (Pg^2/nu)[(3eta^2/2-2b2c)cos2theta-2b2s sin2theta], and S1 beta1 contributes (4Pg^2eta^2/nu)cos2theta. Collecting terms gives (P5)-(P6). QED.

These equations contain no hidden beta unknown on the specified branch. In a Frenet reconstruction at order n, E1 gives the tangential coefficient using its known source [beta S]_(n-2), E3 fixes the normal coefficient, and E4 fixes the binormal coefficient up to f_n(phi)cos^n(theta). The dependence of C_(n+1)^M on f_n is exactly the vacuum dependence because every pressure source in (P1) is already fixed independently of x_n. Therefore the explicit scalar elimination in `vacuum_reduction.md` applies with these corrected sources and the pressure-corrected lower reconstruction. This observation does not allow inserting vacuum lower geometry unchanged.

## Proposition P3: complete pressure lower-geometry elimination on the stated branch

The vacuum reconstruction in `vacuum_reduction.md` has a precise pressure analogue. Use the same Frenet orientation, a=eta/kappa, d=1/a, b=d sigma, q=u^2+v^2, and homogeneous polynomials V_n. The first equation is now

    sigma' + nu(1+sigma^2+a^4) + 2g(tau-I2)a^2 = 0.          (P7)

Indeed (P1) for N=2 says K2=2g I2, and the first-order Frenet calculation gives K2=d^2 sigma'+2g tau+nu(a^2+b^2+d^2). Division by d^2 proves (P7).

Every radial flux shift by two must be homogenized by q. Define homogeneous coefficient polynomials S_k, beta_k, [GS]_k, [IS]_k by this convention; for example

    S2=g(3 b1^2-2 b2)+h2 q,
    [GS]2=g S2+G2 q S0,
    [IS]4=I2 q S2+I4 q^2 S0.

For n=2,3 replace (RZ,RX,RY) of the vacuum proof by

    Z_n = (q[beta S]_(n-2)-sum_(k=1)^(n-1) k D_(n-k).V_k)/(n g),

    X_n = (2g Z_n' + g nu Ttheta Z_n
           +sum_(k=1)^(n-1) D_k.F_(n-k)-[GS]_n)/(2g^2 kappa),

    H_(n-1) = S_(n-1)/g-Jlow_(n-1)/g
                          -d partial_u X_n+b partial_v X_n,
    Y_n^* = (1/a) integral_0^v H_(n-1)(u,z) dz,
    V_n = (X_n,Y_n^*,Z_n)+f_n u^n e_b.                       (P8)

Here F_n,V_n,D_n,Jlow have exactly the definitions in the vacuum proof. The bracket [beta S]_(n-2) is homogeneous degree n-2 and the prefactor q in Z_n is essential. The pressure-reduced terminal polynomial is

    R_N^M = K_N/(Nq)-[IS]_N/q
                         +(1/N) Ttheta[beta S]_(N-2).       (P9)

Each term has degree N-2. The quotient [IS]_N/q is a polynomial since I0=0. Compute (P8) at n=2 with f2=0, write R3^M=A2 u+B2 v, and set

    f2=3 B2/(2nu d),
    nu A2+B2'+2(a'/a+nu sigma)B2=0.                         (P10)

Compute (P8) at n=3 using this V2 and f3=0; write R4^M=A3 u^2+B3 u v+C3 v^2, and set

    f3=2 B3/(3nu d),
    C3=0,
    2nu A3+B3'+2(a'/a+nu sigma)B3=0.                        (P11)

Proof. The x_n contribution to each geometric equation is unchanged by the scalar pressure sources. E1 adds the known source q[beta S]_(n-2), E3 replaces g^2 Q_n by [GS]_n, and E4 replaces g Q_(n-1) by S_(n-1); this proves (P8). Proposition P1 proves (P9). The sources in (P9) are independent of f_n, so the independently proved vacuum variation formula (V) applies unchanged. Comparing coefficients gives (P10)-(P11). Necessity follows. Conversely these formulas enforce every E1-E4 coefficient through the lower stage; (P2)-(P4) enforce E5, with (P3) fixing the required profile combination. Proposition P1 completes x4 for any prescribed QS B4. Thus, on the beta branch specified in Proposition P2 and with all indicated nonzero denominators, (P2)-(P4),(P7),(P10)-(P11) are necessary and sufficient for a smooth formal P4 completion. They are not an assertion of convergent MHS fields. QED.

The coefficient of j=iota2 in R4^M is still one quarter of 3|Ttheta V1|^2+|V1|^2: V2 and V3^* do not involve j, and neither do the pressure sources (P6). With the remaining scalar profiles, in particular I4, fixed, the same positive-denominator shear elimination and weighted periodic identities in the vacuum proof apply. The unrestricted choice of I4 is a scalar parameter, not an unknown function of phi.

## Limits

No sign or independence of the final scalar axis conditions is asserted. The universal raw mean identity is not a positivity proof: it contains shear, pressure, and cross-order geometry. No exclusion of all genuinely three-dimensional axes, no classification of zeros of M10's obstruction, and no convergence theorem follows from this calculation.

## Exact end-to-end control

`pressure_control.py` independently reconstructs a rational P4 control on a closed circular axis with g=kappa=eta=nu=I2=P=1, tau=sigma=I4=P2=0. It chooses G2=-3/2, B2=-u^2/2, B3=u^3/3, iota2=-3/4, G4=B4=0. Direct polynomial substitution, separate from the reduced terminal equations, makes every retained E1-E4 coefficient and every E5 coefficient identically zero. The output lists V1 through V4 and beta through degree3 in `runs/pressure_control.txt`. This is an axisymmetric finite formal control, not a candidate or an all-orders existence claim.
