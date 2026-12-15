# X251 · Weighted section for 13, 20 and 27

**Proved** [`QS.IndependentClock.Shell.Direction.cut_span`](../../lean-pressure/QS/Lib/ShellDirectionCut.lean)
at `cddfb513481b02e80b557abcde4ad96ab7bf0a5a`. The direct kernel check
passed. There are no new or inherited open lemmas in this theorem, no GAP
and no proposed frozen changes. X239's definitions and signature at
`e507cf0` are unchanged.

## Argument and scope

[SectionJet](../../lean-pressure/QS/Lib/ShellCutJets.lean) realizes
`Lie.next` by a derivation on free integer polynomials. Compute the quartic
and nine derivatives with the doubled field **before** setting $b=x+v$.
X250's cut keeps $s$ of weight two, replacing the square substitution and
linear section in [X153](../X153/directions.md). No coordinate is inverted.

[The matrix](../../lean-pressure/QS/Lib/ShellCutMatrix.lean) uses all 2571
complementary monomial multiples and eight unit rows for the terms of
`rest`. [`CutTest.verified`](../../lean-pressure/QS/Lib/ShellCutCheck.lean)
checks the inputs and rank 2160 modulo 31 in one kernel reduction.
Lean computes the entries from the formulas. No generated tables, separate
quartic elimination or intermediate Gröbner bases are needed.

For review, [`row_spec`](../../lean-pressure/QS/Lib/ShellCutRows.lean)
identifies each equation and [`fullRank_sound`](../../lean-pressure/QS/Lib/ShellCutRank.lean)
proves elimination over any additive group killed by 31. Each pivot inverse
is checked. [`shrink_spec`](../../lean-pressure/QS/Lib/ShellCutWords.lean)
justifies summing five 5-bit pieces in each 25-bit slot since $32=1$ modulo
31. The bounds exclude carries. These packed operations merit fresh review.

Let $M$ be the integral span of the 2160 monomials and $W$ the rational sum
of the jet ideal and remainder space. The column images in the quotient by
$W+31M$ are killed by 31 and satisfy every row, so they vanish.
[`lift_span`](../../lean-pressure/QS/Lib/ShellCutLift.lean) applies Nakayama's
determinant trick to $M\subseteq W+31M$. An integer congruent to one modulo
31 sends $M$ into $W$, giving $M\subseteq W$ over the rationals. This
transfer works for arbitrary finitely generated integral spans.

This supplies the finite hypothesis of X239's `Direction.classify` at
`0080f24`. The [X250 review](../X250/REVIEW.md) §1 at `61b343a` concerns
the dichotomy with one weight-one slot normalized to one. For 13 the
normalization is in the Laurent field before specialization. Chart, motion,
stationary and other local exclusions in applications remain separate.

## Evidence

* [Pilot](pilot.py) and [transcript](pilot.txt), run by
  `swarm/sw run X251 swarm/X251/pilot.py`. X153's compact chart matches
  the doubled field and quartic. The order-one chain rule correction has
  46 terms. At weight six the 11-column block is triangular with diagonal
  8. Deleting the exact eight remainder columns gives rank 2152 modulo
  both 65521 and 31. The X250 referee separately found rank 2152 modulo 1009.
* [Local Lean controls](CutTest.lean) through `100ba2d` passed with
  `SW_MEM_GB=5 swarm/sw lean-pressure X251 lake lean ../swarm/X251/CutTest.lean`.
  They cover the 11 pivots, jet supports 62 and 161 at orders one and
  three, the highest 100 columns, a 56-column mixed block and two
  rank-deficient controls.
* Cluster job **33141005** completed with exit 0, no restarts, in 22 min
  2 s. The [stripped log](../../rounds/R24/cluster_out/X251_section/section_33141005.txt)
  at `fbd1c07` matches the returned copy. Lean 4.36.0 used project cache
  33126660. From `lean-pressure` the driver at `7bf585012` ran

  ```sh
  export LEAN_NUM_THREADS=1
  lake build QS.Lib.ShellDirectionCut QS.Lib.ShellCutCheck
  lake lean scratch/TargetAxioms.lean
  ```

  The build took 1247.50 s wall, 873.13 s user and 47.11 s system.
  Largest process RSS was 70,619,292 KiB and batch peak was 79,235,128 KiB.
  The generated axiom file checked the same five roots as [Axioms.lean](Axioms.lean).
  Under `QS.IndependentClock.Shell`, `CutTest.verified` uses only `propext`.
  `CutTest.sectionJet_gives`, `CutTest.fullRank_sound`, `CutTest.spans` and
  `Direction.cut_span` each use only `propext`, `Classical.choice` and
  `Quot.sound`. The two replayed unused-variable warnings are in
  `PressureInputPilot`.

ORCH retains the matching build artifacts and the main JOBS register
including the outcome. No package audit or comparator was run in this lane.
