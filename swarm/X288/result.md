# X288 · Zero angular velocity in companion 20

**Proved** `QS.ParticularAlg.Fast.Branch.Angle.axis` at
`f1132c21dc63f8e3ca6a92b94932188d9b380dd3` in
[AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
No new admissions, GAPs or proposed changes to frozen statements.
The two signs are treated together. No generated data were needed.

## Argument

I kept curvature generic and worked one order beyond the linearization.
This avoids the section at $k^2=0$, the local dimension argument and the
invariant curve in [X153 A](../X153/directions.md#angular-directions-a).
The proof uses the actual pressure orbit from [X259](../X259/result.md).
It does not require the stationary tests, the moving conic exclusion
or the pole bound on the fourth row.

1. [AlgAngleAxis](../../lean-pressure/QS/Proofs/AlgAngleAxis.lean)
   uses $p$ as pivot, $e=1/p$, $t=T/p$, $b=β/p$, $a=α/p$,
   $l=S+2b$, $c=(b+2t)^2-2(1+t^2)$, $x=-nσ/p$ and $δ=eD$.
   Choose $r$ of largest valuation size among $(a,l,c,x,e)$.
   Write $(A,L,C,X,E)$ for their ratios to $r$, and put $N=En/k^2$,
   $I=E I_2$. One ratio equals 1. X259's first-order formulas
   put the generators and $μ=δr/r$ in the local ring of elements with
   all iterated $δ$ derivatives bounded.
2. [AlgAngleAxisRank](../../lean-pressure/QS/Proofs/AlgAngleAxisRank.lean)
   applies `Normal.vanish_all` in the quotient by $r$. Use the trivial
   order on the ordinary residue field for the coefficient tests.
   Only $t,b$ and their jets need limiting values. This makes the
   following five expressions divisible by $r$ in the local ring.
   $$
   4C+8(b+2t)I-2X-30tN,\quad 4L+20N,\quad
   4A+X+2tN,\quad 4bX-16N,\quad 4bN.
   $$
   In particular the calculation retains the potentially nilpotent
   velocity modulo $r$.
3. The ideal $(r,b)$ is proper and stable. Pass to a differential prime
   containing it by `Conic20.project`. The five relations force
   $N=E=I=L=0$, $A=-X/4$, $C=X/2$. Thus $X$ is one of $-4,1,2$ and
   $μ=0$. The image $ε$ of $t$ satisfies $ε^2=1$. This isolates
   both fixed directions without differentiating at the original place.
4. [AlgAngleAxisLayers](../../lean-pressure/QS/Proofs/AlgAngleAxisLayers.lean)
   checks the extra layer directly on the packed `L`, `fullB` and
   `fullM` of 20. Only terms with two tilt factors in that layer
   can survive at $E=0$.
   [AlgAngleAxisFrame](../../lean-pressure/QS/Proofs/AlgAngleAxisFrame.lean)
   applies the checks after the polar substitution. After division by $r$
   the $r$ coefficients in the doubled angular equation and scalar
   constraint specialize to $-7ε X^2/4$ and $-7X^2/2$.
5. Call the images of the five quotients in step 2 $Q,H,U,Z,M$
   and put $Y=X^2$. The second comparison in `AlgAngleAxisRank` gives
   $$
   \begin{aligned}
   2δQ&=8εH+3εZ-27M-5Y, & 2δH&=Z+εM-7εY,\\
   2δU&=4U+3M, & 2δZ&=-4Z+12εM,\\
   2δM&=-8M.
   \end{aligned}
   $$
   The scalar row says $16Q-64εH+32U-68M$ is constant.
   Differentiating and eliminating gives $-73728M+14336Y=0$.
   Since $δY=0$, this forces $M=Y=0$, contradicting $X≠0$.

## Targeted checks

Both commands passed on the proof sources above with
`SW_MEM_GB=5 LEAN_NUM_THREADS=1`.

```sh
swarm/sw lean-pressure X288 lake build QS.Proofs.AlgFastBranchPoleTests QS.Proofs.AlgFastBranchPrincipal QS.Tests.ParticularInterfaces
swarm/sw lean-pressure X288 lake lean scratch/X288_axioms.lean
```

The scratch module was

```lean
module
import QS.Proofs.AlgAngleAxis
import QS.Proofs.AlgFastBranchPrincipal

#print axioms QS.Conic20.Axis.rank
#print axioms QS.Conic20.Axis.Comparison.exclude
#print axioms QS.Conic20.Axis.Coordinates.pressure
#print axioms QS.Conic20.Axis.exclude
#print axioms QS.ParticularAlg.Fast.Branch.Angle.axis
#print axioms QS.ParticularAlg.Fast.Branch.principal
```

The first five checks reported only `propext`, `Classical.choice` and
`Quot.sound`. The consumer `principal` still reports `sorryAx`.
The inherited pole tests left open in this worktree are `Isotropic.tilt`,
`Isolated.exclude`, `LargeTilt.exclude`, `Vertical.axis` and `Vertical.beta`.
None enters `Angle.axis`.

The sandbox mounted Git metadata read-only for the sync wrapper.
The elevated wrapper request was rejected. I used the permitted Git
commands to commit the named files and ran `swarm/sw sync X288`
to refresh the lane timestamp.
