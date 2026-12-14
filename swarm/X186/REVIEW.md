# X186 referee report · 14 December 2026

## Important

**ACCEPTED for both versions.** In the smooth nonvanishing filling of [9bf982ee](../../knowledge/graph/9bf982ee.md), allow constant strength on an arbitrary set of regular tori and supply the joint Boozer phases separately on every varying torus. The axis is a circle. One group of rotations preserves the field and **every prescribed torus**. In the linking marking the helicity on every varying torus is $\pm(1,0)$. A constant profile determines no line.

Close [cb833b77](../../knowledge/graph/cb833b77.md) with the collar hypothesis of [f78b2eda](../../knowledge/graph/f78b2eda.md) that the initial rotation preserves the field and leaves. Update [347df7d1](../../knowledge/graph/347df7d1.md) and the scope of [8ecf4f4c](../../knowledge/graph/8ecf4f4c.md). The final sentence of [5057053f](../../knowledge/graph/5057053f.md) needs qualification. The user's two-ray argument already rules out a wholly isodynamic **smooth nonvanishing filling with leafwise pressure**. The accepted local shells remain valid. I found no accepted theorem requiring retraction.

I reviewed the repository lane at `3d7c66f`, including the [brief](BRIEF.md), [brief notes](BRIEF_NOTES.md), [notes](NOTES.md), [result](result.md) and all three proof files. No independent-lane dictionary applies. The graph and Lean statements are unchanged. My [additional argument about one torus](review/one_leaf.md) is a separate referee CLAIM.

## Verdicts

**Collar scope.** Smooth real Euclidean $B,p$ with $B\ne0$, $\operatorname{div}B=0$, $(\operatorname{curl}B)\times B=\nabla p$, compact connected nested regular magnetic level tori of a smooth first integral, and $p$ constant on each torus. On each leaf either strength is constant or it varies in one primitive integral phase in joint covariant and contravariant Boozer angles. The choices may be separate. On an open subinterval a fixed group of Euclidean rotations preserves $B$ and each given leaf. Normalize its generator $R$ to least period $2\pi$ and extend the marked translation as $Z$. At an infinite-order join the nonzero frequencies of squared strength have zero transverse jets. All mode estimates below concern this last case. Complex Fourier modes serve only to analyze the real fields.

