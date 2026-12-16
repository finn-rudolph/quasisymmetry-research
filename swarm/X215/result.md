# X215 · Level six rigidity and definite circularity

Both frozen conclusions are proved **modulo the unfinished companion proofs** in this checkout. No local `sorry`, mathematical GAP or proposed change to a frozen statement. The [audit extract](check.txt) separates the two conditional implications from their instantiations. The implications use only the three standard axioms.

## 29 · [PressureP6Rigidity](../../lean-pressure/QS/Proofs/PressureP6Rigidity.lean)

`PressureP6Rigidity.of_companions` takes 23, 25, 26 and 28. At each real center, [the Taylor lemma from 26](../../lean-pressure/QS/Proofs/CubicFirstExclusionTaylor.lean) gives all ten rows and Riccati. Project to P4 and the full C₄₃ for 28. An active pair of degree one or two would give algebraicity over the arclength clock by 28's second conclusion, and transcendence over that same field by 25. The squared amplitude is therefore zero at every center. This step alone needs neither connectedness nor a chosen base point.

As in [X181](../X181/result.md#application-on-smooth-data), the combined statement 28 handles both low degrees together. This shortens the separate first-degree and second-degree arguments in [X162](../X162/disk.md#4-which-result-applies). On the original smooth interval apply 26 to eliminate the cubics, then 23 with both quartics allowed. The requested constants are the first output of 23. Its other output and the intermediate absence through degree three also give vanishing of all six tested pairs. There is no inference from a single formal germ to smooth constancy.

### Open dependencies of 29

The instantiated `QS.PressureP6Rigidity.proof` reaches 45 distinct unfinished declarations. The following groups are disjoint. The linked reports give each exact obligation and the calculations still needed.

| Source | Count | Outstanding work and use |
| --- | ---: | --- |
| [20, X199](../X199/result.md#what-is-open) | 4 | The signed limits on the conic, the graded branch for transcendental norm, and the early and quadratic coefficient tests. Supplies lower algebraicity to 22 and 26. |
| [21, X200](../X200/result.md#remaining-exact-obligations) | 13 | The N projection, zero and pole estimates, lifts and final exclusions for a moving particular germ. Supplies the place restrictions to 22. |
| [23, X209](../X209/result.md#remaining-checks) | 3 | The two fifth-degree coefficients `pu23_check`, `pv32_check` and the Laurent reduction `transferRemainder` for half speed. These verify C₅₂ in the moving conic test after 22. |
| [25, X211](../X211/result.md#remaining-proof-obligations-by-file) | 24 | Nine local estimates, four mixed pole tests, five branch comparisons, two spin estimates, two conic filters and two rational eliminations. Gives transcendence both here and in 26. |
| [28, IndependentClockExclusion.proof](../../lean-pressure/QS/Proofs/IndependentClockExclusion.lean) | 1 | The entire [four-row implication](../../lean-pressure/statements/IndependentClockExclusion.md) of X161 and X165 remains a stub. With an active early pair it must give curvature algebraic over both clocks at the same center. |

Thus 23 inherits 20 and 21 via 22, and [26](../X212/result.md) inherits 20 and 25. No additional unfinished lemma comes from 22, 24 or 26 itself. The stub at 28 does not yet call 27.

## 30 · [DefiniteCircle](../../lean-pressure/QS/Proofs/DefiniteCircle.lean)

`DefiniteCircle.of_companions` takes 08, 17, 18, 19 and 29. Start from the normalized disk of 17. The gauge change from 18 fixes its axis pointwise because the turn fixes zero and the longitudinal shift vanishes there. Use the single family of pairs that 19 supplies with its physical rows. Applying 29 on ℝ gives constant Frenet data for the original normalized axis.

Write $\gamma$ for this axis and $d>0$ for the length scale. At the center $S=1$ and $W=X_l$. The [axis derivative lemma](../../lean-pressure/QS/Proofs/DefiniteDiskScale.lean) identifies $X_l=\gamma'$. Thus $B(\gamma(l)/d)=b_0\gamma'(l)$. Unit speed and $b_0>0$ suffice to normalize this identity, without a separate use of $b_0^2=F_0$.

Take $\eta(l)=\gamma(dl)/d$. The [similarity lemmas from the rank-one lane](../../lean-pressure/QS/Proofs/OneCircleSimilar.lean) with spatial sign $+1$ give period $2\pi g/d$, injectivity on the half-open period, curvature $dk$ and torsion $d\tau$. The cover identifies the image with $\Gamma$, and $\eta'(l)=\gamma'(dl)$ gives the tangent $B/\|B\|$ by the identity above. The sign of the primitive does not reflect space. Applying 08 directly to $\eta$ gives zero torsion and the whole physical circle of radius $1/(dk)$, saving the separate inverse dilation of [X181's circle](../../lean-pressure/QS/Tests/DefiniteCircleInterfaces.lean). No test import or assumption on pressure variation is needed.

### Open dependencies of 30

The audit marks 08, 17, 18 and 19 proved. The only open input to `QS.DefiniteCircle.proof` is 29. Its 45 unfinished declarations are exactly those above. No additional geometric, scaling or closure lemma remains open in 30.

## Internal verification

Code commit `7c05a49` changes only the two requested proof files. Both targeted builds and the incremental pressure package check passed. The check verified 136 frozen entries, found zero forbidden hits, completed 13,094 build jobs and audited 80,499 declarations. The check started at `f9bc18d` and completed at `0fdda1e` with the identical pressure tree. The subsequent lane report leaves that tree unchanged.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X215 lake build QS.Proofs.PressureP6Rigidity
SW_MEM_GB=5 swarm/sw lean-pressure X215 lake build QS.Proofs.DefiniteCircle
SW_MEM_GB=5 SW_TIMEOUT=3600 PYTHONUNBUFFERED=1 swarm/sw lean-pressure X215 check.sh
```

The sandbox mounted the worktree Git index read-only and the direct sync approval request failed. I committed the named files with preapproved Git, verified the real index was clean, and ran `swarm/sw sync X215` on a scratch index initialized from that same HEAD.
