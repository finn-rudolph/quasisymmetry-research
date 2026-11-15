# First-order persistence of the two remaining vacuum modes

Evidence: **LEMMA, complete analytic proof**, with exact symbolic verification
of the new P2 formula in `vacuum_profile_first_order.py` and its printed output
`vacuum_profile_first_order.txt`. This constructs infinitesimal deformations of
symmetric backgrounds together with their exceptional linear modes. It does
not construct an exact mode-preserving background curve or a nonsymmetric
nonlinear vacuum field.

Work locally at rho>0, R>0, z!=0 and choose angular branches. Write

    rho=sqrt(R²+z²), c=z/rho=tanh t, t=asinh(z/R), S=1-c²,
    g=d rho²+rho² S(dt²+d phi²).

## 1. P2 persists to first order in the angular ratio

Set chi_k=phi+k t, K=partial_phi. All these backgrounds are exactly harmonic
and symmetric. Put

    Y(c)=(3c²-1)/2, C(c)=-3c S/2,
    v0=(rho^-2 C, 0, rho^-3 Y)

in contravariant (rho,t,phi) components. This is the elementary P2 mode at
k=1. Let p(c) be ANY local analytic solution of

    S p''+6p=-30c S.                                      (1)

There is a unique such local solution for arbitrary p(c0),p'(c0), since
S(c0)!=0. Define

    q=-3S/2,
    w=p'/3+4Y/3+1,
    v1=(rho^-2[p+4C log rho],
        rho^-3 q,
        rho^-3[w+4Y log rho]).                            (2)

Then v_k=v0+(k-1)v1 satisfies

    div v_k=O((k-1)²), S_(v_k) grad chi_k=O((k-1)²).       (3)

These identities hold as analytic spatial germs, not merely finite jets.

**Proof.** For an invariant v=P partial_rho+Q partial_t+V partial_phi, define
A=2P/rho-2cQ and m=rho²S. The exact divergence and strain equations are

    P_rho+2P/rho+Q_t-2cQ=0,
    k(P_t/m+Q_rho)+V_rho=0,
    k(A+2Q_t)+V_t=0,
    k V_t+A=0.                                           (4)

These follow directly from div v and the Lie derivative of the displayed
Euclidean metric. At k=1 the prescribed v0 solves (4), because
C=-S Y'/2 and C'=3Y. Here primes mean c derivatives.

Differentiating (4) in k at 1 gives the equations for v1. Subtracting the
last two yields Q1_t=-A0, solved by Q1=rho^-3 q with q=Y-1=-3S/2.
The divergence equation forces the logarithmic coefficient 4C in P1:
indeed 4C+S q'-2cq=0. The radial strain equation then forces
V1=rho^-3[p'/3+4Y/3+1+4Y log rho]. The remaining strain equation is exactly
(1), divided by 3rho³. Thus (1)-(2) satisfy all four differentiated
equations. Every identity is directly checked in the symbolic reproducer.

The contraction h_k=grad chi_k.v_k has coefficients

    h0=rho^-3 Y,
    h1=rho^-3[p'/3+7Y/3+4Y log rho].                       (5)

Differentiate (1) to obtain

    S p'''-2c p''+6p'=60Y.

The axisymmetric spherical Laplacian of h1 vanishes: its non-log angular
part contributes 20Y/rho⁵, and the radial Laplacian of 4rho^-3 log rho Y
contributes -20Y/rho⁵. Hence h1 is harmonic. Since h0,h1 are invariant
and phi is harmonic, f0=-phi h0 and f1=-phi h1 are harmonic too. They obey
K f_j=-h_j. Consequently (f0+(k-1)f1,v0+(k-1)v1) solves the full linearized
normalized witness equations at the symmetric background chi_k, through
first order in k-1. QED.

The log rho terms are essential: restricting v1 to the same pure radial
homogeneity as v0 would falsely obstruct this first continuation. At the
rational point rho=1,c=4/5 one may set p(c0)=p'(c0)=0. Equation (1) then
gives rational Taylor coefficients, and log rho has rational Taylor
coefficients too. The construction is suitable for exact-Q finite jets.

## 2. Identification of the previously saved P2 drift

The finite-stage drift in X19's `runs/p2_curvature_L11.json` was selected
by linear algebra rather than a geometric parametrization. Its potential
coefficients through degree nine (the entire stage-11 LOW projection) equal, modulo the unrecorded additive
constant,

    (181398528/50003910175) asinh(z/R)
      +(45349632/110008602385)/rho.                         (6)

`vacuum_profile_identify.py` proves this equality for every recorded
coefficient by exact rational row reduction, then compares all low coefficients through degree nine. It also verifies the
Euler relation D H=-(45349632/110008602385)/rho modulo constants.
This is finite-jet evidence about the saved representative, not a proof
that all of its high tails equal the displayed analytic germ. Equation
(6) identifies its LOW background direction as angular-ratio drift plus
translation of the spherical center along its axis: partial_z t=1/rho.
Section 1 supplies an all-order first continuation for the new angular
direction; center translation persists exactly by Euclidean covariance.

## 3. The logarithmic direction already has an all-order first pair

For completeness, the other remaining direction has the first-order
pair from X19 `screw_log.md` Section 2. In screw coordinates
(R,s,phi), s=z-a phi, put rho=sqrt(R²+s²) and

    chi_a=phi+asinh(s/R)+O(a²), K_a=partial_phi

(the physical Killing generator is partial_phi+a partial_z). The harmonic
screw equation contains a only as a², so the displayed chi is harmonic
through first order. A continued logarithmic mode is

    v_a=(R s/rho, -(3R²+2s²)/rho, 2log(R/R0))
           +a(0,1,-1/rho)+O(a²).                         (7)

Its contraction has no first-order correction in adapted coordinates:
h_a=2log(R/R0)-3+O(a²). The stream functions
eta=rho-a log(R/R0), psi=-R²rho+a R²/2 verify div v=0 and S_v B=0 to this
order, as proved explicitly in X19. Thus both exceptional directions have
actual analytic first-order pairs with their respective missing symmetric
background directions. No second-order persistence is inferred.

## 4. Why this matters and its limits

A background direction in the kernel of a finite mixed matrix need not
extend to an actual spatial germ. Equations (1)-(7) supply the required
spatially analytic first pair for both directions. They can be transported
through the six-parameter center/axis/scale family by Euclidean covariance
and potential scaling. Using these pairs in a finite-stage tail construction
still requires its own level bookkeeping and rank argument; that step is
not asserted here. Neither an entire-neighborhood rigidity theorem nor a
nonlinear nonsymmetric branch follows from this note alone.

For direct factorial-free jet generation, write p(c0+x)=sum a_n x^n and
f(c)=-30c+30c³=sum f_n x^n. Equation (1) is the exact recurrence

    a_(n+2)=[2c0 n(n+1)a_(n+1)+(n(n-1)-6)a_n+f_n]
               /[(1-c0²)(n+2)(n+1)].

Taking c0=4/5 and a0=a1=0 gives a2=-12 and a3=-5. Thus no special
functions, numerical integration, or irrational constants are required.
