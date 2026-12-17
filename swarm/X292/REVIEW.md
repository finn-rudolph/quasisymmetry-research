# X292 proof review · Finite isotropic directions in 13 and 20

**ACCEPTED** at `6b94591a1c57b8d2773959405b27a5136ed7ebc4` for both assigned theorems and their common rigidity argument. Both signatures are unchanged. Neither proof depends on an open lemma. I found no mathematical GAP or new admission. No frozen statement changed or needs revision.

## Evidence checked

I compared the 16 affected Lean files with `7163269`, after ORCH supplied the shared modules. The `lean-pressure/` tree at the reviewed commit is identical to the writer's verified `2734551` and the shared `298b5e3`. I checked the [final build and axiom evidence](verified.txt) against the [audit input](audit-inputs.sh) and the successful cluster log. The unconditional input's SHA-256 matches [the report](result.md), and all twelve query names match in order. The earlier conditional run in `axioms.txt` would leave the test as a premise.

* Cluster job 33402889 at `a05f818` built `QS.Proofs.AlgIsotropicCheck` and reported only `propext` for `Check.direct`. The calculation and its project imports are unchanged. The shared [AlgStarInputs](../../lean-pressure/QS/Data/AlgStarInputs.lean) hash matches the register. X292 adds no generated tables or split checks.
* The writer's cached build passed for that module, `AlgIsotropicRead`, `AlgFastBranchPoleTests` and `TransverseInvPath`. The other eleven axiom reports give only `propext`, `Classical.choice` and `Quot.sound` for `Fixed.multiplicative_arc`, `approach`, `System.exclusion`, `finite_iso`, both `Signed.tilted_prime` lemmas, both place limits, `Check.rigid` and the two roots below.
* I checked the application references in the cached Lean indexes, the relevant imports and the small exact arithmetic below. I did not rerun Lean or the large computation. ORCH retains the combined pre-merge audit. No package audit or comparator ran in this review.

`Lean: QS.ParticularAlg.Fast.Branch.Isotropic.tilt, commit 6b94591a1c57b8d2773959405b27a5136ed7ebc4, targeted check passed`

`Lean: QS.RankTransverse.V.Path.iso_limit, commit 6b94591a1c57b8d2773959405b27a5136ed7ebc4, targeted check passed`

## Integer jet and readout

[Check.direct](../../lean-pressure/QS/Proofs/AlgIsotropicCheck.lean) uses `decide +kernel`. The solver proposes a jet by integer division and an adjugate, filling only even orders 4 through 18. Substitution checks all six equations against $32z\,d/dz$ at **every** order 0 through 18. The four additional comparisons concern $(z\,d/dz-\mathrm{mRate})R$. Euler differentiation preserves order, so the top comparison needs no coefficient at 19.

[The readout](../../lean-pressure/QS/Proofs/AlgIsotropicRead.lean) uses [guarded multiplication and equality](../../lean-pressure/QS/Lib/AlgStarJet.lean) on the substituted expressions. It needs no correctness assumption on the solver's raw polynomials. Stored coefficient $n$ evaluates to $6439530638310^n$ times the decoded coefficient. This scale is nonzero in every characteristic-zero field. The initial values, constant profiles and slots $U=[z^4]Y$, $V=[z^6]t$ are checked separately.

