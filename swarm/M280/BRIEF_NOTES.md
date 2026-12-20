# M280 brief notes

**Closest earlier work.**
- P1's plan, [§4](../../rounds/R25/rigidity_formalization/plan.md#4-the-sub-split-of-b4-a-first-cut):
  a first cut of B4 into B4.1–B4.5 with open points. It has no statements and no proofs.
- X186 ([proof](../X186/proof.md), [rotation](../X186/rotation.md), [sources](../X186/sources.md),
  [REVIEW](../X186/REVIEW.md), [check](../X186/review/check.md)): the accepted proof of `cb833b77`,
  dense and terse in the estimates.
- M181 (finite-order join) and M186 (infinite-order isolated join), together `f78b2eda`, ACCEPTED.
- M250 and its successors: the Lean proof of 34 (`ZeroJoin*.lean`, about 14k lines), which
  formalizes X155's error calculus and mode estimates, the template for B4.5. They worked from
  X155's text directly, without a separate blueprint.
- X316: the draft B4 statement and witness. The witness has no isodynamic leaf.

**What is new.** No mathematics. The lane turns an accepted proof into companion statements and a
Lean-ready blueprint, and decides the route for the finite-order join.

**First test** (reading and grep, about 5 minutes; the lane writes no code, so no run was needed).
I asked whether the proved Lean companions 33, 34 and 35 could carry B4.4 or B4.3 with small
changes, by locating every use of strength variation in their proofs
(`grep -n "angles\|HasAngularLeaves\|varying"` over `lean-pressure/QS/Proofs/{NonzeroJoin,ZeroJoin,AngularDefect,PropagateRotation}*.lean`).
- 35 is 104 lines: `propagate_interval` with 33 and 34 as the local steps. B4.3 (varying frontier)
  can reuse it directly on an angular neighbourhood, after identifying 02's $K$ with $\pm R$.
- 33 uses variation once (NonzeroJoinVariation.lean): a $K$-orbit on the joining leaf where
  $B\times\nabla F$ is transverse, for the Cauchy step. On an isodynamic leaf $\nabla F\parallel\nabla s$,
  so this use cannot be repaired. At an isodynamic join of nonzero pairing, 33's route is blocked.
- 34 uses variation through `Join.varying` (ZeroJoinHighCurve:128), consumed in
  `ZeroJoinHighMax.varies` and `ZeroJoinHighSecond`, and through 03's `exists_two_strengths`, which is
  used only at leaves with zero phase speed. Elsewhere `HasAngularLeaves` gives only a chart with the
  orbit relation (`lines_return`). M181 Theorem 1 (zero pairing, order one) is X155 with one use of
  variation replaced. So it is plausibly 34 with those two lemmas replaced.
- No `sorry` remains in these proof files. 34's general lemmas (slab, interpolation by forward
  differences, node lemma, Fourier decay, rotation-frame mean, equivariant frame, reference,
  strain) are the objects of X186 §§2–3.

Reading M186 result §2 suggests a cheaper route for B4.4. At a finite-order frontier the common line
holds, so the scalar sources vanish exactly. Only X186's common-line rotation estimate is then
needed. Its joining-jet inputs ($A\ne0$, $J$ bounded away from zero) hold for $j\ge2$ by M181
Lemmas 1 and 3. If the shear and two-turn inputs also hold at finite order, B4.5 absorbs B4.4 for
all $j\ge j_0$. Only $j=1$, and possibly $j=2$, would then need M181. I did not check this; it is
part 3 of the brief.

**Likely failure point.** Time, not mathematics. Expanding X186 §§2–4 with sources §§1–5 (about
500 dense lines) to Lean-ready detail with constant bookkeeping probably exceeds 4 h. The plan
already foresaw a follow-up mathematics lane. The brief therefore asks for the split and the
statements first, and allows a sub-split of B4.5 with the tersest steps expanded first. The second
risk is the finite-order case at $j=1$, where neither the flat-frontier jets nor 33's Cauchy step
apply. There M181 Theorem 2's Propositions A and B may be unavoidable.

**Recommendation.** Launch. It is the critical path of `QS.Rigidity` and serves R25's aim
(formalize the extension of X186). Compared with the problem as given, the brief adds the Lean-reuse
map from the probe and the two observations on the finite-order join. It orders the deliverables so
that the proof lanes for B4.1–B4.3 can start early. It names the GAP protocol, since the lane
re-reads accepted proofs line by line. It does not prescribe the split: plan §4 is offered as a
first cut only.

One note for the orchestrator: the B4 draft and the other bridge drafts are only in X316's worktree
(`~/Code/mhd_wt/X316/lean-pressure/`), not in the main checkout. The brief links them by
absolute path. If X316 merges or its review changes B4 during the run, tell the lane through its
`INBOX.md`.
