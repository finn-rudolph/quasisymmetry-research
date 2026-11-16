# X31 final result

**Finished 15 November 2026. All runs ended. No exact quasisymmetric field
was constructed; the general vacuum third-order question remains open.**
This lane independently verifies and strengthens M23, constructs an additional
MHS component, and proves complete higher-order exclusions for the two explicit
components studied.

## Scope and order convention

Use X28's smooth formal Boozer hierarchy with a regular axis, positive
curvature, B0=eta=1, arclength s and psi=r^2/2. Unless stated vacuum, use
the phi-independent particular beta branch. Physical orders3,4,5 mean
completion of P4,P5,P6 respectively. All constants/profiles and denominators
are specified in the proof files. Formal expansions are not convergent fields.
The main theorem index is `theorem.md`.

## 1. M23's three closed examples: independently verified and certified

**Evidence: certified numerical existence/embeddedness proofs, plus exact
inherited hierarchy identities and independent80-digit numerical checks.**

For rho=I2/nu=0,1/5,2/5, refined the three M23 examples and proved that each
has a unique closing parameter pair in an explicit radius1e-35 box. The proof
uses a separate Bishop integrator with rigorous analytic Taylor-tail bounds,
Arb interval arithmetic and interval Newton. A further interval-separation
and tangent-monotonicity argument proves all three axes are embedded,
regular, closed and nonplanar.

Using M23's reconstructed coordinate coefficients as inputs, P2's independent
Cartesian/Fourier E1-E5 assembly converges with Fourier cutoff. Dense float64
projection eventually reaches a derivative-amplified floor around1e-9.
A separate literal P2 assembly with independent mpmath differentiation at80
digits resolves that issue: all retained coefficients are below2.6e-79
at two non-special points on each geometry. No discrepancy with M23's
third-order identities was found.

The supplied M23 JSON rounded its parameters to10 decimals, giving actual
closure errors5e-10..9e-10; the refined certified data replace those rounded
values. All three original MHS examples fail fourth order on the specified
beta branch: F4 is rigorously separated from zero, approximately
-8.05999,-5.80669,-1.91713. Thus they also fail fifth order.

Files: `closure_proof.md`, `crosscheck.md`, `closure_mp.py`,
`closure_arb.py`, `embedding_arb.py`, `closure_checks.py`,
`p2_crosscheck.py`, `p2_pointwise_mp.py`; certificates and residuals in
`runs/closure_*.json`, `runs/embedding_arb.json`, `runs/p2_pointwise*.json`.

## 2. A new third-order MHS component outside zero quadrupole

**Evidence: exact rational-polynomial identities and certified real roots.**

For A>1, omega>0, real J, and nu!=0,omega, prescribe

    kappa^2 = A+sqrt(A^2-1) cos(2omega(s-s0)),
    tau = J-omega/kappa^2,
    sigma = kappa'/(omega kappa),
    I2 = J+(nu-omega)A.

Then

    P=(1-nu/omega)kappa'/kappa,
    T=(omega-nu)(A-1/kappa^2)

are nonzero. Exact elimination proves that third-order solvability is
equivalent to one explicit polynomial H(A,J,omega,nu)=0, with every scalar
profile given by an explicit rational function. The complete formulas and
proof are in `pressure_new_family.md` and
`runs/pressure_frequency_solutions.json`.

On the three certified embedded geometries from item1, this supplies seven
certified third-order branches: one for rho=J/omega=0 and three each for
rho=1/5,2/5. Their transform values are approximately

    rho=0:   1.408126588531,
    rho=1/5: 0.060689594367, 0.243471789541, 1.364336192571,
    rho=2/5: 0.119697978922, 0.301799826673, 1.245219122013.

Uniform Arb sign brackets over the entire certified geometry boxes prove
the roots exist. All seven are nonresonant through the relevant beta orders.
Independent80-digit direct E1-E5 checks on one branch per geometry agree to
better than1e-49, limited by the saved transform-root precision.

A small exact example is (A,omega,nu,J)=(2,2,1,0), with
I2=-2, pp=-4, b20=5/4, b02=-1/4, c30=-5/48, c12=-31/16,
j2=-15, I4=-77/4. General-jet and specialized exact engines both verify
third order. That example fails fourth order; its closure is not asserted.

## 3. Complete fourth/fifth-order decision for the new component

**Evidence: exact Q algebra, exact Sturm classification, certified geometry
and interval obstruction.**

Fourth order forces nu=2omega, because the profile-independent coefficient

    C42[kappa^4] = -4(nu-2omega)(nu-omega)^2/5

must vanish. It excludes all seven closed branches above. On nu=2omega,
exact elimination leaves three integer polynomial equations in
(A,r=J/omega,x=omega^2). An exact Q quotient dimension58, an independently
verified squarefree degree58 rational univariate representation, exact
Sturm root counts and exact rational sign tests prove there is **exactly
one** physical point A>1,x>0:

    A ~ 1.1047775668716118,
    J/omega ~ 0.46400890482514985,
    omega^2 ~ 0.0226128023242979265.

It is independently certified by a radius1e-30 interval-Newton box. Its
half-period symmetry axes are skew, with certified scalar triple product
-0.13685730993518885... separated from zero. The resulting nonzero screw
pitch prevents closure after every possible number of curvature periods.
Therefore **no closed member of the entire new component passes fourth
order**, on the stated beta branch.

The unique physical fourth-order point also fails fifth order: an exact
symbolic coefficient independent of the new fifth-order parameters satisfies

    C54[kappa^4] in [8.509375280072112197767e-5 +/-6.39e-27].

