# X280 · The signed seventh weight for 13

**Proved** [QS.RankTransverse.V.Fast.Angle.Signed.seventh](../../lean-pressure/QS/Proofs/TransverseCenterBand.lean)
on branch X280 in commits `19c806a` and `e3edb4c`. Both signs are covered by
the single assumption $j^2=-1$ in the supplied chart. No GAP, new admissions,
frozen edits or proposed changes of statement.

## Comparison

The [proof](../../lean-pressure/QS/Proofs/TransverseSeventh.lean) works on
the actual corrected [Jet.N](../../lean-pressure/QS/Proofs/TransverseInvN.lean).
It uses the following direct comparison in place of the family deformation
in [X157](../X157/algebraic.md#compact-charts-and-the-scope-of-the-transfer).

1. [Read.corrected](../../lean-pressure/QS/Proofs/TransverseSeventhRead.lean)
   moves a factor of **360** into each coefficient of the four profile
   degrees with ordinary simp lemmas. The kernel checks the resulting
   integer formula, including the carry guards. This reuses the pilot
   arithmetic and needs no generated data.
2. [Jets.project_sum](../../lean-pressure/QS/Proofs/TransverseSeventhProject.lean)
   evaluates the two sums in [X265's formula](../../lean-pressure/QS/Proofs/AlgSignedLift.lean)
   at $c=\ell=0$. Each equals $\ell Y c^5$ times the corresponding
   projected polynomial in the raw jets. Halving the even curvature exponent
   gives powers of $K$. Slot 19 is zero in the ordinary projection and
   holds the sign in the paired one. The profile slots are
   $C_2=C_3=1$, $C_{25}=e/4$, $C_{28}=H_{22}/3$ and
   $C_{29}=H_{13}-ej_{\rm profile}/4=\Pi/4$.
3. [lowerWeights](../../lean-pressure/QS/Proofs/TransverseSeventhCheck.lean)
   subtracts the ordinary projection first. Only the remaining terms of
   weight above five without $K$ undergo the [change of jets](../../lean-pressure/QS/Proofs/TransverseSeventhJets.lean).
   After subtracting the paired projection, every such monomial has
   weight at most six and includes both signs. The weight counts $K$
   twice, $X$ once, jet $i$ with $i+1$ and $r$ with zero.
4. [Jets.lower](../../lean-pressure/QS/Proofs/TransverseSeventhLower.lean)
   proves the scaled difference is in $(c,\ell)$. A term without $K$
   of weight at most five keeps $\ell$. A factor $Kc^2=Y(1-t^2)$
   or a matched pair of jets supplies $1-t^2$, so $\ell Y(1-t^2)=c^2$
   leaves a positive power of $c$. No division by $1\pm t$ is needed.
   The signed jet hypotheses are used only through index six.

For clarity, the unshifted corrections from [disk (2)](../X157/disk.md#L201)
are $-12 K^2 X D_4/5$ and $-2 K(X+2p)E_P/5$. Multiplication by
$\ell Y c^5$ gives $-12 c^2Y^2(1-t^2)xD_4/5$ and
$-2 c^4Y(x+2)E_P/5$. Both vanish on the section. The shifted
$I_4$ convention of X157, algebraic (5), changes the second expression.
The direct check retains both full corrections with the unshifted convention.

## Verification

The cached targeted build and [axiom checks](axioms.txt) passed at
`e3edb4c373f1650fca31c910dafcff83da14f51b`. The theorem, the checked
helpers, X204's `Flow.identity_N` and X272's `Signed.source_zero` at
`3d0219a` use only standard axioms. The scratch copy of X272's consumer
still has its inherited `Signed.residual_identity` admission for X276,
so its `residual_zero` and `residual_law` report `sorryAx`. No local
package audit or comparator was run, per the pressure guide.

The [exact test](check.py), run with `swarm/sw run X280 swarm/X280/check.py`,
matched all 1,136 V terms to X204, checked both corrections, and compared
the pilot before and after the signed substitution. Of 191 top terms,
113 have no $K$, 62 have one and 16 have two. In the collected polynomial
only $e,H_{22}$ occur among the free profiles. Slot 29 can be kept
at its supplied value without affecting this section. The paired
top has 159 terms for each sign. See [output](comparison.txt).
All checks here are internal.
