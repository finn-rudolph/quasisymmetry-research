# M287 · Proposition A of M181 at nonzero pairing, as the Lean tests of `ZeroJoinHigh`

## The problem

B4.4c (`QS.IsodynamicNonzeroPairingJoin`, M181 Theorem 2) needs the high-mode estimate (A2) of M181
at an isodynamic join of finite transverse order $j$ with nonzero pairing $A(t_0)\ne0$. M181 gets
(A2) from Proposition A: the leading coefficient $a_{21}$ of X155's degree-21 polynomial has flux
order exactly $2j$ on a dense open set of the join, and a finite mixed derivative nonzero at every
point. The Lean proof of 34 (zero pairing, strength varying on the join) never forms that polynomial.
`zeroJoin_high_modes` ([ZeroJoinHigh.lean](../../lean-pressure/QS/Proofs/ZeroJoinHigh.lean)) runs on
failure sequences (`Uniform.power`, `Sample.vanishing`, `Rows.vanish`, `Directions.nonflat`), and
everything specific to the join enters through one field,
`Uniform.tests : ∀ z ∈ S, Tests f z`
([ZeroJoinHighLink.lean:64](../../lean-pressure/QS/Proofs/ZeroJoinHighLink.lean#L64)): four
coefficients of `terms f` (`J`, `Δ`, `quad`, `obs` of
[ZeroJoinHighSystem.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighSystem.lean)) are `Visible` at
$z$, i.e. some word in `along f.X`, `along f.T` of each is nonzero at $z$. 34 proves them in
`Join.tests` ([ZeroJoinHighGeometry.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighGeometry.lean))
using $A=0$ on the join (`Join.pair`, `Join.ha`) and `Join.varying`.

**Write Proposition A at nonzero pairing in this form**, as a step list a Lean proof lane can follow:

1. **The setting.** A structure in the role of `Meridian.High.Join` for an isodynamic join with
   $A(t_0)\ne0$ and finite order $j$ (in the sense of `HasFluxStrengthJet`, M280
   [split.md](../M280/split.md)), with exactly the fields the four proofs read. Say which fields of
   34's `Join` and `ZeroJoinSetting` it keeps, drops or replaces.
2. **The four tests** `J`, `Δ`, `quad`, `obs` `Visible` at every point of the join, each as a chain of
   lemmas with exact hypotheses. Where a coefficient vanishes on the join (`obs` at flux order $2j$;
   `H` and the $H$-terms of `Δ`, `quad`, the block at order $j$), say how its flux order and its
   leading flux coefficient are expressed in the differential domain of mixed jets at a point
   (`Point`, `View`, [ZeroJoinHighPoint.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighPoint.lean),
   [ZeroJoinHighView.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighView.lean)), which in 34 is
   specialized to tangential jets.
3. **What the rest of the route reads.** Check, file by file, that `Uniform`, `Inputs`, `Sample`,
   `Rows`, `Reduction` and the source equations of `ZeroJoinHighLink` hold for $A(t_0)\ne0$ (they look
   ring-level, with $A$ a free coefficient of `Data`; M280 inferred this from grep, not from a build),
   and list every place that reads zero pairing or strength variation on the join.
4. **The cost**: per lemma, reuse of 34 (file and lemma) or new, and lines.

This lane writes mathematics, not Lean. It may run Lean to check that a reused lemma says what the
step list needs.

## What is known

* **Proposition A and its proof**: [M181 proof §3](../M181/proof.md#L86), ACCEPTED
  ([M181 REVIEW](../M181/REVIEW.md), Verdicts, with corrections 1–4 there). First factor:
  $\widehat S=-2t(1+\eta)$ on an isodynamic join. Second factor: the expansion (A1) in
  $F_*,\mathcal G=O(\xi^j)$ and the solutions $\gamma=b(c_1+c_2\tau)$ of
  $4\ddot\gamma=(2\dot\pi_0+\pi_0^2)\gamma$, with $\pi_0=(\log b^2)^{\cdot}$; exact in
  [second_factor.py](../M181/second_factor.py). Lemmas 1–2 there: $b^2H=\rho\,T\mathcal H$ in the
  joining jets, $F_j=bT\lambda_j/(\Phi_0\varpi)$ nonconstant. Fact `f78b2eda` (proved).
* **Analyticity of flux jets along the join**: M181 §1 by [X155 geometry l. 20](../X155/geometry.md#L20)
  (induction with $X\rho$, $XT=\ell qN$, (22), $[X,T]=\ell kT$). 34's `Join.Trace`
  ([ZeroJoinHighTrace.lean](../../lean-pressure/QS/Proofs/ZeroJoinHighTrace.lean)) is closed under
  `along f.T`, not under `along f.X`.
* **M280's pointers** ([B4.4 §5](../M280/proofs/B4.4.md#5-outline-of-b44b-and-b44c-with-the-reuse-of-34),
  internally checked, not refereed): the first factor as $\pm B_0q(L_f)q(L_fN_2)$
  ([E1b](../M280/proofs/B4.5_E1b.md#2-the-leading-inverse)); the high-mode step as a node lemma; what
  is specific to nonzero pairing is the second factor. M280 estimated 3,000–6,000 Lean lines for the
  coefficient tests.
* **The first test of this brief** ([brief/obs_order.py](brief/obs_order.py), output in
  [BRIEF_NOTES](BRIEF_NOTES.md)) computes the flux order of 34's `obs` with $A\ne0$ and $H=O(\xi^j)$.
* If [M280's referee report](../M280/REVIEW.md) exists when you start, read it: it may change B4.4.

## What is wanted, and what we learn

Wanted: the step list of parts 1–4, at the level of M280's step lists, with every input a named
accepted result or a named 34 lemma. If 34's `obs` is the wrong coefficient at nonzero pairing (its
leading flux coefficient differs from M181's second factor by a factor that can vanish identically),
say so and give the coefficient that replaces it, with the change to `Rows.vanish`.

If it works, B4.4c's high modes become one new setting plus four test proofs over 34's unchanged
machinery, and the Lean route never builds the degree-21 polynomial. A counterexample to Theorem 2
could not live here: Theorem 2 is ACCEPTED; this lane only changes how it is formalized.

If it fails, we learn which piece of 34's route is zero-pairing specific, and whether B4.4c must
form the polynomial, or a different scalar test, after all.

## Setup

Repository (main checkout), Fable 5.2 xhigh, cores 6-7, 3 GB, 4 h. The cluster is allowed; it is
unlikely to be needed.

## Reading

[M181 proof](../M181/proof.md) §§1–3 and [REVIEW](../M181/REVIEW.md); M280
[B4.4.md](../M280/proofs/B4.4.md) and [split.md](../M280/split.md); 34's `ZeroJoinHigh*.lean`, starting
from `ZeroJoinHigh.lean`, `ZeroJoinHighUniform.lean`, `ZeroJoinHighLink.lean` and the test files
`ZeroJoinHighBasic`, `First`, `Second`, `Shear`, `Cyclic`, `Slow`, `View`, `Point`, `Trace`.
