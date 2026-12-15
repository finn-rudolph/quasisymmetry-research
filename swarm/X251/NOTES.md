STATUS 14:33 | now: ORCH please run X251/section at cddfb51 | since last: full proof modulo one kernel reduction, small checks pass | next: inspect cluster output

* X239's e507cf0 target imported unchanged. Read handoffs 5d77d13 and
  0b1aac0, X250's update 88c01ef, X153 directions and X213 review.
* Internal exact check, command `swarm/sw run X251 swarm/X251/pilot.py`,
  transcript [pilot.txt](pilot.txt). From X153's compact chart recover
  twice the field, twice Q3. At order one, restricting before differentiating
  needs a nonzero 46-term correction. Weight 6 quartic block upper triangular
  with 11 diagonal entries 8. Direct 2571 by 2152 matrix over each prime
  (delete exactly X239's rest columns) has full column rank. This supports
  the new cut directly. No geometric assumptions used. It is enough to
  certify a spanning set mod 31 and transfer the rank bound to the rationals.
  No modular ideal membership is being lifted.

* `ShellCutJets.sectionJet_gives` (namespace `QS.IndependentClock.Shell.CutTest`,
  theorem `sectionJet_gives`) computes the actual jets using a derivation
  on the six-variable free polynomial algebra and then specializes to the cut.
  The first and third checked outputs have 62 and 161 nonzero terms, as in
  the pilot. The symbolic theorem has just the three standard axioms.
* `ShellCutLift.lift_span` uses Nakayama to lift a modular spanning test.
  For M the finitely generated integral span of columns and W the rational
  subspace desired, show M ≤ W + 31 M. Some integer congruent to one mod 31
  then sends M into W, giving the rational assertion.
* Direct approach first as requested. Compute rows in Lean from the formulas
  and use the right-to-left Gaussian test, with no external coefficient data.
  `ShellCutWords` proves the carry and mod-31 lemmas for rows with 25-bit slots.
  Summing five bit slices per pivot preserves residues with enough headroom
  for every other row to be updated without reduction. Following X250's
  88c01ef suggestion would instead require a Gröbbner-style proof of all
  intermediate leading terms. No need for that unless the direct check fails.
  Plan a cluster request for the full-size kernel test when ready.
* Sandbox note: git index read-only, individual authorized git add/commit
  actions work. Commit named files first, then run `swarm/sw sync X251`.
  It reports index.lock read-only on the redundant add. Check git status.

* `cddfb51` has the complete proposed proof in source, including the single
  large `decide +kernel` in `ShellCutCheck.verified`. The request is
  [section](cluster/README.md). No generator or data files are needed.
  The prefix of the namespace for all new auxiliary results is
  `QS.IndependentClock.Shell.CutTest`. All symbolic results through
  `ShellCutMatrix.spans` have only the three standard axioms or fewer.
  `swarm/sw lean-pressure X251 lake lean ../swarm/X251/CutTest.lean` passed
  the 11-column test (negative control missing one row), order 1 and 3
  jet checks, the highest 100 weight-15 columns using the actual matrix,
  and the indicated axiom checks. With `CutTest.verified` temporarily
  admitted, the rest of `ShellDirectionCut` including the target passed
  and had the expected dependency on that one named lemma. Await the
  cluster run on the actual source before claiming completion.