[Solution.agree](../../lean-pressure/QS/Proofs/AlgIsotropicSeries.lean#L40) identifies the trial with any actual solution through order 18. The scalar resonances are precisely 4 and 6. I recomputed the four-variable block determinant for orders 0 through 18, including 12264 at order 12. It agrees with $(n+2)(n^3-6n^2-n+24)$. [Block.natural](../../lean-pressure/QS/Proofs/AlgIsotropicLinear.lean) also covers all higher orders, so zero slots imply a constant solution.

The actual pressure residual vanishes. Hence `compare_spec` cancels only the nonzero scale on the formula side. I checked the exceptional substitution exactly. If $U\ne0$, order 4 gives $d=-9/4$. Then $80510d+192237=22179/2$, so order 10 forces $V=0$. Order 16 now gives $-1002369078900 U^4=0$, a contradiction. With $U=0$, order 18 gives $56064896460748800 V^3=0$ independently of both profiles. This establishes [Rigid](../../lean-pressure/QS/Proofs/AlgIsotropicArc.lean#L107). Both applications supply `Check.rigid Check.direct`.

## Prime, arc and applications

[finite_prime](../../lean-pressure/QS/Proofs/AlgIsotropicPlace.lean#L22) extends boundedness from the eight generators to the signed image ring. The elements whose images vanish or have strictly positive order form a proper ideal $Q$, prime by additivity of order on nonzero products. For either root of $j^2=-1$, the change $(t,b,s)=(jT,-jB,-jS)$ puts all six generators of `Frame.tilt` in $Q$. The last equation combines the doubled spin relation with the $b$ and conic relations. The base unit 2 can be cancelled.

If $x\notin Q$, [approach](../../lean-pressure/QS/Proofs/AlgIsotropicApproach.lean#L153) uses `Core.stable` and [subprime](../../lean-pressure/QS/Proofs/AlgFastBranchGeneric.lean#L110) to obtain a differential prime $\mathrm{tilt}\subseteq P\subseteq Q$. Thus $x$ survives in the fraction field of $A/P$. No stability of $Q$ or derivative rule on residues is assumed. The weights 2 and 6 for $-D$ on $(x+2)/x$ and $\ell/x^2$ give the point $(-2,1,1,3,-6,0,0,0)$ even for $x=-2$ initially.

The [positive arc](../../lean-pressure/QS/Lib/AlgIsotropicEuler.lean#L185) starts from the original domain $A$, where $c\ne0$ has logarithmic rate 2 although $c\in P$. A separate prime avoids powers of a surviving positive component, and passing to a smaller differential prime preserves that avoidance. The [tangent test](../../lean-pressure/QS/Proofs/AlgIsotropicTangent.lean) handles rate 12 by block invertibility. A first failure of the Euler recurrence gives a functional vanishing on the square of the maximal ideal. Its last nonzero iterate under $D-n$ would give a tangent eigenvector invisible to all multiplicative coordinates. On the arc, rate $-6$ kills $\ell$, then the norm kills $c$. The [stable section](../../lean-pressure/QS/Proofs/AlgIsotropicSection.lean) retains the $xY$ correction and yields $4W+3R=0$ and $DR=\mathrm{mRate}\,R$ without dividing by $W$. Rigidity makes all generators constant, contradicting the nonconstant arc. This avoids the moving H1 projection at $x=1$.

* **20.** [Regular.system](../../lean-pressure/QS/Proofs/AlgIsotropicBranch.lean#L81) uses the chart rows, nonzero transverse parameter and `constants d s 19 = 0` to recover the full mixed remainder. [Isotropic.limit](../../lean-pressure/QS/Proofs/AlgIsotropicLimit.lean#L25) supplies the bounded chart, norm pole and doubled spin equation. [Isotropic.tilt](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean#L45) contradicts the given non-smallness directly.
* **13.** [Signed.system](../../lean-pressure/QS/Proofs/TransverseIsotropicSystem.lean) uses `full_W` and `log_W` with $d=2-e$ and $16h=13d^2-53d+58-48k$. [Fast.Angle.limit](../../lean-pressure/QS/Proofs/TransverseIsotropicLimit.lean#L79) restricts the order via `scalar_base` and handles both signs. [Path.iso_limit](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L98) retains `hg`, `hs`, `dv` in its signature. The proof uses none of them. Use `Fast.Angle.limit` or `Signed.tilted_prime` before the surface bound is available. The dependency on `Path.no_other` enters downstream in `Path.principal_direction`.

## Still open

The inherited admissions in the two edited application files are `Angle.axis`, `Isolated.exclude`, `LargeTilt.exclude`, `Vertical.axis`, `Vertical.beta` in 20 and `Path.no_other`, `Path.fast_center`, `Path.fast_grading` in 13. The prime lemmas can serve a fixed vertical landing once the six equations are supplied. Establishing such a landing remains separate. This verdict covers the assigned exclusions only.

For ORCH handoff, carry [AGENTS.md](../../AGENTS.md) forward and follow the [restart instructions](../ORCH/WORKING_MEM.md) at session start and after compaction, including the repository rules, full Lean and pressure guides and current user decisions.