**Filling scope.** The same smooth equations, regular leaves and angular-or-constant condition fill the complement of a closed embedded magnetic axis in a solid torus, as in [X162 §1](../X162/geometry.md#1-the-regular-interval) with [X164's pressure extension](../X164/REVIEW.md#verdicts). No rotation is assumed. Pressure may be nonmonotone, constant on bands or constant everywhere. No extra shear, analyticity, axial rank, arithmetic or pressure-gradient assumption enters either scope.

| Result | Grade and evidence |
|---|---|
| Opposite rays give zero differential on the axis for any smooth scalar constant on each leaf of a shrinking sequence. There is no shrinking isodynamic sequence, even without angularity. | **ACCEPTED.** [Proof 15–17](proof.md#L15), [check §1](review/check.md#1-the-first-possible-failure). Also in [M181 REVIEW](../M181/REVIEW.md#relation-to-the-graph) and 347df7d1. |
| Smooth marked translation, reduction to the infinite-order frontier, regular flux, two turns and simple shear in actual and reference variables. | **ACCEPTED.** [Proof 19–47](proof.md#L19), [check §1](review/check.md#1-the-first-possible-failure). Varying and finite-order leaves use 22ddbfcd and f78b2eda. The jet calculation of [0eb11dc3](../../knowledge/graph/0eb11dc3.md) uses only rotational joining jets. |
| Identities (1), estimates (2), rotating mean and exact matching of actual and reference levels, including shortened slabs. The pulled scalar equations hold to quadratic errors. | **ACCEPTED.** [Proof 49–101](proof.md#L49), [check §2](review/check.md#2-from-lie-derivatives-to-estimates-on-the-correct-slabs). The flow comparison uses small derivatives on the reference slab and bounded higher derivatives on a fixed collar. |
| Rotation estimate (4)–(11) with sources of order $C_m N^{-m}F^{1+\eta_0}$ for every fixed $m$, with the required derivatives and $0<\eta_0<1$. It controls the last torus with polynomial frequency loss. | **ACCEPTED.** [Rotation](rotation.md), [coordinate calculation and estimates §§3–4](review/check.md#3-independent-metric-calculation), [exact control](review/rows.txt). The full homogeneous constraint is used here. The estimate includes $H\equiv0$. |
| Common primitive line on all varying leaves of the filling, or a line agreeing with the given rotation on the collar. Both scalar sources vanish near a flat frontier and the rotation persists through arbitrary closed isodynamic sets. | **ACCEPTED.** [Proof 60–64,103–110](proof.md#L60), [rotation](rotation.md), [check §§2–4](review/check.md#2-from-lie-derivatives-to-estimates-on-the-correct-slabs). Confirms the [M186 recommendation](../M186/REVIEW.md#next-steps). |
| Components, (12)–(18), flatness on their complement, uniform slope decay of the transport errors and exact mode support. | **ACCEPTED.** [Sources 5–76](sources.md#L5), [check §§3,5](review/check.md#5-components-and-an-exact-phase-calculation). Each nonzero azimuthal mode sees only slopes with $nr$ integral. |
| Normalized rows (19)–(20) in fixed derivative norms and uniform joining geometry (21)–(22), including the limiting directions. | **ACCEPTED.** [Sources 78–138](sources.md#L78), [check §6](review/check.md#6-uniformity-of-the-observations). Use the reduced rows after dropping $Hw$. The eliminated contribution is $O(1/(\sqrt N b_r))$ even in $C^{18}$. |
| High modes (23)–(24) and recovery of both sources with any fixed derivative count on the whole slab. | **ACCEPTED.** [Sources 140–182](sources.md#L140), [check §7](review/check.md#7-high-frequencies-on-arbitrarily-many-components). This verifies the previously proposed three-point source test at alignment. Two points and Taylor on the same base curve suffice everywhere off that neighborhood, including orthogonality. |
| Fixed nonzero frequencies (25)–(29) on the whole slab give $v_n=o(F)$ uniformly, even at unbounded slopes. | **ACCEPTED.** [Sources 184–256](sources.md#L184), [check §8](review/check.md#8-frequencies-below-the-fixed-threshold). Use the row-zero pivot before row 6 for large slopes. For the finite list left at each frequency the loss is at most one power of inverse distance to the frontier. |
| Separate phases on a connected collar. The same rotation propagates from the open subinterval, including when that subinterval is wholly isodynamic. | **ACCEPTED.** [Proof 26–32,103–110](proof.md#L26) and [check §§7–8](review/check.md#7-high-frequencies-on-arbitrarily-many-components). Summation contradicts a positive last-level maximum on arbitrarily small slabs. Reverse the direction of continuation for the other endpoint. |
| Full filling theorem and paper wording, including circularity, a varying inner interval, preferred helicity and freedom on constant leaves. | **ACCEPTED.** [Result 3–15](result.md#L3), [proof §1](proof.md#1-statement-and-reduction-to-a-regular-torus). Apply 9bf982ee solely to the inner solid, then the collar result. Fourier uniqueness fixes the primitive line on every varying leaf, and the original marking transports it from the core. |

No further check is missing for those grades within the stated scope.


## Errors and overstatements

I found no mathematical error in the submitted theorem or estimates. Three scope details matter in reuse.

* [Proof 28,64](proof.md#L28) and [result 9,15](result.md#L9). The short common-line deduction needs the supplied translation to agree up to sign with the initial rotation. This is automatic in the filling and whenever the known subinterval contains a varying torus. On a wholly isodynamic starting interval a supplied phase need not have that property. Use the full separate-phase proof in this case. In the collar statement keep the initial preservation of the prescribed leaves explicit.
* [Proof 30](proof.md#L30) and [result 3,7](result.md#L3). The theorem imposes no isolation or order condition on the isodynamic set. It makes no existence assertion for a prescribed closed set. In particular this set necessarily misses the entire small inner interval.
* [Result 21](result.md#L21). The remaining shell issue concerns producing symmetry **on** a smooth shell itself. The existence of a globally nonsymmetric smooth filling with an angular shell is already settled affirmatively by [3899a3d5](../../knowledge/graph/3899a3d5.md).

## Reproduction and sources

The lane submitted proofs only. I checked the multiple uses of earlier results against [X162](../X162/REVIEW.md#verdicts), [X164](../X164/REVIEW.md#verdicts), [X155](../X155/REVIEW.md#verdicts), [M181](../M181/REVIEW.md#verdicts) and [M186](../M186/REVIEW.md#verdicts), including the [coframe](../X162/geometry.md#1-the-regular-interval), [mode algebra](../X155/determinant.md), [joining geometry](../M186/review/shell.md), [return estimate](../M181/review/return.md) and [M186 mode check](../M186/review/modes.md). I rely on the accepted earlier theorems for the inner solid, varying interval and finite-order join. The infinite-order examples and their external existence theorem are unnecessary. All citations used here are local. I verified the submission and cited antecedents with `git ls-files --error-unmatch`. New referee files are left uncommitted under the referee rules.

[My check](review/check.md) rederives the decisive steps. [rows.py](review/rows.py) independently solves the metric equations and checks the commutators, source degrees, pivots and leading factors over symbolic real data. It imports no lane code. Run from the repository root.

```sh
SW_TIMEOUT=100 SW_MEM_GB=2 SW_CORES=0-1 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X186 -u swarm/X186/review/rows.py
```

Exit 0, **2.741 s** wall time, [output](review/rows.txt). A second run took **2.782 s** and reproduced stdout byte for byte. I interrupted an earlier slower symbolic run and replaced the final rational simplification by clearing $J\Delta$ first. The initial shell also set a stricter hard memory cap than the wrapper requested. The completed run used the assigned cap. No cluster work is needed.

## Relation to the graph

The coframe and ordinary angular continuation are already in [5a3f3149](../../knowledge/graph/5a3f3149.md) and [22ddbfcd](../../knowledge/graph/22ddbfcd.md). The infinite-order model and the common-action mode estimates are prior work in [0eb11dc3](../../knowledge/graph/0eb11dc3.md) and [f78b2eda](../../knowledge/graph/f78b2eda.md). X186 supplies the arbitrary-set deduction and the uniform source estimates permitting changes of direction. The following text is proposed for merge.

**Answer to [cb833b77](../../knowledge/graph/cb833b77.md), extending 22ddbfcd and f78b2eda.**

> **Proved, ACCEPTED.** On a connected smooth Euclidean scalar MHS collar with nonzero field, nested compact connected regular magnetic tori of a smooth first integral and leafwise constant pressure, let each torus have constant strength or nonconstant strength in a single primitive integral phase of joint covariant and contravariant Boozer angles. Choices may be made separately on each torus. If one Euclidean rotation group preserves the field and each given torus on an open subinterval, the same group preserves both on the whole collar. In a transported marking, the unique primitive annihilator line on every varying leaf is the rotation line. This includes a wholly isodynamic starting subinterval, arbitrary accumulations and infinite transverse flatness. No derivative, resonance or arithmetic condition on the profiles is imposed. Evidence in [X186 proof §§1–4](proof.md), [rotation](rotation.md), [sources](sources.md) and [independent check](review/check.md), using 22ddbfcd, f78b2eda at finite order and the joining jets of 0eb11dc3.

**New evidence for the continuation mechanism.**

> **Proved, ACCEPTED** at an infinite-order isodynamic frontier under the preceding collar hypotheses. Pull just the two scalar sources to matching levels and azimuthal orbits. On components where some transverse jet of $Z\log |B|^2$ is nonzero, normalize the transverse source derivatives by powers of $in\sqrt{1+r^2}$, where $r$ is the component slope. The three transported observations after six-column elimination have a determinant with limiting transverse order 18 at alignment. Off alignment two evaluations and transverse Taylor control the sources at high frequency. For bounded frequency and unbounded slope use the first constraint before the sixth derivative. The resulting bounds hold across arbitrarily short components, so a common rotation estimate can use whole-slab return displacements. Evidence in [sources §§1–5](sources.md), [rotation §§2–4](rotation.md) and [check §§3–8](review/check.md#3-independent-metric-calculation).

**Extension of [347df7d1](../../knowledge/graph/347df7d1.md), [9bf982ee](../../knowledge/graph/9bf982ee.md) and the scope note of [8ecf4f4c](../../knowledge/graph/8ecf4f4c.md).**

> **Exact, ACCEPTED** with the evidence level of 9bf982ee. In the same smooth nonvanishing solid-torus filling, allow a constant strength profile on any regular tori. Even for separately supplied primitive phases on the remaining tori, the magnetic axis is a circle and a single Euclidean rotation group preserves the field and every prescribed torus. Strength varies on every sufficiently small regular torus. On all varying tori $(M,N)=\pm(1,0)$ in the positive meridian and zero-linking longitude. On constant tori one may choose this same line. Pressure may be constant everywhere. The nonsymmetry condition of the project is impossible. Evidence in [X186 proof §1](proof.md#1-statement-and-reduction-to-a-regular-torus), the two-ray argument, 9bf982ee on the varying core and the preceding collar theorem.

The force-free conclusion of 9bf982ee persists too. If $J=\lambda B$ then $B\lambda=R\lambda=0$. Where $B\times R$ is nonzero the two directions span each torus. On open bands of parallelism the rotational field is purely azimuthal, so its curl is meridional and necessarily zero. Continuity handles the boundary levels. Hence $\lambda$ is a smooth flux profile on the regular interval.

**Clarification of [5057053f, lines 26–27](../../knowledge/graph/5057053f.md#L26), already implicit in 347df7d1.**

> **Proved, ACCEPTED.** In the smooth nonvanishing scalar MHS filling with leafwise pressure and a closed embedded magnetic axis, no sequence of regular isodynamic tori approaches the axis. In particular a wholly isodynamic filling is impossible, even without symmetry or angular assumptions. Evidence in [M181 REVIEW](../M181/REVIEW.md#relation-to-the-graph), [X186 proof 15–17](proof.md#L15) and [check §1](review/check.md#1-the-first-possible-failure). The rotational isodynamic collars of 0eb11dc3 have no such filled axis.


## What it answers

The [brief](BRIEF.md) targets exactly the remaining isodynamic exception in smooth [Question 1](../../OPEN_QUESTIONS.md#1-does-quasisymmetry-throughout-a-solid-torus-force-axisymmetry). The surface-by-surface formulation is the stronger one. It rules out a different primitive direction on any varying component after rotation has begun, including an unbounded sequence of such directions. There is no meaningful bound on pairs used merely to represent constant profiles. The [suggested wording](result.md#suggested-paper-wording) is suitable for the paper.

This is the requested smooth follow-up to round 23. The [round 24 aim](../../rounds/R24/aim.md) concerns finitely many surfaces of a real-analytic equilibrium. X186 assumes a condition on every leaf of the continuation interval and gives no bound on the number of isolated angular surfaces. The smooth example [5a842a33](../../knowledge/graph/5a842a33.md) loses symmetry outside its angular band. This is compatible with X186. For the analytic filling with an angular interval see [da88e81d](../../knowledge/graph/da88e81d.md). Weak QS alone, a null axis and singular interior leaves are outside the theorem. Do not combine the new exception set with the finite differentiability bound of [606ceaad](../../knowledge/graph/606ceaad.md) without a separate estimate.

## Tools and techniques

* Matching the levels and the translation only for the scalar sources keeps the azimuthal support exact and the vector equations in a fixed Euclidean frame. The normalized transverse derivatives let the same observation argument cover all slopes.
* A signed derivative of the **exact** three-point determinant yields an estimate inside one component. Flatness supplies the estimate on components too short for the finite difference. Once both scalar sources are small on the whole slab, a mode-dependent displacement may cross any number of components.
* [Check §5](review/check.md#5-components-and-an-exact-phase-calculation) gives an alternative exact phase using the pulled-back marked angles. It yields the triangular matrix directly and may shorten the proof for publication. The verdict also checks the submitted error estimates using the original $C$.

## Open questions

1. In the same smooth regular collar, can the initial rotational subinterval be dropped if one isodynamic leaf is a surface of revolution? At infinite transverse order see my separate claim below. The finite-order case lacks the full jet input. At a varying leaf invariant together with its strength, [adc439ff](../../knowledge/graph/adc439ff.md) and X186 already suffice.
2. Can one produce any initial rotation on an angular-or-isodynamic collar without an axis or an assumed symmetric leaf? This is a local symmetry question even when a global example can lose rotation beyond the collar.
3. At an infinite-order isodynamic joining torus with a known rotation on one side, how much angular information is needed on the other side? The present proof uses a single frequency line on each varying leaf. Compare the different sufficient conditions of [ff24018c](../../knowledge/graph/ff24018c.md) and the local shear issue [ae364b1c](../../knowledge/graph/ae364b1c.md).

## Next steps

* **Referee addition, CLAIM pending independent review.** [Starting from one torus of revolution](review/one_leaf.md) proposes that one rotationally invariant isodynamic torus with flux jets of squared strength to all orders suffices in the same angular-or-isodynamic collar. First compare cohomologous one-forms of equal norm using the invariant measure on the torus. Then use total pressure as a transverse coordinate and the first nonzero coefficient of the rotational defect to obtain formal agreement. The remaining check is the jet induction and applying the flat-frontier estimates from jets on both sides. This argument is unnecessary for any accepted result above.
* For the paper, keep the short common-line proof as a corollary of the common-action estimates and distinguish the arbitrary-direction argument explicitly. A separate finite-regularity audit could track the order-18 determinant, the two interpolations and the fixed-frequency singular integral. In particular the absorption with $M>C_n+2$ in (25) currently uses unrestricted flatness.
