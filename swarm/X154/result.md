# X154 • Actual symmetry from a circular magnetic axis

**Yes to the [brief](BRIEF.md), all Hessian ranks. CLAIM, complete
written arguments, internally checked and awaiting independent review.**
In the smooth angular problem, if $K-R$ is flat along the circular core,
then $K=R$ on a whole neighborhood. This includes arbitrary ellipse
and tilt, pressure plateaus, a zero or flat relative speed and the
possibility of a transported angular defect on rational intervals.

**Stronger input reduction.** In the actual angular problem it suffices
that the magnetic axis be a Euclidean circle. [circle.md](circle.md)
recovers the formal hypothesis in every rank, including at a nonzero
resonance. It uses the angular equations with the defect retained.
No conclusion below depends on X151–153, their profile rows or a
vanishing-defect assumption on any neighborhood of the core.

Since $[K,B]=0$ and $K$ preserves each of the given tori, the result
gives rotation of both the field and that same foliation. By the
accepted [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L111) it extends
along the connected regular interval with $A=B\cdot K\ne0$ adjoining
the core. I have not proved that every axis is circular or continued
through $A=0$. This does not by itself settle Question 1 with pressure.

## Assumptions and prior inputs

* The continuation arguments **take formal agreement as input**.
  The step from a circle to formal agreement uses the actual angular
  setting of the brief. At a circle the two generators agree first in
  value by constant core strength, constant pairing and least period.
  In (80)–(83) the only first possible departure is an axial component
  $f(\phi)(\rho-1)^m$ with zero mean. The meridional twist and transport
  of the defect eliminate it, with a separate degree-two test.
