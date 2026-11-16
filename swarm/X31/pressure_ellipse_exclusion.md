# A global second-order exclusion in an enlarged sinusoidal-curvature class

Evidence: written proof and exact rational-polynomial identities from
`pressure_ellipse_class.py` (output `runs/pressure_ellipse_Q2.txt`).
This concerns formal near-axis coefficients on the particular beta branch.

**Proposition.** Work with eta=1, nu != 0. Consider smooth periodic axis data

    kappa^2 = A+B cos(2nu(s-s0)),
    D = A^2-B^2 > 0, A>|B|, B != 0,
    sigma = kappa'/(nu kappa),
    tau = I2 - nu(1+D)/(2 kappa^2).

These data satisfy the first-order MHS Riccati equation. If the second-order
condition Q2=0 holds identically for any constant pressure/current and QS
strength coefficients, then D=1. Thus this enlarged family supplies no new
periodic third-order component: every admitted member already belongs to
M23's P=T=0 class.

**Proof.** Write k=kappa and w=k'. Direct differentiation gives

    k''=-nu^2 k+D nu^2/k^3,
    w^2=2nu^2 A-nu^2 k^2-D nu^2/k^2.

Substitution of sigma and tau in the Riccati equation verifies first order.
Equivalently P=0 and T=nu(1-D)/(2k^2). Reconstructing the second-order
compatibility with these derivatives, then reducing by the displayed
energy identity, gives

    Q2 = sum_(j=-4)^1 a[2j] k^(2j)
              + 2nu b11 ((D-1)k^-3-k) w.

The three lowest Laurent coefficients are

    a[-8] = -nu^4 (D-1)^2 (41D-1)/6,
    a[-6] = (2/3)nu^3 (D-1)^2(18nu A-I2),
    a[-4] = -(D-1)[(9/2)nu^4(D-1)+(2/3)nu^2 I2^2].

For each interior regular value of k, periodicity supplies both signs of w.
Subtract the two identities Q2=0 to obtain b11=0: the factor
(D-1)k^-3-k is not identically zero on any k-interval. The remaining Laurent
polynomial vanishes on an interval and therefore every coefficient is zero.
If D != 1, the first three displayed equations force

    D=1/41, I2=18nu A, I2^2=(27/4)nu^2(1-D),

and hence A^2=5/246 < 1/41 = D. This contradicts
B^2=A^2-D > 0. Thus D=1. QED.

The result includes arbitrary pressure pp, current coefficients I2/I4,
and all second-order QS-strength coefficients. It is a restriction of an
explicit axis ansatz, not a classification of all third-order MHS data.
