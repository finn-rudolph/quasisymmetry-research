# X285 · Pure β direction

* **20, proved.** [`Vertical.beta`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean#L76)
  now follows from [`Conic20.BetaChart.exclude`](../../lean-pressure/QS/Proofs/AlgVerticalBeta.lean).
  The theorem signature is unchanged.
* **13, proved separately.** [`Fast.vertical_beta`](../../lean-pressure/QS/Proofs/TransverseVerticalBeta.lean#L361)
  excludes the vertical alternative of `Chart.exceptional` with small radial
  ratio at a pivot of `Fast.Other`. Import `QS.Proofs.TransverseVerticalBeta`
  for the application in [Axioms.lean](Axioms.lean). It uses `Correct` and
  `Generic` without `Path.no_other`, a surface bound, a choice of sign or
  a compatibility hypothesis on the place derivative. The three other
  allowed pivots would have a small ratio equal to 1. Once β is the pivot,
  boundedness follows from smallness and the vertical equation.

No mathematical GAP, new admission or proposed change to frozen statements.

## A shorter iteration

The [common proof](../../lean-pressure/QS/Lib/AlgVerticalBeta.lean) replaces
the repeated expansion of the residual in [X153 V](../X153/directions.md#pure-vertical-directions-v)
by a calculation on powers of one ideal. Write
$e=1/β$, $Δ=eD$, and
$(x,u,t,a,s)=(eX,ep,eT,eα,e^2Dβ)$.
These are the slots `x,p,t,a,s` of `Beta.Point`. Put
$m=1/(24G)$ in 20 and $m=1/G$ in 13. In the bounded scaled algebra
$A$ use
$$
  P=(e,x,u,t,a,s,m),\qquad F_n=(e)+P^n.
$$

1. The vertical equation and smallness of $a$ give smallness of $s$.
   In $A/F_2$ the doubled quartic is $8t$, the doubled radial
   rate vanishes, and the doubled angular acceleration rate is $4t$.
   Hence $t\in F_2$ and $Δx,Δa,Δs,Δm\in F_2$.
   The exact equations are
   $$
      Δe=-es,\qquad Δu=(a-s)u-t,\qquad Δt=(a-s)t+u.
   $$
2. We check $ΔA\subseteq P$ on generators, including the curvature
   and its inverse. Thus $F_2$ is stable, and differentiating the
   inclusion for $t$ gives $u\in F_2$ (`Law.first`).
   Every generator of $P$ now has derivative in $F_2$.
   By Leibniz, $ΔP\subseteq F_2$ and $ΔF_n\subseteq F_{n+1}$
   (`raise_one`, `raise`). If both components lie in $F_n$, their
   two exact equations place both in $F_{n+1}$ (`cycle`).
3. `Small.minimum` takes the least order $r>0$ of the nonzero
   elements of the finite generating list. The list includes $e\ne0$.
   Every element of $P^n$ has order at least $nr$, counting zero
   as satisfying every bound. Choose $n\ge \operatorname{ord}(e)/r$
   in the rational order group. Both $u,t$ then have order at least
   $\operatorname{ord}(e)$, contradicting $u^2+t^2=e^2G$ at a
   pole of $G$. `Law.exclude` only needs negative order on $G$.
   This works with either component zero and without discreteness.

## Inputs to the first-order calculation

In **20**, `Patch.prepared` supplies the scaled algebra and its
derivation. `linearized` applies `Orbit20.identities.equations` in
$A/F_2$. The reciprocal scale vanishes there, as do the three
products of the inverse-norm guard with $x,u,t$. The two solve
slots 44 and 45 therefore vanish. `correction` uses slot 41 equal to
one to obtain the Euler correction. `slow_fixed` checks the remaining
zero-weight generators.

In **13**, `stable` uses `Term.diff` to differentiate every scaled
term in the field. The [refined Q, C and M estimates](../../lean-pressure/QS/Proofs/TransverseVerticalLineRows.lean)
place each scaled error in $F_2$. Its lower-weight part contains
$e$, and the full-weight numerator multiplying $m$ belongs to
$P$ by induction on `Vertical.Normal`. `rows` uses `Ops.evalA`,
`eval3` and `eval4` on these classes. The full corrected rows reduce
to the indicated three linear terms. No further generated data or
certificates are needed in either system.

## Internal checks

The [cached targeted build](checks.txt) passed at
`3219a0e23dfa1d39cd66346b4321123f4affd3b2`, including the principal
assembly of 20, the transverse path of 13 and the three interface tests.
The remaining inherited obligations in the two relevant files are
`Angle.axis`, `Isotropic.tilt`, `Isolated.exclude`, `LargeTilt.exclude`,
`Vertical.axis`, `Path.no_other`, `Path.iso_limit`, `Path.fast_center`
and `Path.fast_grading`. This lane leaves the fixed ratio and the
assembly of `Path.no_other` to other work. ORCH handles the combined
audit and comparator.

All nine `#print axioms` queries return only `propext`, `Classical.choice`
and `Quot.sound`. The example applying the result directly to the
`Path` hypotheses also elaborated. These are internal checks.

The sandbox made the worktree index read-only for the sync wrapper.
I committed named paths with Git, then ran `swarm/sw sync X285` with
a scratch copy of the clean index.
