# Round 25 · The rigidity theorem with isodynamic surfaces, proved in Lean

23 December 2026

**An equilibrium with nested flux surfaces around an axis that is quasisymmetric on each of them is axisymmetric. Lean
now checks this also when the field strength is constant on some of the surfaces.** The proof has no unproved lemma
left. Its main case ends with a shorter argument than before, and a clean build takes about four hours on one large
node. No external kernel has given a verdict yet.

The [aim](aim.md) was to simplify the proof of the pressure theorem and its formalization, and to formalize its
[extension to surfaces of constant strength](../../knowledge/graph/fc0f10e6.md). Part 1 covers this. Part 2 covers the
mathematical side lanes. They lie outside the aim and settle none of the [open questions](../../OPEN_QUESTIONS.md), but
narrow several. The grades (ACCEPTED, accepted in outline, CLAIM) are those of the linked reviews.

## Part 1 · The Lean theorem

### What is proved

[`QS.Rigidity`](../../lean-pressure/statements/Rigidity.md) concerns a smooth, nowhere-zero field with smooth scalar
pressure on an open solid torus. A closed field line is the axis. Around it, the compact connected levels of a smooth
regular label form nested flux surfaces that shrink to the axis. On **every** surface the strength depends on one
combination $M\vartheta-N\varphi$ of some Boozer angles, with $M,N$ coprime. Angles, integers and profile may be chosen
separately on each surface, and the profile may be constant. So may the pressure.

Then the axis is a circle, and every rotation about its normal through the centre preserves the domain, the field and
each given flux surface. The strength varies on all surfaces near the axis. Where it varies, the helicity in the
standard marking is $\pm(1,0)$. If $\nabla\times\mathbf B=\lambda\mathbf B$, then $\lambda$ is a smooth flux function off
the axis.

At the start of the round Lean had this only if the strength varies on every surface (`QS.PressureRigidity`). The user
retired that theorem on 21 December, because the new one implies it. It was last checked at commit `713cbdf`
([log](cluster_out/X337_top/top_33974470.txt)).

### What changed in the proof

