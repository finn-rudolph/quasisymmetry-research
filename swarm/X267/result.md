# X267 · Projective alternatives in companion 13

**Proved** [Fast.Projective.curves](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean)
at `d32787f2df10b6244cbcb6dc9f3bb35dc3fe4f43`. No open dependencies,
mathematical gaps or proposed frozen changes. The proof also closes
`Compact.list` and `Path.projective` on this branch.

## Proof

[TransverseMotion](../../lean-pressure/QS/Proofs/TransverseMotion.lean)
proves `Motion.classify` for any characteristic-zero field $R$. The
original signature of `curves` includes an unused real algebra structure.
I left it in place. The only other edit to the target file is the import.

1. `quartic_eq` and `system` identify the six formal series with
   slots $4,5,12,40,41,42$ of the common system. The integer Lie field
   is twice the given principal field. The Euler coefficient is zero.
   In particular the entire quartic vanishes as a series, exactly what
   `Shell.Lie.zero` needs. In the compact chart, `Scale.motion` obtains
   this from scaled derivatives of the original equations at every order.
2. In `projective`, choose a weight-one series $f$ with nonzero
   constant. In $F=\operatorname{Frac}(R[[X]])$, divide each coordinate
   by $f^{w_i}$. Homogeneity via `Direction.scale_jet` preserves the
   zeros of the ten Lie jets computed **before** division. Apply
   [Shell.ten_jets](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean).
   The checked weight-15 section of [X251](../X251/result.md)
   replaces the double-cover degree calculation of X153. No new
   data or certificate is needed.
3. `fraction_constant` is a shortcut for the algebraic case.
   Any element of $F$ algebraic over $R$ is integral over $R[[X]]$,
   so it belongs to that integrally closed ring. Subtract the constant
   term. The result remains integral over $R$, hence is a unit if
   nonzero. Its constant term is zero, ruling out a unit. Thus every
   algebraic ratio is constant. Differentiating $f^{w_i} c_i$ at
   zero gives `velocity`, and `equilibrium` gives all seven equations
   at rate $f'(0)/f(0)$. We never extend the derivation to fractions.
4. In the other branch, `rescale` restores the unnormalized cone
   equations. The same constant lemma applies to the sign $j$ on I
   because $j^2=-1$. Thus `specialize` can pull the identities back
   through the injective series map and evaluate at zero, even when
   $u$ or $a$ vanishes there. No algebraic closure of $R$ is assumed.
   When there is no pivot at all, the initial quartic gives $8s^2=0$,
   putting the origin on V.

## For the other direction tests

These deductions are for a further argument and have not been formalized
here. The normal equations and exclusions in `Path.no_other` remain separate.

* On A with $u_0=0$ at a nonzero projective point, $t_0$ and $b_0$
  are nonzero by $(b_0+2t_0)^2=2t_0^2$. Thus $u'(0)=-t_0 b_0$ is
  nonzero. Normalize **in the fraction field** by $u$, which is a
  nonzero series. Both $t/u$ and $b/u$ are transcendental over $R$.
  Indeed, a constant ratio contradicts the values at zero after
  multiplication by $u$. This rules out the algebraic and isotropic
  branches of `ten_jets`, and $u/u=1$ rules out V. The resulting
  generic A satisfies $1+(t/u)^2 \ne 0$ and has the transcendental
  parameter needed for [Normal.angular_rank](../../lean-pressure/QS/Lib/IndependentClockDimensionAngularRank.lean).
  The remaining step is to transport the first variation to this
  generic point. Differentiating arbitrary residues at the original
  place would not be justified.
* On V with $a_0 \ne 0$, put $s_0=2j a_0^2$. The rate of $b/a$
  at zero is $2(j a_0+b_0)$. Off the fixed ratio $b_0=-j a_0$,
  this is nonzero, so $b/a$ is transcendental over $R$ by the same
  constant lemma. In the $a$ chart A is impossible. The isotropic
  equations would give $s_0=-2(b_0/a_0)a_0^2$, forcing the fixed
  ratio $b_0/a_0=-j$. This leaves the moving
  vertical cone and the transcendence input for the
  [vertical minor](../../lean-pressure/QS/Lib/IndependentClockDimensionVertical.lean).

## Internal checks

The [targeted build and axiom checks](checks.txt) passed. All six
roots in [Axioms.lean](Axioms.lean) report only `propext`,
`Classical.choice` and `Quot.sound`. The unassigned inherited
obligations `Path.no_other`, `Path.iso_limit`, `Path.fast_center`
and `Path.fast_grading` are still present in
[TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
None is a dependency of any checked root. ORCH handles the combined
audit and comparator.

The sandboxed sync wrapper could not lock the worktree index.
I committed named paths with Git and used a scratch copy of the clean
index for the final lane sync.
