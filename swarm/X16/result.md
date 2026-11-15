# X16 result: exact exclusions and a finite algebraic reduction

**Lane finished with partial results; honestly stuck on the general remaining
local reductions. No FOUND. All runs ended.** No nonsymmetric vacuum E germ
on U was constructed, and no unrestricted rigidity theorem was proved.

Here E means Delta chi=0, div u=0, [u,grad chi]=0, u(chi)=1;
F=|grad chi|², G=grad chi.grad F, H=grad chi.grad G, and
U={G!=0,dF wedge dG!=0}. Statements are real and local unless expressly
described as global. The principal proof index is `theorem.md`.

## 1. Proved exclusions and rigidity

All items in this section have complete written proofs: **LEMMA evidence**.
Short polynomial identities are also checked exactly over Q with symbolic
parameters. No numerical nonexistence inference is used.

1. **The two-parameter similarity route is excluded.** Within the verified
   group of spatial similarities and affine potential changes, every effective
   two-dimensional subgroup capable of breaking magnetic symmetry reduces to
   centered dilation plus axial rotation, with

       chi=r^m exp(k phi)f(theta), real m, real k!=0.

   No such nonzero harmonic potential admits any normalized E witness on an
   open patch. Real formal germs on U are excluded too. E forces HF/G²
   constant, while infinitely many zeros of the harmonic angular ODE force
   incompatible values of that ratio. Only the scalar ODE identity is continued;
   no global extension of u is assumed. `theorem.md` Lemma 3/Theorem 5;
   `homogeneous.md` H2.

2. **Every finite polynomial rotation/screw quotient profile is excluded.**
   For every finite N>=0, real h and real k!=0,

       chi=exp(k phi) sum_(j=0)^N A_j(log r)(z-h phi)^j

   cannot be harmonic and admit E. Witness equivariance is not assumed.
   The highest invariant-determinant coefficient excludes h!=0; at h=0
   the next coefficient gives a nonzero quartic along an oscillator, with
   leading coefficient N(8N+5). N=0 is handled separately. `rotation.md`
   Section 5; exact symbolic-N and independent N=1 checks are included.

3. **Zero-drift translation scaling is excluded on U.** For chi=exp(z)f(x,y),
   the constant kappa=(B cross u).partial_z=partial_z psi cannot be zero.
   This covers arbitrary smooth/analytic witnesses on U because equivariance
   follows from uniqueness. The proof integrates a planar frame and obtains
   an impossible rational quadratic identity in log|(C-X)/X| with nonzero
   squared coefficient. Formal germs are also excluded when f(0)!=0;
   no formal singular-chart claim at f(0)=0 is made. Full proof:
   `translation_kappa_zero.md`. The generalized plane-wave family in
   `translation.md` Section 4 is another exact restricted exclusion.

4. **Several homogeneous branches are rigid or excluded.** Pure degree-zero
   homogeneity forces u Killing on G!=0. The additive-log branch
   chi=log r+f(n) reduces to a planar Liouville system; an affine or conformal
   witness in its intrinsic flat coordinates forces u Killing. The bounded
   degree-minus-one family r^-1[a phi+b log tan(theta/2)+c] is excluded on U.
   `homogeneous.md` H3-H6. These do not classify general degree m!=0 or
   general nonconformal logarithmic witnesses.

5. **No regular compact flux surface for an equivariant relative similarity.**
   With the precise hypotheses of `theorem.md` Theorem 9, no connected compact
   regular surface of a single-valued flux potential can occur for either a
   genuine spatial homothety/spiral similarity, or an isometry with nonzero
   real potential scaling. The flux law is K psi=lambda0 psi+c. Isometries
   are excluded by divergence, unbounded orbits, or angular monodromy. The
   homothety quotient would force a sphere, incompatible with nonvanishing
   tangent B. This includes tori, but does not decide local germs.

## 2. Exact reductions, without an existence decision

These are also written-proof statements, not approximate searches.

- Similarity/affine-potential covariance is verified, as are the exact
  two-variable reductions for translation, rotation, screw, homothety,
  spiral similarity and the additive-log character. The verified group is
  not claimed to be the unrestricted Lie-point symmetry group. Nonlinear
  potential reparametrization and the usual Kelvin potential transform do
  not supply additional universal symmetries. `theorem.md` Lemmas 1-4, 8.
- On U, u=(grad F cross grad G)/W, W=det(grad F,grad G,grad chi).
  For every isometry-scaling reduction, 2FH-3G²=lambda W with constant
  lambda. Harmonicity plus this third-order identity and one stated
  fourth-order equation is equivalent to E. `rotation_invariant.md`.
