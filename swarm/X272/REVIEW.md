# X272 proof review · The center in 13 and the secondary sites in 20

**ACCEPTED** at `d08bbc6bd1ae63be259675ef323918bed7311f2c` for
[`Path.fast_center`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L113)
and at `ecbb00962bb97894a8ed15c547e21f3eba0076b5` for X286's
`Path.middle_series` and `Path.right_coefficients`. All three original
signatures are intact. No new or inherited admission in these proofs,
mathematical GAP, frozen edit or proposed statement change. The two
right-site applications use different hypotheses on N. Keep both.

## The center

I compared [X226 §5](../X226/REVIEW.md#5-pathfast_center),
[X153 S](../X153/boundary.md), [the V transfer](../X157/algebraic.md#compact-charts-and-the-scope-of-the-transfer)
and [X158 §3](../X158/algebraicity.md#3-the-last-surface) with the
interfaces from [Axis](../../lean-pressure/QS/Proofs/TransverseAlgAxis.lean#L90)
to [Center](../../lean-pressure/QS/Proofs/TransverseAlgProjection.lean#L93).

* [`axis`](../../lean-pressure/QS/Proofs/TransverseCenterAxis.lean#L89)
  uses the endpoint at ℓ = 0. Evaluation fixes both complex constants
  ±i since it fixes J. Either choice of sign gives
  $(x,t,a,b,s,Y,c,ℓ)=(0,1,0,2,-4,0,0,0)$. The orbit bound and
  differential closure give the dimension bound in `Signed.two`.
  The separate `hg` in the original signature is unnecessary here.
* The corrected Q, C and M rows give the [section](../../lean-pressure/QS/Proofs/TransverseCenterSectionRows.lean)
  and [shared flow](../../lean-pressure/QS/Proofs/TransverseCenterBridge.lean).
  They use $d=2-e$ and $16h_p=13d^2-53d+58-48H_{22}$.
  The chart polynomial multiplied by four maps to $3M$. On a mixed
  moving branch, applying the section to $cW$ kills the scalar multiplier
  of $x^3Y^2(1-t^2)$, hence W in the original field. There is no
  division by c, the multiplier or a possibly zero profile.
* [`Signed.source_zero`](../../lean-pressure/QS/Proofs/TransverseCenterResidual.lean)
  applies X280's seventh-weight comparison to the actual V equation
  with both signed jets through index six. X276's `n_exact` identifies
  this source with $3N/4$, so **N vanishes identically in 13**.
  The [star application](../../lean-pressure/QS/Proofs/TransverseCenterProducts.lean)
  passes its Euler law, the M law and the guarded pole consequence to
  X271's `Input.tests`. The slots are $(x_2,Y_2,s_2,t_4,a_4)$.
  I used the acceptance at `783d0ee:swarm/X271/REVIEW.md` and matched
  the QS sources under `AlgStarTests` to `fb229e0`.
* [`Chart.select`](../../lean-pressure/QS/Proofs/TransverseCenterStar.lean#L144)
  uses $c^2=ℓY(1-t^2)$ and $c≠0$ in the ambient domain for the two
  trace selections. The tilt case uses X281's H1 projection. The
  isolated and constant cases are excluded. The other cases give a
  landing directly or via a secondary site. The selected prime retains
  angular motion in the [graph restriction](../../lean-pressure/QS/Proofs/TransverseCenterLanding.lean#L126).
* [`normalize`](../../lean-pressure/QS/Proofs/TransverseCenterGraph.lean)
  uses $Y+4$, $8T-(4B+YT)$ and $4B+YT$ on the graph, at rates 2, 1
  and 3 under $-δ$. If the slow angular generator vanishes, the fast
  one is $8T≠0$. Otherwise the fast one contributes nothing at order
  one. [`Log.nonnil` and `specialize`](../../lean-pressure/QS/Lib/TransverseCenterEuler.lean#L266)
  preserve the selected leading coefficient under a single complex
  specialization of the finitely generated coefficient algebra.
  Multiplication by $-j$ recovers the original angle without changing
  its order. This gives $n=r=1$ or $n=r=3$ in the requested identity.
* [`Map.center`](../../lean-pressure/QS/Proofs/TransverseCenterMap.lean)
  restricts scalars to ℝ, fixes J and kills $1/p$. Every negative
  Laurent coefficient vanishes. The constants for
  $(X/p,α/p,β/p,Dβ/p^2,K/G)$ are $(0,1,0,0,-4)$.
  [`Section.stable`](../../lean-pressure/QS/Lib/TransverseCenterSection.lean)
  extends the derivative to the full domain. The factor $1-X/p$
  maps to one, so it is nonzero and the change to $-D/(p-X)$
  preserves the coefficient equation.

## Secondary sites and the certificates

I read X286's six `AlgSecondary*` modules and the consumer in
`AlgFastBranchSecondary` at `ecbb009`. Its chart takes $e=2-d$ and
$k=(13d^2-53d+58-16h_p)/48$ with the unused $c^2$ coefficient zero.
The frequency inverse and slot 19 condition come from the original
hypotheses. The mixed equation gives $4φ(W)+3M=0$.

**Middle.** Both proofs exclude the site using M. The nonzero $x_1$
and $M_3=0$ force $d=-5809/6784$, then
$t_4=-96111505x_1^4/414203904≠0$. Since $Y_0=-4$, the pole argument
applies and M vanishes. The [sixth and seventh coefficients](../../lean-pressure/QS/Proofs/TransverseCenterMiddleHigh.lean#L165)
force incompatible values of k. This justifies both eliminations of
False. The introductory comment in `AlgFastBranchSecondary` describes
the older order-three and order-four route. Update it when integrating.

**Shared right test.** At $(0,1,1,3,-6,-4)$ put $X=x_2$.
Use $y=Y_2/X$ and $v=t_6/X^3$ only for $X≠0$. For $X=0$, the rate-two
law gives $x=0$ and [the M cubic](../../lean-pressure/QS/Proofs/TransverseCenterCubic.lean#L135)
gives $Y_2^3=0$ with no N assumption.

The [solver](../../lean-pressure/QS/Proofs/TransverseCenterSolver.lean)
proposes a jet. Its integer divisions need no exactness assumption.
[`direct`](../../lean-pressure/QS/Proofs/TransverseCenterRightDirect.lean)
checks all six velocities at **every index 0 through 12**, the three
anchors, $M_2=0$ and the four outputs. The lookup rewrite preserves the
whole value including validity flags. [`candidate`](../../lean-pressure/QS/Proofs/TransverseCenterRightCompare.lean)
undoes $6720^i$ and [`Model.agree`](../../lean-pressure/QS/Proofs/TransverseCenterRightVariation.lean)
identifies every slot through twelve with the actual series. At index two the M
variation fixes the remaining b difference with factor $-768$.
At six the prescribed angular slot resolves the resonance.

Write m and n for the M and N rates. Here $m_0=10$ and $n_0=8$.
Below ten M vanishes and $M_{11}=0$ by oddness, so
$2M_{12}=m_2M_{10}$. Thus the last tested combination
$N_{12}-8M_{12}+4m_2M_{10}$ reads $N_{12}$ without setting $M_{10}=0$.
For $R_3$ through $R_6$ in `TransverseCenterSolver`, this yields
$$
M_6=4X^3R_3,\quad 3N_8=32X^4R_4,\quad
3N_{10}=4X^5R_5,\quad 360N_{12}=X^6R_6.
$$

* **13** uses [`Signed.right_tests`](../../lean-pressure/QS/Proofs/TransverseCenterRightInput.lean)
  with $M_6=N_8=N_{10}=N_{12}=0$. All four rows vanish.
  [`Projected.impossible`](../../lean-pressure/QS/Proofs/TransverseCenterResultant.lean)
  uses determinants of degrees 9 and 10.
* **20** uses `Transport` and `Reads.formula` through the common model,
  without assuming `Right.Tests`. The guard $1+χ(t)≠0$ holds at $t=1$.
  The differentiated equation leaves **$N_8$ free** at this site
  (the star has resonance 10). Odd rate coefficients at 1 and 3 vanish.
  This gives $2N_{10}=n_2N_8$ and $4N_{12}=n_2N_{10}+n_4N_8$.
  With the checked rates $s_2=2n_2/X$ and $s_4=24n_4/X^2$,
  the equations are $R_3=0$, $R_5=2s_2R_4$ and
  $R_6=60s_2R_5+40s_4R_4$. The extra pressure combination
  $2M_{12}+(X-m_2)M_{10}$ equals $XM_{10}$. The check multiplies
  this by $7200/X^6$. The proof invokes `side_pole` to force M to
  vanish only in the $v≠0$ case. With $y-2$ as variable,
  `Relations.impossible` pairs the degree-12 determinant with the
  degree-7 constant term when $v=0$ or the degree-13 determinant
  otherwise. Neither proof divides by a slope. At $y=29/16$ the cubic
  is $6159/1024≠0$, justifying removal of the pivot in both.

**Exact cross-check.** In memory under `swarm/sw run X272` I used
[X153's signed field](../X153/end2.py) and [coefficient extraction](../X153/unstable.py)
with the W term removed from the polynomial, keeping the Euler law
separate. I solved the six field equations over rational polynomials
by matrix pivots at indices 1–12, imposing the anchors and $M_2=0$.
I compared with the Lean formulas at both revisions using scales
$16R_0,480N_0$. All four right outputs, both speeds and the extra
pressure row matched with symbolic X, y, v, d and h. I also recovered
$816Y_2^3$ for the scaled zero-tilt cubic and the middle constraints
through seven. Substituting the cubic and eliminating v reproduced
both pairs of determinants up to constants and the indicated pivot
powers. Multiplying back the three stored Bézout identities gave one.
No new generated data are required.

## Verification and integration

The pressure trees match `dcdac29` for X272 and `6480b3f` for X286.
I ran these small locked checks on X272.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=4 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X272 lake build --no-build QS.Proofs.TransverseCenterProducts QS.Proofs.TransverseCenterPressure QS.Proofs.TransverseInvPath QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseKernelRigidity
LEAN_NUM_THREADS=1 SW_MEM_GB=4 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X272 lake lean scratch/X272Results.lean
```

Lake reported all targets current (9,411 jobs). All 44 axiom outputs
matched [the transcript](axioms.txt). The 30 center queries and
`constantInvariants` use only standard axioms. The other 13 queries
include `sorryAx`. On this checkout the moving proof of 13 still needs
`Fast.Projective.curves`, `Path.no_other`, `Path.iso_limit` and
`Path.fast_grading`. None is needed by `fast_center`.

For X286 I reviewed ORCH's final five-target build and all 13 queries
in `4f1a587:rounds/R24/cluster_out/X286_secondary/local_6480b3f.txt`
against the sources. The two assigned proofs and `Path.second` use
only standard axioms. This is the unconditional run. The conditional
scratch checks and cancelled cluster job do not establish that result.
I did not rebuild X286. The following evidence lines refer to the
scoped checks.

Lean: QS.RankTransverse.V.Path.fast_center, commit d08bbc6bd1ae63be259675ef323918bed7311f2c, check passed

Lean: QS.ParticularAlg.Fast.Branch.Signed.Path.middle_series, commit ecbb00962bb97894a8ed15c547e21f3eba0076b5, check passed

Lean: QS.ParticularAlg.Fast.Branch.Signed.Path.right_coefficients, commit ecbb00962bb97894a8ed15c547e21f3eba0076b5, check passed

**Integration advice**

1. Keep X272's final `TransverseCenter*` files, including the removal
   of the five obsolete axis modules in `dcdac29`. X286's old copies
   still admit `Signed.residual_identity` and `Signed.star_tests`.
   X272 replaces those with `n_exact` and `Input.tests`. Keep X286's
   six `AlgSecondary*` files and secondary consumer. The solver,
   variation, model, input, comparison and `MiddleHigh` sources match.
2. I checked the pinned logs under `4f1a587:rounds/R24/cluster_out`.
   Job 33359854 used `9f19ad1` for X286's original `direct`. Keep
   **33426199** at `4cf858b` with the same statement and the accepted
   lookup method. It uses only `propext` and `Quot.sound`. Compared
   with 33419885 at `c357c55` on the same grouped inputs, build wall
   time fell from 1987.30 to 251.10 s, user/system CPU from
   1793.61/50.19 to 196.88/6.95 s, and largest process RSS from
   219,303,472 to 6,355,696 KiB. Separate batch peaks were
   225,925,700 and 10,388,368 KiB with reservations of 384 and 240 GiB.
3. **Check cache freshness before building locally.** X286's
   `AlgSecondaryDirect` at `7181fbe` passed in 33360212 with only
   `propext` (24,940,180 KiB largest process, 32,887,272 KiB batch,
   512 GiB reserved). Its QS imports match `ecbb009` but predate
   X262's grouping. With the grouped inputs used by X272 and X271,
   14 paths retire, six appear and 23 other imported files change.
   Probe with `lake build --no-build QS.Proofs.AlgSecondaryDirect`
   through the locked wrapper. If stale, refresh this target on the
   cluster before the combined local check. Reuse 33426199 and X271's
   accepted 33419023 with matching inputs.
4. Read-only three-way merges over `85cc2ac` into X307 at `78a5d06`
   preserved the four neighboring proofs for 13, the new center proof,
   X286's two proofs, X281's `TiltCurve.quadratic` and X271's products
   from `fb229e0`. I checked `TransverseInvPath`, `AlgFastBranchSecondary`
   and `AlgFastBranchStarTests` this way. The projected imports for
   `TransverseKernelRigidity` and `ParticularAlgebraicity` showed no
   remaining named admissions. This was a source check. ORCH still
   needs to build the combined applications, recheck their axioms and
   audit the combined revision before merge. In the calculation index
   distinguish the star resonance at 10 from the right resonance at 8
   and link the common solver and both applications. No package audit,
   large build or comparator was run here.

For handoff retain [AGENTS.md](../../AGENTS.md), the orchestrator's
[restart instructions and user decisions](../ORCH/WORKING_MEM.md),
repository rules, full [Lean guide](../../lean/README.md) and current
[pressure guide](../../lean-pressure/README.md) on `swarm`. Keep the
shared local 10 GB ceiling. There is no file size threshold. Roughly
256 GB on the cluster prompts a quick assessment only. X271 at 364 GB
is accepted. Prefer simple verified proofs and easy speedups. Report
substantially larger peaks without an easy fix to ORCH with measurements
and choices before extensive optimization. Separate reservations,
batch peaks and individual processes.
