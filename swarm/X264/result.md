# X264 · Witnesses for 23

## PAUSED at ORCH's request, 16:04 EST

[The proof](../../lean-pressure/QS/Proofs/QuarticRigidity_witness.lean) assembles
both clauses of the frozen `QS.QuarticRigidity_witness`. **Verification
pending for 23(b) and the combined theorem.** Clause 23(a) is proved and
checked. For 23(b) all source is committed and the application was tested
with the exact six-row equality as an explicit hypothesis. There are no
new named `sorry` lemmas. No inherited holes appeared in the checked roots.
The final axiom list depends on completing the direct kernel calculation
and building its consumers. ORCH is monitoring job 33308412.
The other witness proof files are unchanged. No mathematical gap and no
proposed changes to frozen statements.

## Argument and reuse

In namespace `QS.QuarticExample` the following lemmas give the witnesses.
[The audit](audit.lean) spells out the three projections for other writers.

* [`helical`](../../lean-pressure/QS/Proofs/QuarticExampleHelix.lean)
  works for 23(a), 26(a) and 29(a) including compatibility.
  At [X87's constants](../X87/helix.txt) the disk recurrence is over
  rational scalars. The one closed check `terminals` tests the entire
  terminal polynomial at each of degrees 2 through 5. `inputs_ok` connects
  its rational tables to the frozen inputs and `rep_row` reads each
  coefficient. The Riccati equation is immediate.
* [`fullSpeed`](../../lean-pressure/QS/Proofs/QuarticExampleMoving.lean)
  targets 22(a) with particular modes through degree four, negative second
  pressure coefficient and nonzero shear product. Use $j_4=1$. The
  [generator](../../lean-pressure/gen/quartic_example.py) changes the
  [X164](../X164/slope.txt) power basis from $A^2$ to $t^4$, $t=-n$,
  and inserts [X87's profile formulas](../X87/controls.py). The only new
  [data](../../lean-pressure/QS/Data/QuarticExample.lean) are the defining
  polynomial and the rational polynomials for the inputs. Lean proves
  [existence and signs](../../lean-pressure/QS/Proofs/QuarticExampleRoot.lean)
  on $[531/1000,532/1000]$ by continuity and monomial bounds. This avoids
  a reflection proof or a root count.
* [`Lower.lower`](../../lean-pressure/QS/Proofs/QuarticExampleLower.lean)
  gives the six full-speed formulas with just regularity, particular modes
  through degree three and the conic. The previous `Quartic.ConicInput`
  assumes P5, so using it to derive P5 would be circular. I adapted the
  chart and recurrence proofs with the weaker hypotheses, reusing the
  existing checked tables. [`rows`](../../lean-pressure/QS/Proofs/QuarticExampleRows.lean)
  checks the simultaneous substitution with $K,\eta$ free. The
  [checker](../../lean-pressure/QS/Lib/QuarticExampleSubstitution.lean)
  uses integer-scaled polynomials and cancels lowest powers with the
  nonzero constant term of the root polynomial. `assignment` verifies every
  slot, including the inverse, and `vanish` cancels $2160K^{10}$.
  No P6 obstruction certificates enter this proof. The shared raw module
  also defines higher rows.
* [`activate`](../../lean-pressure/QS/Proofs/QuarticExampleModes.lean)
  inserts unit cosine and sine pairs at $(4,2)$ and $(4,4)$ into any P5
  input. `activate_P5` follows from `Quartic.lower_P5` without hypotheses
  on the earlier pairs. This finishes 23(b) as in the
  [companion](../../lean-pressure/statements/QuarticRigidity.md#witnesses).
  It also applies to the P5 part of 29(b). Compatibility there is separate.
* For 22(b) the [geometry](../../lean-pressure/QS/Proofs/QuarticExampleGeometry.lean)
  includes both speeds, with `conic_Gc` giving $(a-1)^2(A^2-1)w^2$.
  `Lower.Given`, `input_ok`, `rep_pivot`, `rep_free_column`, `qsmall`,
  `csmall`, `qlarge` and `clarge` also work at $a=2$.
  After X254's reorganization, sharing the weaker row hypotheses in
  the common conic proofs could remove the duplicate links. Keep P5
  as a premise where the obstruction actually uses row vanishing.

## Verification

At `3345f3b` the local build of the five modules below and nine relevant
tests passed. The helix and its projections to 23, 26 and 29 passed.
The scratch check of `fullSpeed`, the projection to 22(a) and the joint
witness with the equality as a hypothesis passed at `61c4c1d`. These
checks of `helical`, `Lower.lower`, `root`, `activate_P5` and the conditional
proofs showed just `propext`, `Classical.choice`, `Quot.sound`. The three
rejection controls from the audit passed separately.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X264 lake build \
  QS.Proofs.QuarticExampleLower QS.Proofs.QuarticExampleGeometry \
  QS.Proofs.QuarticExampleModes QS.Proofs.QuarticExampleRoot QS.Proofs.QuarticExampleHelix \
  QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces \
  QS.Tests.PressureP6Interfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls \
  QS.Tests.PressureQuarticControls QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
swarm/sw run X264 lean-pressure/gen/quartic_example.py
swarm/sw run X264 swarm/X264/replay.py
```

The generator and the supplementary [exact replay](replay.py) reproduce
the inputs and [all 58 zero remainders](replay.txt) over $\mathbb Q[t]$.
This replay uses the same raw polynomials and is an internal check.

## On resumption

Follow [AGENTS.md](../../AGENTS.md) for the applicable role, including the
[orchestrator restart instructions](../ORCH/WORKING_MEM.md) for ORCH.
Reread the [rules](../../rules/lean/PROOF_LANE.md), full
[Lean guide](../../lean/README.md), [pressure guide](../../lean-pressure/README.md),
current decisions, [brief](BRIEF.md) and [inbox](INBOX.md).

The local 4 GB run of `lake build QS.Proofs.QuarticExampleRows` stopped
with exit 137 after 61 seconds. ORCH submitted precisely this build and
the `rows` and `inverse` axiom checks at `8061b6d` with 64 GiB and two
hours. No dependency of that module changed on this branch. Read the
returned log first. After ORCH installs the matching artifacts, let Lake
verify freshness and run the remaining targeted checks from the root.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X264 lake build QS.Proofs.QuarticRigidity_witness
cp swarm/X264/audit.lean lean-pressure/scratch/X264.lean
SW_MEM_GB=4 swarm/sw lean-pressure X264 lake lean scratch/X264.lean
```

Confirm both projections of the helix, the full-speed projection and
the axiom list of `QS.QuarticRigidity_witness.proof`. Keep the direct
check as one declaration unless a real cluster obstacle warrants a change.