- **A shorter end of the main case.** In the main case the flux function has a definite Hessian at the axis, and the
  proof expands the equations in the distance from the axis. It used to need all equations through fifth order. The
  [new end](../../swarm/X313/REVIEW.md) first solves them through fourth order on an arbitrary piece of the axis.
  If the curvature $k$ varies, it must have the form $k^2=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$, with one of two speeds
  $\omega$. Three numbers from the fifth order, two for one speed and one for the other, exclude both. Fourth order
  alone does not suffice on a piece of the axis: Lean contains a
  [solution with varying curvature](../../lean-pressure/statements/PressureP5Rigidity.md#active-quadratic).
- **Continuation across surfaces of constant strength.** The rotation found near the axis is continued outward. The
  delicate case is a surface on which $|\mathbf B|^2$ and all its transverse derivatives are constant. There the
  argument needs nonzero magnetic shear. An [explicit formula](../../swarm/M280/REVIEW.md#relation-to-the-graph)
  now gives it without the Cauchy–Kovalevskaya theorem (ACCEPTED, with a
  [second check](../../swarm/M286/REVIEW.md)). It shows more: at the edge of an axisymmetric region the shear is
  nonzero as soon as $|\mathbf B|^2$ and its first two transverse derivatives are constant on the surface. It can vanish
  if only the first derivative is.
- **Cheaper calculations.** Stating the number types in generated formulas explicitly cut one module from 5,088 to
  114 s in a [matched pair of runs](../../swarm/X315/REVIEW.md#verdicts). This changed no mathematics.

### What Lean checks, and what rests on paper

- **Checked.** The [audit of 22 December](cluster_out/ORCH_clean/clean_34053817.txt) covers all 4,646 modules
  ([JOBS](JOBS.md), 12-22 04:15). Every registered statement is proved, there is no `sorry`, and only Lean's three
  standard axioms occur. The [public repository](publication/result.md) finn-rudolph/quasisymmetry-lean has the same
  Lean code with edited comments and without the tests. It was prepared outside the lanes and not refereed. Its
  [build](cluster_out/ORCH_ship/ship_34079161.txt) gave the same axioms.
- **Reviewed by a referee.** Whether the Lean text says what is meant is not something Lean can check. A
  [referee](../../swarm/M274/REVIEW.md) first reconstructed the theorem from the Lean text without comments, then
  compared it with the paper and the project's sources: FAITHFUL.
- **On paper only.** `QS.Rigidity` implies the retired theorem by
  [relabelling the surfaces](../../swarm/M274/REVIEW.md#comparison-with-the-proved-results). Eight of the nine
  statements of the new end, and the three on particular solutions, have only written examples showing that their
  hypotheses can be met. The theorem does not depend on these examples.
- **Not covered.** The theorem's first two conclusions are Theorem 1 of the user's paper. Its other two theorems and its
  third-order example are [not formalized](publication/result.md#what-is-in-the-public-tree). The theorem does not say
  whether a filling with a surface of constant strength exists. In its Lean example the strength varies on every
  surface.
- **No external verdict yet.** The comparator confirmed that statement and axioms match. At the close Lean's own kernel,
  paranoid, lean4lean and con-leche are running on the finished proof, as is a replay module by module. Two more
  kernels, nanoda and con-ron, stopped at size limits without rejecting anything. Results go to [JOBS](JOBS.md),
  ORCH/comparator.

### Size and cost

| | 19 Dec, start: `QS.PressureRigidity` | 21 Dec: both theorems with examples, old end | 22 Dec, close: `QS.Rigidity` with example |
|---|---|---|---|
| Source | [review of the cost map](../../swarm/M273/REVIEW.md) | [census](lean_redundancy_census/README.md), not refereed | [guide](../../lean-pressure/README.md#checking-the-top-theorem) |
| Kind of number | model from single modules | model from single modules | one clean build |
| Project modules | 3,991 | 4,385 | 4,332 |
| Longest chain of dependent modules | 24.3 h | 8.3 h | 3.9 h |
| Largest single process | 673 GiB (older record) | 673 GiB (same record) | 383 GiB |
| Whole build | not measured | not measured | 4 h 8 min, 833 GiB, 16 cores |

The columns were measured under different conditions, so their ratios are not speedups. The first two add up module
times from several machines and older runs, partly with long waits for network storage. The last is one build on a local
disk with Mathlib prebuilt. Two modules on [mixed poles](../../lean-pressure/CALCULATIONS.md#25e-and-25c-mixed-poles),
which must run one after the other, make up 3.5 of the 3.9 h.

### Measured against the aim

- **Extension: reached,** with one notion of quasisymmetry for all surfaces, as agreed.
- **Faster and lighter: reached, but still heavy.** One module alone needs 383 GiB.
  [Five more simplifications](../../swarm/X338/REVIEW_1.md#simplifications-in-decreasing-order-of-value) are proposed
  and not started. A clearly shorter build would need work on the two modules named above.
- **Conceptually simpler: only at the end of the main case.** The split by the rank of the Hessian, the algebraic
  classification through fourth order and the analysis of its singular points remain. By an
  [unrefereed estimate](page_estimate/README.md) a written proof would take about 600 pages (450–820), and the new end
  does not change this.

Several attempts to replace a hard case by a conceptual argument failed:

- A [search for new geometric objects](../../swarm/M275/REVIEW.md) gave structural results, but no new proof that the
  axis is a circle.
- If the Hessian has rank one, [formal expansions do not suffice](../../swarm/X312/REVIEW.md#important). They allow
  periodic solutions with varying curvature, even about a closed embedded axis. The proof needs geometric information
  such as the strict minimum of the flux function (ACCEPTED).
- [Pointwise identities](../../swarm/M296/REVIEW.md#what-it-excludes-and-what-it-leaves-open) of the usual kinds, valid
  uniformly near certain resonant circles, cannot force constant curvature. Sign arguments with a degenerate positive
  term are not excluded.
- The first two field-line-transported modes
  [were not excluded](../../swarm/M276/REVIEW.md#what-it-answers) without the algebraic analysis. A
  [short local argument](../../swarm/M328/REVIEW.md) at one kind of singular point is exact for generic parameters only,
  and no saving in Lean is expected from it.

## Part 2 · Mathematical side lanes

### Expansions near the axis

- **Fourth order depends on the counting.** In the usual near-axis counting the equations through fourth order have
  [solutions about non-circular axes](../../swarm/M278/REVIEW.md#verdicts), one of them closed and embedded with three
  periods. They satisfy the equations exactly (ACCEPTED). Closure is numerical, to $10^{-30}$. Outside two curves in
  this family, and so for the closed example, they do not come from equilibria, because the next radial equation has no
  periodic solution. The user therefore decided on 20 December that "fourth-order quasisymmetric" includes solvability
  of the next radial equations.
- **With this definition** an expansion about a closed axis is axisymmetric about a circle, or its axis belongs to one
  of three explicit curves in parameter space. There it closes only if a certain angle is a rational multiple of $\pi$.
  This is accepted in outline. It is conditional on hypothesis (K), that the last unclassified solutions also have the
  curvature formula of Part 1, and on some earlier steps not yet rerun with shear.
  - [(K) is not proved](../../swarm/M293/REVIEW.md#verdicts). It is reduced to a short list of local computations and one
    algebraicity theorem not yet rechecked with shear (accepted in outline). The cluster runs for a generic real
    parameter ended without an answer.
  - The angle is an [exponent of a Painlevé III solution](../../swarm/M292/REVIEW.md#verdicts) (ACCEPTED). Whether it is
    ever rational on the three curves is open.
- **Settled:** if the transform on the axis is $\iota_0=N$ (for $M=1$), a closed axis with nowhere-zero curvature is a
  circle [already at third order](../../swarm/M294/REVIEW.md#verdicts) (ACCEPTED).

The rigidity theorem does not depend on these open points, because it also uses fifth order.

### One quasisymmetric surface, or two

- **One surface can determine the field** (all ACCEPTED). For analytic force-free fields with all lines closed, the
  surface, the strength on it and the class of the closed lines [fix the field](../../swarm/X314/REVIEW.md#verdicts). For
  analytic force-free fields with nested surfaces and a given transform profile $\iota(\psi)$, the surface and its
  strength [fix the field](../../swarm/M311/REVIEW.md#verdicts) if $\iota$ there is irrational, or rational with nonzero
  shear. With pressure this is proved only for equal pressure profiles and irrational $\iota$. Two smooth fields with
  the same data differ at most by a term that vanishes to all orders at the surface. In these classes two
  quasisymmetric surfaces would be a property of one determined field. No such pair was found or excluded, so
  Question 2.b stays open for analytic fields.
- **Shear.** Suppose the quasisymmetric surface is a surface of revolution with nonzero shear, in a smooth field with
  constant pressure nearby. In the quasi-axisymmetric case with finite transform, and in the resonant case,
  [the field is axisymmetric near it](../../swarm/M289/REVIEW.md#verdicts) (ACCEPTED). On surfaces that are not of
  revolution, shear is neither excluded nor realized with nested surfaces.
- **Shells.** The known smooth field with a quasisymmetric shell is axisymmetric on that shell and loses the symmetry
  farther out. Whether a shell can be quasisymmetric without being symmetric itself is open.
  - It cannot if the field is force-free, all lines close, and the lines on each surface are
    [congruent as curves parametrized by $\int|\mathbf B|\,d\ell$](../../swarm/M302/REVIEW.md#verdicts), for example
    circles (ACCEPTED, smooth).
  - Near a tokamak, no first-order deformation
    [keeps quasi-axisymmetry and breaks axisymmetry](../../swarm/M281/REVIEW.md#important) on the surfaces and for the
    toroidal mode numbers $n\ge2$ tested (CLAIM, numerical, two engines). At finite amplitude nothing is known.
- **Surfaces accumulating at the axis.** The open case is that of analytic fields at constant pressure with all lines
  closed. For non-resonant quasisymmetric surfaces it is [equivalent](../../swarm/M301/REVIEW.md#relation-to-the-graph)
  to a question about weakly quasisymmetric fields: must $\mathbf B\cdot\mathbf u$, with $\mathbf u$ the symmetry field,
  be a flux function? (The reduction is ACCEPTED.)

**Correction.** An accepted local lemma concerned a field with a Euclidean symmetry and a second symmetry field
$\mathbf u$ that is not Euclidean. It said that $|\mathbf B|^2$ and its derivative along the field are then dependent.
This [needs the hypothesis](../../swarm/M275/REVIEW.md#important) $\mathbf B\cdot\mathbf u\ne0$, and fails without it even
in vacuum. The theorem on fillings is not affected.

**Vacuum and sums.** In vacuum a periodic third-order solution with varying curvature
[exists](../../swarm/M277/REVIEW.md#important) (ACCEPTED), which answers an
[earlier question](../../knowledge/graph/85a384b9.md) of ours negatively. Up to rescaling it
[has no deformation](../../swarm/M300/REVIEW.md#verdicts) (ACCEPTED), and its axis does not close. For Question 4, every
known quasisymmetric sum of two fields with different symmetries
[is itself symmetric](../../swarm/M290/REVIEW.md#relation-to-the-graph) (exact).

**Not reviewed.** The user stopped a lane on a [concrete equilibrium that loses its symmetry](../../swarm/X335/quartic.md).
Its convergent power series is an unreviewed CLAIM. The side lanes not mentioned here do not change the picture
([LANES](LANES.md)).

## What several lanes have in common

1. **One family of curves.** The curvature formula of Part 1 returns in several lanes on low orders. It is all that
   survives with varying curvature in the Lean proof, and the three exceptional curves lie in it. In part this is by
   construction, because the lanes searched there. The nearest thing to a reason is in
   [the cost map's review](../../swarm/X312/REVIEW.md#the-common-metric): two metric invariants are constant on the
   fourth-order solutions without transported modes, and that gives the family. So far their constancy is derived only
   through the classification of the singular points. (This comparison is the record's, not a review's.) For closed
   axes (K) [would follow](../../swarm/M278/REVIEW.md#open-questions) if every periodic third-order solution without
   transported modes were in the family. One [special case](../../swarm/M299/REVIEW.md#verdicts) is proved: if the
   ellipse of the leading cross-section has constant shape, it turns uniformly (ACCEPTED).
2. **Closed lines without shear.** In our reading, four lanes leave open the case where all lines close, or where
   the transform is rational and the shear vanishes: the
   [accumulation question](../../swarm/M301/REVIEW.md#open-questions), shells with
   [lines of varying shape](../../swarm/M302/REVIEW.md#open-questions), the
   [exceptions to uniqueness](../../swarm/M311/REVIEW.md#verdicts) and the
   [deformations near a tokamak](../../swarm/M281/REVIEW.md#important). If all lines close on a band, a function that
   is constant along them need not be a flux function.

## What is still needed

- **Formal:** the verdicts of the external kernels. The remaining simplifications are optional.
- **Mathematical:** (K); whether an exceptional axis can close; two quasisymmetric surfaces in one analytic field; shear
  on a quasisymmetric surface that is not of revolution; a quasisymmetric shell without a symmetry of its own.
  Proposals are in [LANES](LANES.md#next-lanes).
