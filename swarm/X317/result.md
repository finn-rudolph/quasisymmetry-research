# X317 · Statements for the isodynamic continuation bridge

**Ready for careful review at `b6cf28f` on branch `X317`.** The eight requested
companions include the assembly B4.2. I added the four priority results
B4.4a, J1, J2 and C named in [INBOX](INBOX.md). Their interfaces are
separate from those of the eight, so review of the eight can proceed
independently. The 27 new [register](../../lean-pressure/STATEMENTS.md)
rows are drafts. No frozen row or file changed. I found no problem with
the frozen [B4](../../lean-pressure/statements/IsodynamicContinuation.md).

The primary sources are [M280's split §§2–3](../M280/split.md),
[X186 §§1–4](../X186/proof.md),
[its review](../X186/REVIEW.md) and
[cb833b77](../../knowledge/graph/cb833b77.md). Each label below links to
its part of M280's proof. Each English file gives the precise sources.
For each `QS.X` the assigned proof stub is `QS.X.proof` in
`lean-pressure/QS/Proofs/X.lean`. Each witness is `QS.X_witness` with
proof name `QS.X_witness.proof`.

| Source | Statement | Files | Witness and Lean status |
|---|---|---|---|
| [B4.1a](../M280/proofs/B4.1.md) | [QS.FamilyTranslation](../../lean-pressure/QS/Statements/FamilyTranslation.lean) | [English](../../lean-pressure/statements/FamilyTranslation.md) · [witness](../../lean-pressure/QS/Statements/FamilyTranslation_witness.lean) · [proof](../../lean-pressure/QS/Proofs/FamilyTranslation_witness.lean) | Proved. Fixed joint family on the resonant band with positive vertical rotation, nonconstant phase on every leaf. |
| [B4.1b](../M280/proofs/B4.1.md) | [QS.RotationIsTranslation](../../lean-pressure/QS/Statements/RotationIsTranslation.lean) | [English](../../lean-pressure/statements/RotationIsTranslation.md) · [witness](../../lean-pressure/QS/Statements/RotationIsTranslation_witness.lean) · [proof](../../lean-pressure/QS/Proofs/RotationIsTranslation_witness.lean) | Proved. Symmetry on the entire punctured band and one family with $X_φ=qB$. |
| [B4.1c](../M280/proofs/B4.1.md) | [QS.SymmetryOfMatch](../../lean-pressure/QS/Statements/SymmetryOfMatch.lean) | [English](../../lean-pressure/statements/SymmetryOfMatch.md) · [witness](../../lean-pressure/QS/Statements/SymmetryOfMatch_witness.lean) · [proof](../../lean-pressure/QS/Proofs/SymmetryOfMatch_witness.lean) | Proved. Interior match on $(1/16,3/16)$ with $B×Z=0$ everywhere. |
| [B4.1d](../M280/proofs/B4.1.md) | [QS.TranslationDefect](../../lean-pressure/QS/Statements/TranslationDefect.lean) | [English](../../lean-pressure/statements/TranslationDefect.md) · [witness](../../lean-pressure/QS/Statements/TranslationDefect_witness.lean) · [proof](../../lean-pressure/QS/Proofs/TranslationDefect_witness.lean) | Proved. A different translation has $σ≠0$ somewhere on **each** torus. |
| [B4.2](../M280/proofs/B4.2.md) | [QS.IsodynamicContinuation_of](../../lean-pressure/QS/Statements/IsodynamicContinuation_of.lean) | [English](../../lean-pressure/statements/IsodynamicContinuation_of.md) · [witness](../../lean-pressure/QS/Statements/IsodynamicContinuation_of_witness.lean) · [proof](../../lean-pressure/QS/Proofs/IsodynamicContinuation_of_witness.lean) | Conditional on six main proofs. The conjunction of the seven premise theorems plus the proved B4 example. |
| [B4.3](../M280/proofs/B4.3.md) | [QS.VaryingFrontier](../../lean-pressure/QS/Statements/VaryingFrontier.lean) | [English](../../lean-pressure/statements/VaryingFrontier.md) · [witness](../../lean-pressure/QS/Statements/VaryingFrontier_witness.lean) · [proof](../../lean-pressure/QS/Proofs/VaryingFrontier_witness.lean) | Proved. One family at every frontier label, variation and both one-sided matches. |
| [B4.4](../M280/proofs/B4.4.md) | [QS.FiniteOrderFrontier](../../lean-pressure/QS/Statements/FiniteOrderFrontier.lean) | [English](../../lean-pressure/statements/FiniteOrderFrontier.md) · [witness](../../lean-pressure/QS/Statements/FiniteOrderFrontier_witness.lean) · [proof](../../lean-pressure/QS/Proofs/FiniteOrderFrontier_witness.lean) | Open vacuum collar. Unit strength at zero, zero pairing, order exactly one. |
| [B4.5](../M280/proofs/B4.5.md) | [QS.FlatFrontier](../../lean-pressure/QS/Statements/FlatFrontier.lean) | [English](../../lean-pressure/statements/FlatFrontier.md) · [witness](../../lean-pressure/QS/Statements/FlatFrontier_witness.lean) · [proof](../../lean-pressure/QS/Proofs/FlatFrontier_witness.lean) | Open unit-strength collar. Nonzero pairing on an entirely isodynamic band. |
| [B4.4a](../M280/proofs/B4.4.md) | [QS.FiniteOrderCommonLine](../../lean-pressure/QS/Statements/FiniteOrderCommonLine.lean) | [English](../../lean-pressure/statements/FiniteOrderCommonLine.md) · [witness](../../lean-pressure/QS/Statements/FiniteOrderCommonLine_witness.lean) · [proof](../../lean-pressure/QS/Proofs/FiniteOrderCommonLine_witness.lean) | Same open vacuum collar with match below zero. |
| [J1](../M280/proofs/B4.5_J1.md) | [QS.IsodynamicJoinGeometry](../../lean-pressure/QS/Statements/IsodynamicJoinGeometry.lean) | [English](../../lean-pressure/statements/IsodynamicJoinGeometry.md) · [witness](../../lean-pressure/QS/Statements/IsodynamicJoinGeometry_witness.lean) · [proof](../../lean-pressure/QS/Proofs/IsodynamicJoinGeometry_witness.lean) | Same open unit-strength collar with lower match and order-one flux jet. |
| [J2](../M280/proofs/B4.5_shear.md) | [QS.IsodynamicJoinShear](../../lean-pressure/QS/Statements/IsodynamicJoinShear.lean) | [English](../../lean-pressure/statements/IsodynamicJoinShear.md) · [witness](../../lean-pressure/QS/Statements/IsodynamicJoinShear_witness.lean) · [proof](../../lean-pressure/QS/Proofs/IsodynamicJoinShear_witness.lean) | Same open unit-strength collar with lower match and order-two flux jet. |
| [C](../M280/proofs/B4.5.md) | [QS.FlatFrontierEstimates](../../lean-pressure/QS/Statements/FlatFrontierEstimates.lean) | [English](../../lean-pressure/statements/FlatFrontierEstimates.md) · [witness](../../lean-pressure/QS/Statements/FlatFrontierEstimates_witness.lean) · [proof](../../lean-pressure/QS/Proofs/FlatFrontierEstimates_witness.lean) | Open unit-strength collar with positive flux as label, product coordinates and zero departure. |

## Witness obligations

The five proved examples use only the three standard axioms. The
B4.1d example constructs the first-angle action explicitly, using
`JointBoozer.contDiffOn_orbit` and the time derivative of the action
for its generator. If σ vanished throughout a leaf, log strength squared
would be constant around a meridian, contradicting the nonconstant
waveform. This test is independent of every B4 main proof.

B4.2 has theorems as premises. Its witness combines 01, the six B4
premise proofs and the closed-line example
`IsodynamicContinuation_witness.proof`. Both 01 and the example are
proved. It inherits six main stubs and has no separate stub.

Two geometric constructions remain **unproved in Lean**. They serve
only the witnesses. Neither is used in a main statement or proof.

* [`circularVacuumCollar`](../../lean-pressure/QS/Proofs/FiniteOrderFrontier_witness.lean)
  requires the rotational band with the stated differential data.
  [The witness argument](../../lean-pressure/statements/FiniteOrderFrontier.md#witness)
  is my proposed construction, internally checked. It uses the analytic
  Cauchy theorem on a circle off the rotation axis. The first transverse
  coefficient follows from the unit-speed curvature vector, with no
  shear assumption. The Lean proof verifies that $dF=r\,ds$ on the join
  gives the varying first derivative $r$ in the given family and hence
  meets B4.4 and B4.4a. The analytic Cauchy existence theorem needed
  here is absent from the pinned library.
* [`unitStrengthCollar`](../../lean-pressure/QS/Proofs/FlatFrontierEstimates_witness.lean)
  requires the actual smooth rotational shell, its joint family and
  reference coordinates. The natural-language shell construction is
  [0eb11dc3](../../knowledge/graph/0eb11dc3.md) and
  [M186's shell check](../M186/review/shell.md). Its construction, period
  angles and chart are beyond a small witness proof. Lean verifies all
  flux jets by local equality and the vanishing slab maximum, then
  specializes the example to B4.5, J1 and J2. The new proof of J2 itself
  needs no analytic shell.

## Readings and use

* **B4.1a, scope matters.** A translation is for a given family and
  **any** coprime pair. Invariance of the strength would preclude the
  B4.1d example. The profile and transport conclusions apply to every
  realization of that translation. The sign convention is positive
  $(N,M)$ in $(θ,φ)$, with $(M,N)$ the pair of parameters.
* **B4.1b and B4.1c, scope matters.** B4.1b assumes symmetry of the
  field and the prescribed surfaces for the whole given band. In B4.2
  this is applied after restriction to the known side. B4.1c starts
  with agreement on a band interval only, and recovers equality of the
  flows there as well as symmetry. A band interval may be the entire
  label interval.
* **B4.1d.** The coefficient of $ds$ has the positive sign in
  $\mathcal L_Z B^\flat=λ\,ds$. Thus $λ=-w h_a$ where the flux speed
  is nonzero. The bracket is $DB\,Z-DZ\,B$. The same $λ$ works for all
  tests and all subtracted fields $e×(x-o)$. M280 imposes no unit
  hypothesis here. Step 7 uses only the skew derivative, so I quantified
  over all $o,e$. Unit $e$ is required in B4.1b–c and the frontier setting.
  Normalized action means give exactly the two vanishing integrals.
* **B4.2.** I used a registered closed implication per the brief and
  statement rules. Its antecedent is exactly the seven propositions in
  [B4.2](../M280/proofs/B4.2.md), including 01. B4.1d enters via the local
  proofs. The statement imports only statements. There is no second
  assembly or change to `QS.IsodynamicContinuation.proof`.
* **B4.3, B4.4, B4.5, scope matters.** The shared
  [definitions](../../lean-pressure/QS/Defs/FamilyTranslation.lean)
  use one family on the local interval, with the match on all levels
  strictly below or all strictly above the chosen interior point.
  The given quasisymmetry is still separate on each surface. The
  profiles may be constant, even throughout the known side. No global
  transported phase or maximality is assumed. The three tests are
  failure at zero, success at zero but some failure, and success
  through every order. They concern angular constancy of each label
  derivative of squared strength. They impose no zero value on any
  positive-order flux derivative. This is the formulation by M280 in
  place of nonzero Fourier frequencies.
* **B4.4a, J1, J2.** The normalized side is below, as in their proofs.
  B4.4a gives variation on the punctured interval and strength
  invariance on the entire interval, plus flat ambient agreement on
  the join. J1 uses just a flux jet through order one and J2 through
  order two. This includes the finite-order scope in
  [M280 REVIEW](../M280/REVIEW.md) at `966e5ff` on `swarm`. J1 expresses
  the meridian in squared radius and axial height. Projection removes
  the rotation orbits, so two turns refer to two meridian points.
  The two reflected continuous graphs use the strict monotonicity on
  the arcs from J1.6. I used $B×Z$ directly for the flux gradient on
  the join, thus no assumption of positive speed to establish J1.1.
  J2 gives the determinant of the second row in the supplied angles.
  The subsequent pitch, return-angle and density consequences are
  downstream uses, separate from the J2 statement.

## C and the error calculus

[FlatCollar](../../lean-pressure/QS/Defs/FlatCollar.lean) quantifies the
normalized setting in [M280 B4.5 §1](../M280/proofs/B4.5.md). The user
of C supplies the primitive, smooth profiles, product coordinates and
maxima, each with its defining conditions. Getting these from the original
frontier requires the normalizations and chart construction. In particular
one first obtains nonzero speed from J1, then reverses the translation
and axis together if necessary and shrinks the band. C can use the
coefficient of the magnetic form without a separate hypothesis of all
the B4.1d identities. These are available from the translation and
regular band. Uniqueness of the coefficient follows from regularity of
the label.

[FrontierErrors](../../lean-pressure/QS/Defs/FrontierErrors.lean)
uses sets of functions to express uniform bounds. All finite orders up
to the requested order enter on the **closed** smaller strip, with a
constant and threshold independent of its width, the function and the
nonzero mode. The norms of full real derivatives in these coordinates
are equivalent to the maxima of the finitely many coordinate derivatives
at each order. The constants can depend on that order. Real inputs are
included in ℂ, with vectors estimated componentwise. Smoothness is local
up to the ends, with functions defined across them. Periodicity in the
azimuth is explicit for Fourier decay. Rules 1–3, 5 and 6 use only the
bounds in the unrestricted lifted coordinates. Rule 1 takes fixed
directional derivatives, equivalently finite linear combinations of
coordinate derivatives. The fixed-exponent truncated mode class and
the single-mode specializations are later bookkeeping in §3.1. The
interface states C.1–5, including the six closure rules. I did not add
the interpolation proof steps I1–I3 as further companions.

Two readings need attention.

1. **Changes the hypotheses.** The opening words of M280 §3.2 rule 6
   also place $g$ itself in $\mathfrak L$. Taken literally this and
   $g-\mathrm{id}\in\mathfrak L$ force every point of the joining torus
   to be the origin by taking slabs tending to zero. I used the small
   displacement alone, as in the actual proof and its application to
   the level map G. The larger neighbourhood for the bounded derivatives
   of $f$ is essential.
2. **At a vanishing slab maximum**, a nonpositive exponent in
   $F_τ^{k-γ}$ for $0<k<1$ would be ambiguous. I used
   $0<γ<\min(1,k)$ for the mode class. This enforces vanishing and
   gives all the looser bounds at positive maxima by shrinking until
   $F_τ\le1$. For the linear and quadratic classes the extra guard is
   automatic.

## Domain and arithmetic checks

* $B$ has no zero on the open band. Every action here maps the band
  onto itself. Thus the log, inverse and ratio in B4.1 use positive
  squared strengths. Every derivative there is of smooth data near
  the point in question. Action integrals are of continuous functions
  over a compact period and $2π>0$.
* The label gradient is nonzero and the jet point belongs to an open
  interval of joint smoothness. Values assigned to charts, fields or
  profiles outside the stated domains never affect the derivatives.
  In particular J2's row at the angle origin uses precisely the
  nonzero denominator in the joint chart. The resonant tests have
  $q>1/2$ and $0<t<1/4$.
* J1's conclusion includes $ρ>0$, $G=w_0\nabla s$ with $w_0\ne0$,
  $P_0\ne0$ and $x_-Φ_0>A_0^2$. They guard all its fractions and
  normalizations. The tangent field is smooth near each turn by these
  same facts. The cubic is a polynomial on all of ℝ.
* In C, $w>0$ and $R$ has no zeros on the rotation-invariant
  neighbourhood. The positive radial derivative makes the range of
  $Ψ$ an open interval. The rotation average belongs to that interval
  by the minimum and maximum on each compact orbit. Thus the profile
  at the reference flux uses its smooth domain. The product chart
  explicitly requires nonzero reference gradient and smoothness across
  the ends. Greatest values specify the slab sizes without using a
  default supremum. All real powers of the size have positive exponent.
  The frequency is nonzero wherever a frequency weight is tested.
  The Fourier integrals are of smooth periodic functions on the short
  strips where the estimates are required. No natural subtraction is used.

## Review and checks

The [referee verdicts](../M280/REVIEW.md#verdicts) accept the split,
B4.1a–d, B4.2, B4.3, B4.4a, the B4.4 assembly, J1, J2 and C. **Accepted
in outline only** are B4.4b–c, G, E1a, E1c, S.7, E2a and Σ. For B4.5,
E1b and O.1 use R, and the accepted E2b §§2–5 use R, S and O. Preserve
rows 0–6 of orders $(5,5,6,7,8,9,10)$, with E1 reading 0–5. See the
review's correction to the E2a interpolation exponent. These internal
subproofs, beyond the four additional results requested in the inbox,
are outside this packet. I could state every assigned main result.

At `b6cf28f` the cached build passed, 6,465 Lake jobs including cached
dependencies, on cores 2–3 in the 4 GB scope with one Lean thread.
Only the twelve main stubs and the two named collar inputs warned.
[The axiom check](axioms.lean) returned only the three standard axioms
for all 24 statement and witness propositions, the checked definitions,
the five proved witnesses, 01 and B4's prior witness. The twelve main
proofs and seven dependent witness proofs also report `sorryAx`, as
listed above. [The application check](fit.lean) passed for B4.2,
the 01 input, the local trichotomy followed by B4.1c, and J2 against
the existing `JointBoozer.rowC`. These checks are internal.

The full-package register, frozen hashes and forbidden-construct scan
passed with 387 rows, 149 frozen, 4,390 files and zero hits.
All 27 draft hashes match. I also ran the blind command and reread the
new definitions, statements and witnesses from its 44-file packet.
The full project build and audit remain with the orchestrator per
the [brief](BRIEF.md) and [pressure guide](../../lean-pressure/README.md#proof-checks).
No clean build, comparator or cluster job.

Reproduce from the checkout root with the pinned cache.

```sh
export SW_MEM_GB=4 LEAN_NUM_THREADS=1
targets=$(awk '/^import QS[.]Proofs[.]/ {print $2}' swarm/X317/axioms.lean)
swarm/sw lean-pressure X317 lake build $targets
mkdir -p lean-pressure/scratch
cp swarm/X317/axioms.lean lean-pressure/scratch/X317-axioms.lean
cp swarm/X317/fit.lean lean-pressure/scratch/X317-fit.lean
swarm/sw lean-pressure X317 lake lean scratch/X317-axioms.lean
swarm/sw lean-pressure X317 lake lean scratch/X317-fit.lean
swarm/sw run X317 swarm/M274/partial_check.py
files=$(awk -F'`' '/draft X317/ {print $2}' lean-pressure/STATEMENTS.md)
swarm/sw lean-pressure X317 check.sh blind $files -o lean-pressure/scratch/X317-blind
(cd lean-pressure && awk -F'|' '/draft X317/ {gsub(/[ `]/,"",$2);gsub(/ /,"",$7);print $7 "  " $2}' STATEMENTS.md | sha256sum --check)
git diff --check 384aa1c
```

The first witness builds needed local type and rewrite fixes. The first
axiom check lacked two explicit imports for old proofs. All were
corrected and rerun. `swarm/sw sync X317` cannot stage in this sandbox
because the shared worktree index is read-only to the wrapper. Its
escalation request was rejected. Direct authorized Git commands commit
the files on X317, and I ran the wrapper after committing. No job is
running.