* Even the circularity input drops out when the primitive Hessian
  vanishes and the quartic satisfies $c_4=d_4=e_4=0$ in
  [S6's conserved coordinates](../../rounds/R22/strategy/strategy.tex#L895).
  This includes $\Psi-\Psi_0$ vanishing through degree four and the
  genuinely flat case. Here the accepted
  [Q5 §§3c,4c](../../rounds/R22/strategy/REVIEW.md) already supply
  the circle and formal rotation. A nonzero quartic in this restricted
  class would have to be a pure fourth power by semidefiniteness and
  is excluded below. In the definite disk Q5 §6c is another sufficient
  route under its stated contact assumption. No such contact is
  inferred here.
* The main prior inputs are the [angular equations](../../rounds/R22/strategy/strategy.tex#L55),
  [smooth free action, disk period and squeeze](../../rounds/R22/strategy/strategy.tex#L732)
  and [Q5 §§1–5](../../rounds/R22/strategy/REVIEW.md). In particular
  an open interval of zero phase speed close to the core gives
  rotation by Q5 §3b and continuation by §5c. Otherwise $d\Psi\ne0$
  is dense there. Then $n=\langle\lambda_p\rangle_K-\lambda_p$,
  $\lambda_p=(\operatorname{curl}B)\cdot B/F$, is smooth,
  $Bn=0$ and $\mathcal L_K B^\flat=-n\,d\Psi$ by density.
  At no step does transport alone set this defect to zero on
  rational plateaus. Q5 §5d gives the local magnetic-time analyticity
  used when a patch of equality must be enlarged to a shell.

## Proof map and evidence

Each mathematical result in this section is a separate **CLAIM** with
written proof. The first target needs only the first row after the
input reduction. Put $T=B/|B|$, $N$ the inward normal on the core,
$L=T\times N$.

| Case | Result and proof |
|---|---|
| $\operatorname{Hess}\Psi(L,L)\ne0$ | [continuation.md, (1)–(12)](continuation.md) gives local equality. This covers every definite core and rank one with kernel different from $L$. |
| Rank one with kernel $L$ | [rank_one.md, (13)–(17)](rank_one.md) gives local equality, even for a flat minimum in the null direction. |
| Hessian zero, first nonconstant homogeneous term $Q$ finite, $Q_{yy}\not\equiv0$ in physical height $y$ | [angular_jet.md, (18)–(29)](angular_jet.md) gives local equality. It uses the guarded strain calculation of [S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L505), [Q5 §5a](../../rounds/R22/strategy/REVIEW.md#L111) and [X79](../X79/type/two_step.md). |
| Hessian zero, $Q\ne0$, $Q_{yy}\equiv0$ | Semidefiniteness leaves only a power of the physical radial coordinate. [cylindrical.md, (30)–(38)](cylindrical.md) excludes that leading form, regardless of the higher jets. |
| Primitive flat at the core | [flat.md, (39)–(78)](flat.md) and the five supporting files below give local equality with no order assumption on the speed. |
| Alternative for every zero Hessian | [zero_hessian.md, (79)](zero_hessian.md) gives the changes to the flat proof covering finite order as well. This route does not use the X79 prolongation. |

For the first target retain $V=[R,B]$ along with the displacement
$U=(B\cdot R/A)K-R$. The solenoidal linearized force equation yields a
Poisson equation for $u=U(p+F/2)$. Three derivatives along $B$ give
(7). The trace calculation closes
$|\nabla^3\Delta(U,V)|\le C|j^4(U,V)|$ with no division by shear or
phase speed. An elementary logarithmic point estimate now applies.
When the last trace test degenerates at rank one, the nonzero shear
instead reduces normalized top derivatives to two pure powers.
Boundedness along magnetic lines kills one. Short binormal segments
reach circles with $B(p+F/2)=0$, where periodicity kills the other.

For a zero Hessian with a finite first nonconstant term, the relative
transform approaches zero through nonzero values, so open shells with dense irrational leaves
approach the core. The Laurent series of the two jet equations on
a ray give a quotient on which angular differentiation has constant
characteristic polynomial. This bounds the angular frequencies in
the limit even if the shells are very narrow. A direct Fourier test
then leaves only Killing jets.

### Reading the flat proof

1. [flat_orbit.md](flat_orbit.md), using the fitted rotation of
   [cylindrical.md §1](cylindrical.md), controls each fixed jet of the
   fitted displacement and the scalar defect by arbitrary powers of
   $s=|\nabla\Psi|+|\nabla^2\Psi|$ on an individual circle.
2. [flat_record.md](flat_record.md) uses the affine dependence of the
   averaged current $J$ on $x=(1/F-1)/2$ on each leaf. The slope and
   integrated Hessian estimates (46), (47a) yield critical circles with
   $0<|\nabla\Psi|=o(s)$ and $|\nabla J|\gg s$.
3. [flat_frame.md](flat_frame.md) derives (49)–(59) for four scalars
   from the two variations. There are two complex harmonic directions
   and a real direction in the principal transverse polynomials.
4. [flat_dispersion.md](flat_dispersion.md) keeps those directions
   separate to any fixed number of lower degrees. It yields (60), a
   scalar frequency equation with a remainder involving only lower
   derivatives. This is a finite argument. For instance $l=500$,
   $m=10000$ suffice.
5. [flat_modes.md](flat_modes.md) finds a nonzero Fourier component
   to which (60) applies with room for two more derivatives. In (67)
   a real constant on a critical circle handles an arbitrarily small
   real coefficient. In (69) dropping one derivative gains a factor $s$.
6. [flat.md](flat.md) differentiates at the selected point with the
   **same integer** held fixed. Rapid current variation would force
   a stationary frequency and a nearly scalar transverse Hessian.
   Two tiny displacements handle a possible zero shear. The second
   derivative at the stationary point requires a Hessian of $J$ too
   large in the leaf-tangent direction for its affine profile.

### Additional structure and controls

* **CLAIM.** [finite_label.md, (84)–(86)](finite_label.md) gives
  $\sigma(\Psi-\Psi_0)=v^k$ with $v$ a smooth definite label and
  leading term $\alpha((\rho-1)^2+y^2)$ whenever the circular core has
  primitive Hessian zero and finite order $2k$. The phase speed then
  has order $k-1$ in flux and is strictly monotone close to the core.
  This also excludes tilted one-direction powers. It does not apply
  to the genuinely flat primitive.
* **CLAIM.** [finite_control.md, (87)–(89)](finite_control.md) gives
  convergent rotational controls for every $k\ge2$ with pressure
  varying throughout the punctured tube. They realize arbitrarily
  high finite orders. The calculation gives local smooth uniqueness within
  this rotational class at fixed profiles and normalization.
* **Exact, internally checked.** [check_coefficients.py](check_coefficients.py)
  and [stdout](check_coefficients.txt) give 73 exact equalities and
  four finite rank controls. These check selected signs, real and
  harmonic columns, tensor contractions, the resonant induction, and
  the degree-ten disk construction for $k=2,3,5$. The original force
  row on those examples was checked through degrees $10,12,16$,
  respectively. These calculations do not certify any analytic
  estimate or the full proof. Reproduce from the repository root with

  `SW_MEM_GB=2 swarm/sw run X154 swarm/X154/check_coefficients.py`

## Limits, failed routes and next work

* **Heuristic reading.** Different parts of the same linearized force
  equations are useful at different ranks. The binormal entry controls
  traces, rank-one shear leaves a real direction removed by periods,
  and the flat case needs both frequency integrality and variation
  across leaves. The affine averaged current is useful even when the
  actual parallel current has a defect.
* The [oscillator pilot](brief/pilot.md) did not supply a scalar
  Laplacian estimate for a varying magnetic weight and an arbitrary
  physical ellipse. I did not show that such an estimate is impossible.
  In the trace argument the last map (10)–(11) really loses injectivity
  at $\beta=N\cdot\nabla_L B=0$ on the circular core. Its pure
  $Z_L=f x^3$ column survives. This is a failure of that frozen
  subsystem only. The Laurent method needs nonflat pivots along its
  chosen ray and has no such guarantee at a flat primitive. The other
  arguments above address these limitations.
* A first internal run caught a wrong sign in a test-only particular
  vector in (55). I corrected the test and included the explicit
  verified vector in the proof. The final run completed with exit 0.
  **No unfinished runs or pending cluster requests.**
* Highest-value next work is independent re-derivation. I would budget
  about an hour for (7)–(12), (15)–(17) and (83), then 3–5 hours for
  the flat proof, especially (47a), (53), (60), (67), (69) and (78).
  Pencil and paper plus at most 2 GB for exact coefficient checks
  should suffice. No large elimination is indicated.
* A separate direction I did not pursue is the general noncircular
  slow axis. I would first test the transported first variation in a
  moving Frenet frame against the quartic moment equation and closed
  return, keeping the direction-dependent forcing that vanishes on a
  circle. Allow 3–5 hours and 2 GB for a symbolic low-order test. The
  regular $A=0$ transition remains with the separate lane.
