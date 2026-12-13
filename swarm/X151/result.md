# X151 — Real pressure axes through level six

**Yes, the closed axis must be a circle.** More strongly, on the
branch in [the brief](BRIEF.md) there is no real smooth moving
germ of the ten identities. Curvature, torsion and tilt are constant
on a connected interval. The result allows all real profile
constants, including $p_\psi(0)=0$, with one fixed choice along
the orbit, $k>0$ and $\nu\ne0$. No reflection or prior analyticity
is assumed. **CLAIM with written proofs and exact internal checks,
pending independent review.** Start with [closed.md](closed.md)
and the [review guide](verification.md).

For spatial closure a constant helix has constant vector
$\tau\mathbf T+k\mathbf B_{\rm Frenet}$. Its product with the
total displacement is $\tau\mathcal L$. Thus any closing length
forces $\tau=0$. An immersion can cover the circle repeatedly.
An embedded axis has $k\mathcal L=2\pi$. This uses the actual closing
length, never an assumption about closure in a shorter period.

## Results and evidence

Each new mathematical result below has grade **CLAIM**. The linked
calculations are exact and internally checked. The accepted inputs
keep their own grades.

* [Theorem L](algebraic_rigidity.md) excludes every moving real
  algebraic germ through level six. This addresses the real part of
  [the algebraic problem](../../knowledge/graph/e8042d77.md).
  The shortest proof uses the **ACCEPTED** real bounded-pole
  exclusion of [X87](../X87/REVIEW.md#L219). The general
  [real rigidity question](../../knowledge/graph/c94dfb8a.md)
  then follows using [X153's ACCEPTED theorem](../X153/REVIEW.md)
  on a regular analytic subarc and [X85's ACCEPTED
  constant-curvature theorem](../../knowledge/graph/121e6f10.md).
  The local analytic reduction and the treatment of $G=0$ are
  given in [closed.md](closed.md). If only periodic rigidity is
  needed, [a shorter finish](periodic.md#a-shorter-finish-if-only-periodic-rigidity-is-needed)
  uses the two turning values of $k^2$ to omit the final
  continuation and resultant tests.
* [Theorem P](level5.md) classifies even the first **six** rows.
  Every moving solution has
  $k^2=A+\sqrt{A^2-1}\cos(2\omega(s-s_0))$, $A>1$,
  $\sigma=k'/(\omega k)$ and
  $\tau=I_2+(1-\nu/\omega)A\omega-\omega/k^2$.
  The only possibilities are $\nu/\omega=1$ (M23) and $2$
  (X31), with their scalar profile tests. [Period and symmetry](periodic.md)
  gives $\nu\mathcal L/\pi\in\mathbb Z$ and the two-normal
  spatial return condition. The [brief's projected moment](BRIEF_NOTES.md)
  rules out every closing multiple for X31's second type.
  [Proposition Q](ellipses.md) excludes **both** types locally at
  level six. This second route uses no general level-six pole
  theorem or strength gauge.
* [Proposition R](quartic.md) preserves the circle conclusion
  with arbitrary degree-four homogeneous $\beta$ modes, both phases,
  if lower degrees are particular. It proves the quartic coefficients
  must also be particular. X153 enters only on the unforced lower rows.
  [Applications](applications.md) combines this with the reviewed
  coverage arguments of S6. On a definite disk of nonzero phase
  speed, (A) there implies formal rotation, including initial
  denominator at least **four** and no constant rational initial
  interval. For analytic physical fields with nonconstant pressure
  it gives rotation of the field and the given tori throughout.
  Smooth full-profile data give actual rotation locally and through
  the connected interval of nonzero pairing with the action generator.
* [Proposition S](circles.md) gives the converse for **leading**
  data. For a chosen $k,\sigma,\nu,p_\psi(0)$ as above, the necessary
  value $2I_2/\nu=k^2(1+\sigma^2)+k^{-2}$ is attainable by explicit
  analytic axisymmetric equilibria, with higher profiles allowed to
  adjust. [Three exact examples](circle_jets.txt) give all the
  required constants from the fields themselves. All ten rows
  vanish, including in the case of zero first pressure derivative
  and nonzero next coefficient.
* [Theorem T](response.md) gives the response to new constants at
  **every order** using a scalar potential for an area-preserving
  shape variation. For shape degree $m\ge4$ the rank on a moving
  real curvature arc is $m+2$. At $k'\ne0$ two derivatives of the
  high coefficients suffice for recovery. For $m=5$ on both moving
  level-five families, only first derivatives of those three
  coefficients are needed. The [rank conditions](response.md#exact-rank-using-one-derivative)
  describe exactly when one derivative leaves one free direction.
  The same formula gives the exact formal freedom on constant data.
* Additional local reductions include [A](algebraicity.md) from
  a curvature–torsion relation, [B](constant_T.md) for constant
  shifted torsion with a real nonperiodic lower-order example,
  [M](norm_algebraicity.md) and the [critical amplitude](critical_amplitude.md)
  from algebraic norm, and [N–O](angular_lift.md) for the angular
  conic. X153 uses related calculations and proves its own
  algebraicity implication. These extra reductions are optional
  for the general smooth theorem.

## Structure and limits

**Structural deduction, CLAIM.** The local equations impose much
stronger restrictions than the period tests alone. The signed
quadrupole factors control the norm at all finite curvature values.
A subtraction from $C_{43}$ cuts the leading degree from 13 to 7.
At infinity, common profiles prevent mixtures of different pole
types. Compactness then forces a few meromorphic identities even
when the series at one place still have free coefficients. Only
two moving geometries remain by level five. The [guide](verification.md)
gives the exact order of the arguments.

**What did not work.** The H6 integrating factor yields no sign
in this argument. Both surviving geometries have zero mean tilt,
so that condition alone cannot exclude either. The spatial moment
loses control near resonance in total curvature. Spatial closure
of the first family with **only** its level-five profile tests
remains unsettled here. The constant-shifted-torsion example in
[B](constant_T.md) shows why a level-four local obstruction of
that scope cannot work. Direct projections on unreduced coefficients
and some leading-face tests were inconclusive. [NOTES](NOTES.md)
records them, corrections and superseding checks. No inference
rests on failed runs, modular searches or numerical orbits.

**What is outside the theorem.** The real-axis proof uses reality
of the profiles and of the initial arc at essential steps. I have
no general complex theorem. For Question 1 the early transported
modes, slow phase and lack of a definite regular disk are separate.
Formal rotation alone is insufficient here to conclude smooth
angular rotation in the presence of a flat defect. Nor do the
finite tests give a general existence theorem.

## Verification and next steps

[Reproduction details](verification.md) · [driver](replay.py).
The [36-driver run](replay.txt) and [two further
checks](controls_replay.txt) reproduced all 38 individual transcripts
byte for byte. The exact checks use the workstation with 2 GB
and run sequentially. The comparisons include M23/M141
on free jets, direct Laurent substitutions, and M23/X31 plus E1
and E2 on the moving families before any profile pivots.
All runs have ended. There are no pending cluster requests.

**Next work, proposed estimates.** First review the algebraic
exclusion independently, in particular the zero-speed residue,
the two fractional spin resonances and the mixture tests. Allow
one referee session of 3–5 hours with four cores and 2–4 GB.
The algebraic review can use the accepted X87 exclusion before
reviewing the stronger level-five result separately. For an
additional research session I would use (T2) to separate the
transported first three harmonics from the new scalar coefficients
on moving arcs, comparing [X152](../X152/BRIEF.md). Start with
denominator three, four cores and 2–4 GB for 2–4 hours. No large
elimination is justified before a new rank or pole restriction.