- Translation scaling is finite type on a dense real regular chart. Its
  fourth-order symbol is invertible there; the extra real singular factor
  cannot persist on an open Helmholtz patch. A rational moving frame in
  (p,a,b,v,kappa) has a single scalar Frobenius defect, explicitly computed
  with 612 terms. Its complete differential ideal has finite generators by
  Noetherianity. A real zero with the explicit U guards is equivalent to an
  analytic E germ, even if that algebraic zero is singular. Formal germs on
  this regular chart can therefore be realized analytically. The complete
  generic ideal and its real zero set have NOT been computed.
  `translation.md` Sections 3, 5, 7; `theorem.md` Theorem 12.
- On U, any isometry-scaling germ with nonzero real character would
  automatically have non-Killing u and no magnetic Euclidean symmetry.
  The same holds for pure homogeneity of degree m!=0. Thus these remaining
  branches cannot be dismissed as hidden symmetric examples. `theorem.md`
  Lemma 11.

The exclusions above are functional or all-orders arguments in their stated
classes. They do not identify the sharp first failing ambient 3D jet stage.
Complete dimension sequences or involutivity for every remaining two-variable
PDE were not obtained. No candidate arose for the conditional stage-10/11
checks requested in the mission.

## 3. Computational evidence and limits

- **CLAIM, exact finite field only:** at kappa=0, p=32003, the localized
  derivative ideal stabilizes and contains, with t=p_planar²>0,
  t*a+(t+1)² and t²*b²+(t+1)³. No Q membership certificate was obtained.
  The real kappa=0 exclusion in Section 1 is an independent analytic proof.
- **Undecided:** direct kappa=0 rational elimination, fixed-kappa=1 modular
  elimination, and fixed-kappa=1 elimination with U localization each reached
  a 300-second/4-GiB cap, exit 124, without a basis or decision. These timeouts
  are not evidence for nonexistence or for a positive residual floor.
- The exact generic-kappa model, including all U guards, is saved at
  `runs/translation_kgeneric_p0_U.sing`. It has five physical scalar variables
  plus a localization variable and only the first defect and its first/second
  derivatives. It was prepared but not run; it is not the completed ideal.
- All short exact checks passed, including independent raw-jet checks of G/W
  guards and an independent polynomial-denominator computation of the same
  Frobenius defect. Outcomes and caps: `runs/translation_run_status.json`.
  There were no numerical candidate searches in this lane.

## 4. Files and reproduction

Proofs: `theorem.md`, `homogeneous.md`, `rotation.md`,
`rotation_invariant.md`, `translation.md`, `translation_kappa_zero.md`.
Memory and decisions: `NOTES.md`.

Short exact checks, each run through the required wrapper:

    swarm/sw run X16 swarm/X16/check_core.py
    swarm/sw run X16 swarm/X16/homogeneous_verify.py
    swarm/sw run X16 swarm/X16/homogeneous_mminus1.py
    swarm/sw run X16 swarm/X16/rotation_affine.py
    swarm/sw run X16 swarm/X16/rotation_screw_top.py
    swarm/sw run X16 swarm/X16/rotation_poly_top.py
    swarm/sw run X16 swarm/X16/translation_check.py
    swarm/sw run X16 swarm/X16/translation_guards.py

The frame computation, independent audit and model builders are
`translation_frobenius.py`, `translation_frobenius_fast.py`,
`translation_symbol.py`, `translation_k0.py`, `translation_k0_q.py`,
`translation_kappa.py`. Their exact commands and Singular caps are recorded
in `translation.md` and the run-status JSON. Save new outputs inside X16/runs.
The older `homogeneous_check.py`/`homogeneous_zeros.py` outputs are exploratory;
the final homogeneous proofs do not rely on an unproved sign from those outputs.

## 5. What remains open and why the lane stops

General translation with kappa!=0, nonpolynomial analytic rotation/screw
profiles, nonzero-degree homogeneity, spiral similarity, and nonconformal
additive-log witnesses remain undecided. The spiral-polynomial leading-term
argument admits degenerate monopole-type leading profiles, so it does not
give an exclusion. No all-orders nonsymmetric germ or full vacuum no-go
theorem has been established.

The concrete translation algebra still exceeds the bounded elimination
attempts even after U localization; the larger generic parameter model is
unlikely to become easier by repeating the same calculation. The other
systems need a new structural identity or a different reduction. There is
no further promising bounded step from the routes tested here. A future
lane can begin with the exact differential ideal or the third-order
isometry identity, without repeating these reductions or restricted tests.

All direct writes stayed inside swarm/X16. Python used sw run X16; git and
bulletin operations used sw only. No packages were installed and no network
was used. No process remains running.
