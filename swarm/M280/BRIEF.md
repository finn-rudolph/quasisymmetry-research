# M280 · Split B4 into companions, with Lean-ready proofs

## The problem

B4, the continuation across surfaces of constant strength, is the largest bridge of the formalization
of `QS.Rigidity` (45). It is the regular-band version of the accepted fact `cb833b77`:

> Let $V,B,p,s,I$ be a regular band with `IsQuasisymmetricOn` on every leaf. Constant profiles are
> allowed anywhere, and the angles, pair and profile are separate on each leaf. Let $D\subseteq I$ be
> a nonempty open subinterval. If every rotation $T_v$ about $o+\mathbb Re$ preserves
> $V_D=\{s\in D\}$, satisfies $B\circ T_v=Q_vB$ there and preserves every $S_t$, $t\in D$, then the
> same holds on all of $V$ and for every $t\in I$.

Draft statement by X316, under careful review now:
[English](~/Code/mhd_wt/X316/lean-pressure/statements/IsodynamicContinuation.md),
[Lean](~/Code/mhd_wt/X316/lean-pressure/QS/Statements/IsodynamicContinuation.lean)
(`QS.IsodynamicContinuation`). The other bridges' drafts are in the same directories. If the review
changes B4, the orchestrator writes to your `INBOX.md`.

The task has three parts.

1. **Split.** Write B4 as an assembly of companion statements B4.1, B4.2, … Each companion is a
   statement in plain words, precise enough for a statement lane to encode with the existing
   definitions (`IsRegularBand`, `IsJointChart`, `HasJointAtlas`, `IsJointFamily`,
   `IsRegularAngularAction`, `MatchesRotationOn`, `MatchesRotationToAllOrders`,
   `IsRotationSymmetry`, …). Name every new definition it needs. Give the dependency graph, which
   proved companions each one uses, and a size estimate. Make the companions independent enough
   that their proof lanes can run in parallel.
