# X28: structural near-axis results

All results below concern formal Boozer expansions. No nonsymmetric exact field, convergence theorem, or universal nonexistence theorem is established. Full derivations are in the linked files; evidence levels are explicit.

## Theorem A: exact elimination to scalar axis conditions (proved)

Let a smooth regular closed axis in Euclidean three-space have nonvanishing curvature, with constant Boozer speed g>0 and periodic Frenet frame. Normalize B0=1 and psi=r^2/2. Assume eta!=0 and leading helical transform nu!=0. Prescribe the QS strength coefficients B_n, which are homogeneous polynomials with coefficients constant in the toroidal angle, and the scalar profile coefficients. No stellarator symmetry is required.

For vacuum, solve the periodic first-order equation

    sigma'+nu(1+sigma^2+(eta/kappa)^4)
                      +2g tau(eta/kappa)^2=0.

Set a=eta/kappa, d=1/a, b=d sigma. At each radial level n>=2, the explicit polynomial recurrence (H3)-(H5) in `higher_order_reduction.md` reconstructs all but one coefficient of the transverse geometry. Its only freedom is f_n(phi)u^n in the binormal component. If the reduced terminal polynomial with f_n=0 is

    R_(n+1)^*=sum_(k=0)^(n-1)c_k(phi)u^(n-1-k)v^k,

then compatibility is exactly

    f_n=(n+1)c1/[n(n-1)nu d],
    c2=...=c_(n-1)=0,
    (n-1)nu c0+c1'+2(a'/a+nu sigma)c1=0.                 (A)

Thus physical second order leaves one explicit scalar differential axis condition, third order adds two, and fourth order adds three. No second-, third-, or fourth-order unknown shape functions remain. These are actual necessary and sufficient finite formal compatibility tests, not just function counts. Once the level-n test holds, the terminal completion constructs x_(n+1), with any prescribed QS B_(n+1), to complete P_(n+1).

Proof: `vacuum_reduction.md` Sections1-5 proves the second- and third-order statement and terminal equivalence. `higher_order_reduction.md` proves all levels and displays the fourth-order test. `audit_reduction.md` independently derives the free-function variation and audits all signs, shear shifts, homogeneity, and equivalences. Division by nu, a and kappa is part of the hypotheses. No implication for the resonant or curvature-zero cases is asserted.

## Theorem B: pressure extension and exact terminal identity (proved)

For the full MHS Boozer equations with I0=0 and S=(G+iota I)/B^2, the terminal compatibility is

    N C_N^M = sum_(A+B=N;A,B>=1)
        [A D_A.x_(B,theta)-B D_(A,theta).x_B]
        -N[IS]_N+partial_theta[beta S]_(N-2).             (B)

It contains N-1 real angular coefficient functions and is necessary and sufficient for smooth periodic terminal completion under Theorem A's geometric assumptions, provided the lower equations and the retained E5 equations hold.

On the phi-independent beta branch, force balance eliminates beta exactly by

    G_psi+iota I_psi+p_psi(G+iota I)<B^-2>_theta=0,
    beta=p_psi(G+iota I)/iota
                    *partial_theta^-1(B^-2-<B^-2>_theta).

This branch is forced to a finite order if that order has no periodic homogeneous magnetic differential modes; irrational nu suffices at every finite order. Resonant homogeneous modes require their own solvability conditions and are not discarded in (B).

Replace the first-order equation by

    sigma'+nu(1+sigma^2+a^4)+2g(tau-I2)a^2=0,

and use the explicit pressure sources in (H3)-(H5). The same elimination (A) applies. `pressure_terminal.md` gives beta through degree3, the pressure-corrected C3 and C4 sources in full coefficient form, and the precise resonance alternative. `higher_order_reduction.md` proves the all-level statement.

## Theorem C: circular vacuum limit and its exact quadratic coefficient (proved)

The vacuum sigma equation has the invariant integral identity

    nu integral(1+sigma^2+eta^4/kappa^4)dphi
                  =-2eta^2 integral_axis tau/kappa^2 ds. (C)

Consequently a planar axis forces nu=0. Any smooth bounded nearly-circular vacuum family has nu=O(epsilon^2). For

    gamma_epsilon(theta)=(R+epsilon rho(theta))e_R
                                  +epsilon zeta(theta)e_z,

