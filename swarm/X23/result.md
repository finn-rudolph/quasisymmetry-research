# X23 final result

Status: **finished, partial classification with exact proofs**. No new
exceptional family, nonlinear nonsymmetric field germ, or toroidal
equilibrium was found. The unrestricted exceptional set remains
unclassified. The lane supplies a finite differential criterion and
complete exclusions/classifications in several natural classes.

All Python ran through `swarm/sw run X23`; all runs ended normally.
No process remains active. All artifacts are inside X23 and below2MB.
The main theorem index is `theorem.md`; current memory is `NOTES.md`.

## Established statements and evidence

1. **All separable axisymmetric vacuum profiles are nonexceptional.**
   For real a,C,b,d with aC!=0,

       chi=C phi+a(z^2-R^2/2)+bz+d log R,

   every local analytic or formal v in V(grad chi) at any U center
   is a Euclidean Killing field. The result includes arbitrary nonzero
   and generalized angular modes. Harmonicity shows this is exactly
   the additively separable family C phi+g(R)+h(z); the a=0 branch has
   no U. **Evidence: LEMMA, exact characteristic zero.** Two selected
   stage9 553-minor polynomials have gcd_Q=(d^2+1)^2. This is proved
   from exact Q degree bounds, degree-preserving modular polynomials,
   and exact Q(i) coranks. It is not a numerical parameter scan or an
   inference of real-root absence from modular factorization.
   Files: `full_separable_theorem.md`, `full_separable_audit.md`,
   `full_separable_*.py`, `runs/full_separable_*`.

2. **Eight whole homogeneous multipole classes are nonexceptional.**
   For aC!=0, full analytic/formal V(B)=Killing on U for

       chi=C phi+a rho^l P_l(z/rho),       l=2,3,4,5,
       chi=C phi+a rho^(-l-1)P_l(z/rho),   l=0,1,2,3.

   Arbitrary axes, centers, and nonzero amplitudes are included; the
   interior quadrupole also permits bz and is subsumed by item1.
   **Evidence: LEMMA, exact Q ranks** from16 nonzero modular minors
   at primes40009,40031 and X15's geometric upper bound, with written
   similarity and analytic/formal propagation proof.
   Files: `multipole_theorem.md`, `multipole_audit.md`,
   `multipole_certificate.py`, `runs/multipole_certificates.{json,txt}`.

3. **Finite differential-algebraic criterion for vacuum exceptions.**
   On W!=0 and transverse Hessian shear T!=0, V(B) is a constrained
   analytic connection on36 variables. Covariant row closure stabilizes
   by30 rounds. Exception is equivalent to vanishing of all30-minors
   of the resulting explicit recursively defined matrix AS IDENTITIES
   on a neighborhood. A conservative derivative bound is43 in B.
   This is not a universal finite-jet test at a singular chosen point.
   **Evidence: LEMMA, complete written differential/algebraic proof.**
   Files: `finite_criterion.md`, `vacuum_finite_audit.md`.

4. **Umbilic points do not give an open vacuum loophole.**
   T cannot vanish on an open W!=0 patch. For analytic vacuum data
   on U, both analytic and formal V(B) have dimension at most36 even
   at a center where T vanishes. The finite Lie_K spectral reduction
   includes generalized modes. Convergence and order-eight jet
   determination are retained only when T(center)!=0.
   **Evidence: LEMMA, geometric proof and formal differential-field
   argument**, in the same files as item3.

5. **Complete pressure classification for separated meridional modes.**
   For a real axisymmetric MHS equilibrium with regular flux and
   I(psi)!=0, suppose an invariant mode has

       v=A(R)e_R+R eta(R,z)e_phi+Z(z)e_z.

   On U, any non-Killing case is exactly X20's known hyperboloidal
   family. Divergence forces A=aR+b/R, Z=-2az+c; the new positive
   Frobenius obstruction excludes b!=0. The remaining branch forces
   I constant and

       t=sqrt(4(z-z0)^2-2R^2)>0,
       B=(2 sigma I(z-z0)/(Rt), I/R, sigma I/t),
       p=p0-3I^2/(2t^2), sigma=+1 or -1,
       eta_R=-4 sigma(z-z0)/(Rt), eta_z=4 sigma/t.

   G,W,dp,J.B are all nonzero throughout its real patch. Its surfaces
   are noncompact hyperboloids. The other branch has rank-one
   invariants and constant pressure. In particular there are no vacuum
   exceptions on U in this mode class. **Evidence: LEMMA, written real
   analytic/formal proof and exact symbolic checks.** Files:
   `pressure_classification.md`, `finite_pressure_audit.md`,
   `pressure_affine_check.py`, `runs/pressure_affine_check.txt`.

6. **Independent smaller separable invariant-sector certificate.**
   A direct84-by84 polynomial strain matrix proves only the two axial
   Killing fields occur among invariant C^6 or formal modes for all
   real separable vacuum parameters. Three degree42 minors have gcd1
   overQ. Item1 strengthens the analytic/formal result to all angular
   sectors, while this proof also supplies the C^6 invariant conclusion.
   **Evidence: LEMMA, exact Q polynomial determinants and symbolic
   verification.** Files: `vacuum_profiles.md`,
   `vacuum_separable_{matrix,certificate,check}.py`, corresponding
   `runs/vacuum_separable_*` outputs.

## Why the finite certificates imply statements about fields

The key new device is a spatial propagation lemma. At one regular
stage-L center, the kernel consists of the accepted symmetric-tail
tangent and therefore has zero low witness strain. A fixed minor and
its adjugate give an analytic identity Delta Q=C J. Continuing that
coefficient identity, then applying it to any actual/formal mode,
gives Delta S_v=0. The analytic determinant is not identically zero,
so formal integral-domain cancellation applies even at centers where
its value vanishes. No finite tail is assumed to extend to a germ.
This also avoids imposing angular periodicity on local modes.

The full-separable computations independently check exact parameter
seed residuals, compare every Jacobian entry with a second assembly
at eight center/parameter combinations, and verify withheld determinant
values. Rational rank bounds independently justify interpolation
lengths; no numerical assignment optimization is used as a proof bound.
All main arguments have separate proof/code reviews saved in X23.

## What remains open and handoff

- Arbitrary nonseparable axisymmetric harmonic f(R,z), including a
  complete treatment of non-invariant modes at general angular ratios,
  and arbitrary superpositions of multipoles.
- Solving the finite vacuum differential identities into explicit
  families, computing their codimension, or proving a finite-union
  classification of the exceptional locus. The matrices are given by
  an explicit finite construction, not expanded into scalar invariants.
- General symmetric pressure data (psi,P,I): the vacuum scalar
  harmonicity argument has current terms and supplies no general
  pressure finite-type theorem. The pressure classification here
  restricts the meridional shape of the mode, not just the background.
- General helical and translation profiles beyond prior accepted
  classifications. No new exhaustive classification is asserted there.
- Nonlinear branches and toroidal existence. X22 owns the nonlinear
  work at the known exceptions; this lane did not duplicate it.

The known angular vacuum exceptions k^2=1 and1/11 and known translation
exceptions are not excluded. No additional exceptional family emerged.
The useful next reduction is the nonseparable axisymmetric coefficient
system supplied by item3, or a separate pressure finite-type closure.
Those tasks require new differential elimination beyond the completed
finite-parameter and restricted-mode classifications here.