2. **Proofs.** For each companion write a natural-language proof that a Lean proof lane can follow
   step by step. Each step is a lemma with exact hypotheses and quantifiers. Every $O(\cdot)$ says
   what its constant depends on. Every "after shrinking" says the order of the choices (collar,
   slab $\epsilon$, threshold on $N$, $m$, $\gamma$, …). Where the accepted text is too terse,
   expand it. The places known to be terse are in the flat frontier: "interpolate $v$ on one-sided
   product grids", "constants can change between occurrences", "circle interpolation", "by
   compactness", and the inversions at chosen points with moving bases. If you find a shorter
   accepted-equivalent route (for example the exact phase of
   [check §5](../X186/review/check.md#5-components-and-an-exact-phase-calculation)), take it and
   say why. List the library gaps (Mathlib and `lean-pressure/QS/Lib`) that the proofs need.
3. **The finite-order join.** Settle whether the finite-order case of `f78b2eda` has a short proof
   of its own, or whether the flat-frontier argument can absorb it, in whole or for all but small
   transverse orders. Give the verdict with the reason, and the outline of the route you choose.

This lane writes mathematics, not Lean. It is the critical path of the formalization: B4's proof
lanes wait for it. Deliver the split and the statements first, so that the proof lanes of the
easier companions can start before the analysis is expanded.

## What is known

**The proof.** X186, ACCEPTED: [proof.md](../X186/proof.md) §§1–4, [rotation.md](../X186/rotation.md)
(estimate 1), [sources.md](../X186/sources.md) (estimate 2), with the referee's independent
rederivation [review/check.md](../X186/review/check.md) and [review/rows.py](../X186/review/rows.py)
(symbolic, 2.7 s). The scope details that matter in reuse are in [X186 REVIEW](../X186/REVIEW.md),
"Errors and overstatements": keep the initial preservation of the leaves explicit, and on a wholly
isodynamic starting interval use the separate-phase proof, not the common-line shortcut.
Structure of proof §1: the coframe makes the rotation a fixed translation $Z$ in one transported
marking; $Z=R$ on a band gives the symmetry; at a frontier there are three cases (varying leaf;
isodynamic leaf with a nonzero-frequency coefficient of $|B|^2$ of finite transverse order;
flat). The band of B4 has an open label interval, so every frontier is interior.

**A first cut of the split** is in the planner's
[plan §4](../../rounds/R25/rigidity_formalization/plan.md#4-the-sub-split-of-b4-a-first-cut)
(B4.1 translation, B4.2 frontier, B4.3 varying frontier, B4.4 finite-order join, B4.5 flat frontier),
with its open points. §§1 and 5 give the context and the lane order. Change the cut where you see a
better one.

**The finite-order join** is [M181](../M181/proof.md) Theorems 1–2 (both pairings; zero pairing
forces order one), ACCEPTED in [M181 REVIEW](../M181/REVIEW.md). The infinite-order isolated join is
[M186](../M186/result.md). [M186 result §2](../M186/result.md#2-exact-dependencies) lists exactly what
the fixed-line rotation step reads: M181 Lemmas 1 and 3 give $A(0)\ne0$ and $J$ bounded away from
zero at order $j\ge2$, and only finite order of the return jet is needed. Two observations for part 3:

* At a finite-order frontier the nonzero coefficient lives on both punctured sides, so the line on
  the unknown side is that of $Z$ (Taylor persistence). Then $\sigma_a=Z\log|B|^2$ and $h_a$ vanish
  exactly on the collar, and $Z$ is an exact symmetry there (X186 proof §2, "If one line is
  supplied…"). Only the common-line estimate (rotation.md) can then be needed. Check which joining
  jets it reads (proof §2 lists them: two simple turns, $A\ne0$, $P_0\ne0$, shear) and from which
  transverse order of $|B|^2$ they hold.
* Lean probe (see [BRIEF_NOTES](BRIEF_NOTES.md)). The proofs of 33 and 34 use variation of the
  strength on the joining leaf in a few named places. In 33 the use is structural: the Cauchy step
  needs a transverse orbit with $\langle B\times\nabla F,\nabla s\rangle\ne0$, which is impossible on
  an isodynamic leaf ([NonzeroJoinVariation.lean](../../lean-pressure/QS/Proofs/NonzeroJoinVariation.lean)).
  In 34 it is `Join.varying` ([ZeroJoinHighCurve.lean:128](../../lean-pressure/QS/Proofs/ZeroJoinHighCurve.lean#L128)),
  used in `ZeroJoinHighMax.varies` and `ZeroJoinHighSecond`, and 03's `exists_two_strengths`, used only
  at leaves with zero phase speed ([AngularDefectBand.lean:316](../../lean-pressure/QS/Proofs/AngularDefectBand.lean#L316)).

**Proved Lean you can build on** (all frozen, no `sorry`; register
[STATEMENTS.md](../../lean-pressure/STATEMENTS.md), English in `lean-pressure/statements/`): 01
`JointBoozerAtlas`, 02 `RegularAngularAction`, 03 `AngularDefect`, 31 `MagneticTimeAnalytic`, 33
`NonzeroPairingJoin`, 34 `ZeroPairingJoin`, 35 `PropagateRotation` (= 22ddbfcd, assembled from 33 and
34 by `propagate_interval` in [PropagateRotation.lean](../../lean-pressure/QS/Proofs/PropagateRotation.lean)).
Their hypotheses require `HasAngularLeaves` on the whole band. 34's proof formalizes X155's error
calculus, on which X186 §§2–3 build. These files are stated in general form and are candidates for
B4.5: `ZeroJoinSlab` (rotating pullback, `orbitMean`, slabs), `ZeroJoinInterpolate` (the
one-variable interpolation of (2) by forward differences), `ZeroJoinDifference` (the node lemma),
`ZeroJoinDecay` (Fourier decay), `ZeroJoinCompare` and `ZeroJoinMean` (the rotation-frame mean),
`ZeroJoinFrame`, `ZeroJoinReference`, `ZeroJoinStrain`, and the meridian files `ZeroJoinMeridian*`.
Write B4.5's outline so that it reuses them where it can, and say where it cannot.

## What is wanted, and what we learn

Files in `swarm/M280/`: the split with the statements and the dependency graph, one proof file per
companion, and `result.md` with the verdict on part 3, the library gaps and what remains. If 4 h do
not suffice for the whole flat frontier, split B4.5 into sub-companions with exact statements,
expand the tersest ones first, and say precisely what a follow-up mathematics lane must still
expand.

If it works, B4's proof lanes can start in parallel from a written blueprint, and `QS.Rigidity`
waits only for Lean work. This lane formalizes an accepted theorem, so no counterexample is sought.
The risk is a hidden gap in the accepted text: if a step of X186, M181 or M186 does not survive the
expansion, put it in your status line at once as `URGENT: GAP`, since `cb833b77` and `f78b2eda` are
proved facts of the graph. If the finite-order join has no short proof, we learn the size of the
formalization that it adds.

## Setup

Fable 5.2, effort xhigh. Cores 2-3, 3 GB, time limit 4 h. Repository main checkout; write only in
`swarm/M280/`. The cluster is available; no computation should be needed, apart from symbolic checks
of the size of rows.py.

## Reading

The X186 files above, plan §4, the B4 draft, M181 proof §§1–5 and REVIEW verdicts, M186 result §2.
Read the Lean files only where you plan reuse.
