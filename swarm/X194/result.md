# X194 · Formal rotation at the core

**Companion 36, `QS.FormalRotation.proof`, proved.** One oriented normal works at all core points and all orders. Both the generator difference and the actual scalar `currentDefect B Φ` have zero full spatial jets there, including order zero. There are no open lemmas or mathematical GAPs.

**Weaker hypothesis.** [`QS.CoreFormal.without_density`](../../lean-pressure/QS/Proofs/FormalRotation.lean) drops `DenseNonzeroSpeedNearCore I a` from both conclusions. Companion 03 gives the Lie derivative identity on the entire solid. Thus the first reduction in [X154/circle](../X154/circle.md) requires no branch split, as anticipated in [X164 §4](../X164/audit.md#4-equality-with-the-actual-rotation) and the [X184 review](../X184/REVIEW.md). No change to the frozen statement is required. The proof permits constant pressure, closed magnetic field lines and all Hessian ranks. This gives formal agreement only. The proof has no dependency on CircleTube.

## Route and reusable steps

The files below are in [lean-pressure/QS/Proofs](../../lean-pressure/QS/Proofs). I retained M257's orientation via 08 and strain identity via 03 in `CoreFormalStart`, repaired the unfinished ambient shear calculation in `CoreFormalFirstJets`, and replaced both open induction steps with one argument.

* `CoreFormalFrame`, `CoreFormalJets` and `CoreFormalProjections` use three commuting derivatives. Write $X$ for horizontal dilation, $Y$ for vertical translation by the unit normal, $D$ for rotation, and $g=|X|^2$. For $W=K-D$ use $gW=uX+vD+gzY$ and $gB=pX+tD+qY$. Here $p$ is a radial projection and $q$ is the vertical projection multiplied by $g$. The core values $g=ρ=r^2$ and $t=τ=B·K$ are nonzero constants. The proof keeps the actual radius.
* `CoreFormalAverages` supplies two single-valued primitives. The weighted orbit integral gives $KH=h$ since $h$ has mean zero. The orbit mean $A$ of physical height satisfies $KA=0$ and $YA=1$ on the core. The latter follows from the first shear shape by the variational equation. No higher-order differentiation of the return map is required.
* `CoreFormalStrain`, `CoreFormalEquations`, `CoreFormalRows` and `CoreFormalCurl` project (80) and cross the mixed rows. Assume $W=O_{d+1}$ and $h=O_d$. The strain and trace leave only $f=X^{d+1}z$ in degree $d+1$. Each $h_j=X^{d-j}Y^j h$ is a $D$ derivative by $KH=h$, and so is $f$ by $KA=0$. A $D$ derivative satisfying a homogeneous real first-order equation vanishes by Rolle's theorem and an integrating factor (`CoreFormalPeriodic`).
* `CoreFormalModes` avoids Fourier decomposition. Put $a=Xp$ and $b=Yp$. The derivative version of (83) gives
  $$
  τ Df+(d+2)af=ρτ D h_0,\qquad bf=ρτ D h_1,\qquad D h_j=0\quad (j\ge2)
  $$
  for indices present. Thus all $h_j$ with $j\ge2$ vanish. For $d\ge1$, commutation gives $Da=Db=0$. If $d\ge2$, the transport equation with two vertical derivatives gives $b h_1=0$, hence $b D h_1=0$. Together with the mixed row this gives $D h_1=0$ even where $b=0$. For $d=1$, differentiate $bf+ρ(b h_0-a h_1)=0$ from transport and the mixed row. This gives $τ D(bf)+a(bf)=0$. Since $bf$ has a primitive, it vanishes. In either case $h_1=0$. Radial transport now kills $h_0$ (given zero at $d=0$), then the first row kills $f$.
* `CoreFormalAmbient` proves the transverse-to-ambient step. A tangential derivative preserves vanishing order along the whole circle. Any fixed spatial derivative therefore costs at most one order by frame expansion. `CoreFormalSystem` and `CoreFormalOrders` apply this to both conclusions.

## Verification

Proof commits on the assigned X194 branch are `13c85ac`, `ddd5c25` and `94f75d0`. The witness, frozen modules, vacuum project and other lanes were left untouched.

* `swarm/sw lean-pressure X194 lake build QS.Proofs.FormalRotation` succeeded. In a scratch module importing `QS.Proofs.FormalRotation` and `QS.Proofs.CoreFormalOrders`, `#print axioms` on `QS.FormalRotation.proof`, `QS.CoreFormal.without_density` and `QS.CoreFormal.all_orders` reported only `propext`, `Classical.choice` and `Quot.sound`.
* `LEAN_NUM_THREADS=1 PYTHONUNBUFFERED=1 SW_TIMEOUT=3500 swarm/sw lean-pressure X194 check.sh` passed on the final Lean sources with 174 register rows, 136 frozen files, 785 project files, zero forbidden hits and 14,984 declarations audited. It reports both `QS.FormalRotation.proof` and `QS.FormalRotation_witness.proof` as frozen and proved. The 51 direct unfinished declarations elsewhere in the package are outside their dependency closures.

The sandbox mounted the Git worktree index read-only. Escalation for the sync wrapper failed. I used approved Git commands for the named files and ran `swarm/sw sync X194` on a scratch copy of the clean index, then checked the actual worktree.