Consequently **no member of the entire new component passes fifth order**.
The earlier50/70-digit least-squares failure is superseded by this rigorous
coefficient exclusion.

Proofs: `pressure_new_family.md` Sections4-7 and
`fourth_complete_theorem.md`. Sources/certificates:
`pressure_frequency_double.py`, `fourth_complete_dimension.sing`,
`fourth_complete_rur.py`, `pressure_fourth_candidate_cert.py`,
`pressure_fifth_exact.py`, and corresponding `runs/` files.
The parent independently reran the exact Q dimension, RUR/Sturm classification
and fifth coefficient interval checks; all passed.

## 4. Exact fifth-order exclusion of M23's entire nonconstant class

**Evidence: exact over Q, with a rational Bezout identity verified by
multiplication; independent direct equation audit.**

For every A>1, real nu!=0 and real I2, the M23 class

    kappa^2=A+sqrt(A^2-1) cos(2nu(s-s0)),
    tau=I2-nu/kappa^2, sigma=kappa'/(nu kappa)

cannot complete fifth physical order on the particular beta branch, even
on an open axis arc. All scalar profile freedoms and the I2=0 boundary
are included. Six necessary reduced polynomials plus the valid saturation
have a rational Bezout identity equal to1. The parent independently
regenerated and multiplied it: `EXACT_Q_BEZOUT_PASS` (109 seconds).
An independent direct E2 degree-six computation in a separate polynomial
ring and an exact lower-order audit also pass.

Proof: `fifth_theorem.md`. Compact reproduction:
`fifth_certificate_check.py` / `fifth_certificate.sing`.
Models: `fifth_build.py`, `fifth_reduce.py`, `fifth_complete.py`.
The expanded Bezout multipliers would be90MB and were not retained under
the2MB-per-file protocol; the small explicit generator/proof driver
reconstructs and verifies the identity in memory.

## 5. Vacuum and other restricted results

**Evidence: written proofs and exact rational-polynomial certificates.**

- Constructed the complementary P!=0 seven-dimensional vacuum flow chart.
  Together with M23's T!=0 chart it covers every nonzero real quadrupole.
  The orbit must still stay in one algebraic hypersurface. This is an
  exact reduction, not a classification of its invariant set.
- Proved formal rigidity at a specific stellarator-symmetric zero-quadrupole
  point: eta=nu=kappa(0)=1, b2=u^2/2, kappa even, P odd, T even, T(0)=0,
  c21=c03=0. Exact finite elimination plus a lowest-order argument forces
  kappa=1,P=T=0,tau=-1 as formal series. Analytic germs are therefore
  nonclosed helices. Smooth flat perturbations are not excluded by this
  formal/analytic statement.
- For periodic MHS data with constant P,T, second order forces a helix
  or P=T=0. Thus constant quadrupole gives no additional closed component.
- In the enlarged matching-frequency ansatz kappa^2=A+B cos(2nu s),
  sigma=kappa'/(nu kappa), tau=I2-nu(1+D)/(2kappa^2), D=A^2-B^2>0,
  second order already forces D=1 for nonconstant positive curvature.

Files: `vacuum_theorem.md`, `vacuum_other_chart.py`,
`vacuum_zero_audit.py`, `pressure_constant_quadrupole.md`,
`pressure_ellipse_exclusion.md`. Independent cross-review:
`vacuum_closure_audit.md`.

## 6. What remains open and why the lane stops

The general vacuum question in the brief is **not decided**. Neither an
axis with general varying quadrupole satisfying vacuum third order and
closure, nor a theorem excluding all such axes, has been obtained. The
two rational flow charts, their nonlinear invariant sets and the remaining
singular quadrupole-zero strata are not classified. The normalized singular
slice theorem does not cover them. No tractable global jet elimination or
sign/closure argument emerged from this lane; a dimension count alone is
not a proof.

Other MHS axis components outside the two explicit classes remain open,
as do resonant homogeneous beta branches. The original closed G0 examples
are resonant, so their higher-order exclusions must retain the particular-beta
hypothesis. Whether the original G0 fourth-order locus itself contains a
closed member was not settled; its fifth-order exclusion already prevents
an exact field in that class/branch. No all-order convergence theorem or
universal nonexistence theorem follows from any result here.

The lane stops with its cross-check and explicit-family questions answered,
and an honest impasse on the remaining global vacuum problem. No job is
still running, no package was installed, no network was used, and every
written artifact is inside `swarm/X31/`.

## Reproduction

Run Python only via the wrapper, for example:

    swarm/sw run X31 swarm/X31/closure_arb.py
    swarm/sw run X31 swarm/X31/embedding_arb.py
    swarm/sw run X31 swarm/X31/p2_pointwise_mp.py
    swarm/sw run X31 swarm/X31/p2_pointwise_mp.py --new
    SW_TIMEOUT=360 SW_MEM_GB=3 swarm/sw run X31 swarm/X31/fifth_certificate_check.py
    swarm/sw run X31 swarm/X31/fourth_complete_rur.py
    swarm/sw run X31 swarm/X31/pressure_fifth_exact.py --audit
    swarm/sw run X31 swarm/X31/vacuum_zero_audit.py

Normal `pressure_fifth_exact.py` regenerates the exact fifth-order
coefficients in about70 seconds; `--audit` replays the interval certificate
in under one second. Consult the proof files for each full regeneration
chain. Historical failures and superseded numerical attempts are retained
in `NOTES.md` and `runs/` without being counted as positive evidence.
