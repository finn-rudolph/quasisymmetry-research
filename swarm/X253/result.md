# X253 · A meridian from the joint atlas

**42, `QS.PreferredHelicity.proof`, proved in Lean at `a9e7e5348dcceb127b49dc2bcf24b54a956bedc8`.**
The frozen statement and marking are unchanged. No mathematical GAP, new or inherited
open lemma, or proposed change to a frozen statement. These are internal checks.

## The loop

[PreferredAtlas](../../lean-pressure/QS/Proofs/PreferredAtlas.lean) implements
[X250 §3](../X250/result.md#3-transfer-a-small-meridian-using-the-atlas).
The equilibrium restricts to the open punctured filling. The existing regular
label and the chart in each primitive representation then give both hypotheses
of 01. Only the atlas conjunct of `JointBoozerAtlas.proof` is used.

* `family` and `paste` use the [referee's finite subdivision](../X250/REVIEW.md#3-meridian-transport-in-42).
  At the common endpoint, express the old chart as the new one precomposed
  by the affine change from `leaf_change`. Apply that change to the whole next
  family. Closed pasting gives continuity, which suffices at each seam.
* `transport` keeps the target label as a parameter. Write J for the closed
  label interval and K for the compact angle square. The continuous surjection
  $(t,q,u) ↦ (t,Y(q,u))$ from $J × J × K$ to $J × V_J$ is a quotient map.
  Any two representatives of a point differ by periods, also periods at t.
  Hence $P(t,Y(q,u))=Y(t,u)$ is well defined and jointly continuous.
* `PreferredAtlas.move` works for **any continuous $2π$-periodic loop in the
  punctured filling**. The compact label range and target have interval hull
  in I. Interpolate from each point's own label to the target, clamping to J
  outside the time interval. This gives a continuous homotopy on the whole
  parameter plane. Every slice stays in the punctured filling and has period
  $2π$, even when the angle choices themselves jump.
* In [PreferredHelicity](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L664),
  `PreferredMeridian_small` starts with a normal circle in the open solid,
  small enough to have positive radial coordinate. Its core projection is
  $ε(\cos v,\sin v)$, so the winding is +1. I lift the argument of the
  projected homotopy on the plane, avoiding the extra logarithm descent of
  X250. Its increment over a turn is continuous in time and lies in $2πℤ$.
  [PreferredWinding_transfer](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L238)
  gives winding +1 on the target leaf. `PreferredLeaf_meridian` needs no
  rotation hypothesis. It asserts a periodic loop, with no claim of simplicity.

## Signs and dependencies

In [PreferredRep_main](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L744),
a lift of the transported loop pairs the core row $k$ with an integer vector
to give +1. This makes $k$ primitive. The half-turn still excludes the rotation
line. For the positive rotation orbit with lifted turns $(p,q)$ the core
projection is fixed and the azimuth turns once, so $k·(p,q)=0$ and
$n·(p,q)=1$. The strength gives $Mp-Nq=0$. Thus $(p,q)$ is primitive and
both $k$ and $(M,-N)$ are $±(q,-p)$, each up to an overall sign.

[PreferredLeaf_exists](../../lean-pressure/QS/Proofs/PreferredHelicity.lean#L875)
orients the normal by the field and uses the inverse winding matrix times
$\mathrm{diag}(-1,1)$. This gives core row $(-1,0)$ and azimuth row $(0,1)$.
The auxiliary +1 loop establishes primitivity. The preferred meridian itself
has winding −1. The arbitrary-chart and preferred-chart conclusions both
remain, including $M=±1$ and $N=0$ in the preferred marking.

I checked the alternative in scratch before replacing the original argument
in `65a73b0`. With 01 already present, `a9e7e53` also reuses its
`isJointChart_changeAngles`, `phase_change_pair` and `pair_of_parallel` for
the marking and integer algebra. The two assigned proof files together are
136 lines shorter than the original file. The three independent plane files
are unchanged and absent from the imports of 42. Their public theorem
[PlaneMeridian_plane](../../lean-pressure/QS/Proofs/PlaneMeridian.lean#L263)
remains available separately.

## Verification

[Checks and reproduction](checks.txt) include printed Lean proof terms
tracing 42 through the meridian and transport to 01, the import closure,
and the frozen hashes of 42 and Marking. The targeted cached build passed
for `QS.Proofs.PreferredAtlas`, `QS.Proofs.PreferredHelicity`, the separate
`QS.Proofs.PlaneMeridian` and the Angular, Propagation and Pressure interface
tests. The forbidden-construct scan of both edited files was clean.
`#print axioms` on 42, both public transport lemmas, the inspected private
steps, 01 and the independent plane theorem gave only `propext`,
`Classical.choice` and `Quot.sound`. ORCH owns the combined package audit.

The sandbox mounted the worktree index read-only for `swarm/sw sync X253`.
I used the approved Git commands to commit the named files directly and
ran the sync helper with the lane files already committed.