with real periodic C5 functions rho,zeta, fixed eta!=0 and sigma(0)=sigma0, the first-order sigma shooting problem has a unique nearby periodic branch, and

    nu_epsilon=-epsilon^2 eta^2
       /[pi(1+sigma0^2+(eta R)^4)]
       * integral rho(zeta'+3zeta'''+2zeta''''')dtheta
       +O(epsilon^3).                                 (C2)

In particular rho=A cos(n theta),zeta=Z sin(n theta) gives the coefficient

    -eta^2 A Z n(n^2-1)(2n^2-1)
                      /[1+sigma0^2+(eta R)^4].

Proof: `vacuum_reduction.md` Sections6 and8, independently audited in `audit_reduction.md` Section8 and checked symbolically in `vacuum_near_circle.py`. The weighted torsion integral has vanishing first variation for every closed perturbation, so arbitrary second-order axis corrections do not change its quadratic coefficient. This is the first-order transform, **not** M10's fourth-order obstruction. Its sign is indefinite. It rigorously explains why the circular vacuum limit is singular for the nonresonant hierarchy.

## Theorem D: exact exclusion on a regular nearly-circular slice (proved)

In the stellarator-symmetric n=2 problem about a unit circular axis, take eta=-1, nu=1/4, P=p_psi(0)=1/8 and sigma0=0. Normalize the nonzero first curvature variation as cos(2phi), and write the first torsion variation as z cos(2phi). The necessary base and first-variation P5 conditions reduce to an explicit degree-eight polynomial F(z), with four real roots; every lower coefficient is rational in z. No one of these branches can extend to second order in the deformation amplitude, even allowing arbitrary second-order axis corrections and otherwise free higher scalar profiles.

Proof: `circular_theorem.md`. It supplies exact branch formulas, all exceptional-denominator exclusions, and an augmented three-minor of the second-order affine compatibility system that is nonzero in Q[z]/F. Irreducibility and nonvanishing have explicit finite-field certificates at prime107; this proves nonvanishing at every conjugate root, including all four real ones. `audit_circular_certificate.py` independently verifies all17 signed base/first-mode coefficients over Q, all18 matrix entries, both relevant minors, denominator guards, irreducibility, and the exact real-root count. This is an exact algebraic exclusion on the stated slice, not numerical residual evidence. The general three-parameter zero classification remains open.

The full eleven-variable first-order Jacobian has determinant -F'(z)/(5000(4z-1)^2) on the branch. Consequently each of the four real branches is an analytic graph over (eta,nu,P) near the certified point; the reduced obstruction factors through these three numbers on that branch and remains nonzero nearby. This is a local branchwise factorisation, not a globally single-valued orthogonal-residual norm.

## Theorem E: exceptional divisors on the eta=-1 slice (proved)

Keep a unit circular base, stellarator symmetry and a pure first curvature variation cos(2phi), and let z be its first torsion/curvature ratio. On the phi-independent particular beta branch through degree3, both exceptional strata of the generic exact elimination are excluded at second order in the deformation amplitude, for all real nu!=0:

    z=nu  (first-order solvability requires P=2),
    z=0.

The particular beta branch is forced if m nu is not an integer for m=1,2,3. Additional homogeneous beta modes at the remaining resonances are outside the assertion.

Proofs: `circular_exceptional.md` handles z=nu by exact cubic elimination and two augmented-minor resultants with coprime nonzero-nu factors. `audit_z0.md` handles z=0 by exact rational first-order elimination and two coprime augmented-minor numerators. Both proofs include compact finite-field Bezout certificates that preserve degrees and thereby certify coprimeness over Q, not merely a sampled modular rank. The fixed-nu exceptional branch and the z=0 determinants received independent exact checks.

On the complement nu*z*(z-nu)!=0, `circular_parametric.md` gives all lower data and the four reduced obstruction components as explicit rational functions of (nu,P,z), with one degree-eight branch polynomial F(nu,P,z). The full six-row augmented matrix and all20 necessary three-minors are exported in `runs/circular_parametric_normalized.json`. At coefficient rank below2, these minor conditions need not be sufficient. The separate one-auxiliary-variable system in `runs/circular_parametric_linear_system.json` is equivalent to affine consistency, including that rank-deficient locus. These are exact algebraic reductions; their generic real zero sets are not settled by the present theorem.

## Exact validation and present limits

Exact symbolic controls verify every retained equation of P4 separately: a nonclosed helical vacuum control (`vacuum_constant_control.py`) and a closed circular pressure control (`pressure_control.py`). Both have Euclidean symmetry and are finite formal controls only. Additional exact checks of the terminal variation n2..8 and pressure sources are in `audit_kernel.py` and `pressure_checks.py`; outputs are in `runs/`.

The third-/fourth-order scalar axis equations have not been shown inconsistent for every closed nonplanar axis. The positive Fredholm weight does not give a sign for its forcing. The nonclosed helical control satisfies the local third-order equations exactly, so closure or another global property must enter any universal exclusion. The factorisation and zero set of M10's fourth-order Lyapunov--Schmidt obstruction require a separate exact algebraic decision; a numerical three-point derivative test does not prove them.

The generic eta=-1 algebraic decision remains open: exact-Q Singular attempts on the full minor ideal, its pressure pseudo-remainders, and the smaller exact affine-consistency formulation timed out at180s,180s,300s respectively, all without an output basis. These are failed computations, not evidence that the ideals have or lack zeros. All runs have ended; their status files are in `runs/`.
