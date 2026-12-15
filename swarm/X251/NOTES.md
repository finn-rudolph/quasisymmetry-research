STATUS 14:35 | now: PAUSED for X251/section, ORCH please submit cddfb51 | since last: mixed-jet control passed at 100ba2d | next: check large build and axioms, see RESUME HERE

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

## RESUME HERE

No local processes outstanding. The cluster request was registered by
`swarm/sw ask X251 section ...` in the **X251 branch** at `59120de`.
At 14:35 it had no job ID in either worktree. See the exact commands in
[cluster/README.md](cluster/README.md). The sole untested step is
`QS.IndependentClock.Shell.CutTest.verified` in `QS.Lib.ShellCutCheck`
at `cddfb51`. This check computes all jets, tests their support and length
and checks the rank of the augmented matrix. No need to generate data
or seek a separate data-register row. Do not run the full kernel check
within the local 5 GB cap.

* Inspect the returned log and job record in the main checkout or with
  `git show refs/heads/swarm:rounds/R24/JOBS.md`. A successful build and
  only standard axioms for `Direction.cut_span` finish the assignment.
  Record the revision, job, timings, checked roots and controls in
  `result.md`, commit, sync. No GAP or frozen statement change identified.
  Refer the new packed elimination argument to a fresh reviewer.
* If the build passes but the axiom file is unavailable on the isolated
  cluster checkout, print the axioms there using [Axioms.lean](Axioms.lean)
  on the same cached build. `CutTest` names are behind a private import,
  hence the second explicit import in that file.
* If resources fail, preserve the log and inform ORCH before restructuring.
  A heartbeat increase or a higher memory request on the cluster may be
  enough. In case of stack trouble, get separate checks of `inputOK`
  for n = 0,…,9 to distinguish the jet expansions from the matrix test.
  If `check` evaluates to false, check those inputs and compare counts
  with pilot.txt, then inspect the first failing pivot. The pilot tested
  the same rank after deleting the eight columns. The kernel test leaves
  them in and appends their unit rows. For an unchanged matrix these
  are equivalent. The leading terms route from X250 is a fallback only.
* Local checks on the actual submitted mathematical inputs:
  `SW_MEM_GB=5 swarm/sw lean-pressure X251 lake lean ../swarm/X251/CutTest.lean`
  passed again after adding the 56-column mixed first three jets and a
  second rank-deficient control at `100ba2d`. The live Lean sources did
  not change after `cddfb51`. `git diff 37a552a..HEAD --check` clean.
* Only branch X251 is writable. The approved individual git add/commit
  commands can update the shared worktree index. The sync wrapper cannot
  change that index inside the sandbox. Commit named files first, run
  `swarm/sw sync X251`, check clean status. Per AGENTS.md an orchestrator
  restarting should follow swarm/ORCH/WORKING_MEM.md, repository rules and
  both complete Lean guides, including the user's pressure decisions.
