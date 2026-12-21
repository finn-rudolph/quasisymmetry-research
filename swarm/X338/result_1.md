# X338 · Retirement of the previous pressure argument

**No mathematical GAP.** No new open lemma or change proposed to a frozen statement.
There was one integration error in the starting tree. X327 removed
`RowLift.eval_const`, used twice by the later full-speed certificates. At
ORCH's request I restored the one-line proof privately in
[`FullSpeedTestChain`](../../lean-pressure/QS/Proofs/FullSpeedTestChain.lean).
The module builds and both `no_zero` lemmas and `regular_tests_excluded`
use only the three standard axioms.

## Statement outcomes

The following proofs are inherited. Final validation of the whole package
belongs to ORCH's clean job **33987179** on `022611c`. ORCH confirmed the
import and reachability checks and superseded the separate cached run
[at 17:47](INBOX.md). The job measures the two top targets from an empty
project cache and then runs `check.sh`. No pass or timing claimed here.
The [naming correction](../../lean-pressure/DEPENDENCIES.md) in `560a72a`
changes only Markdown. The Lean tree is identical to the submitted one.

| Statement | Outcome |
|---|---|
| `QS.Rigidity`, `QS.Rigidity_witness` | Both proofs retained. Sole top theorem and its witness. |
| 20, 21, 22 | All three proofs retained. English witnesses retained, only their Lean witnesses retired. |
| 29′ and its witness | Both proofs retained, with P5 and Π on common data. |
| 30 | Proof retained. Its interface example now applies 29′ to `⟨h6.1, h6.pi⟩` on the one family of pairs from 19. |
| 41 and its varying and resonant witnesses | All three proofs retained. |
| 23, 25, 26, 29, 43 with their witnesses, and 44 | Retired as authorized. The [register](../../lean-pressure/STATEMENTS.md#retired-statements) records the last proof revision and replacements. |

Every one of the 132 surviving statement modules has its proof module.
No surviving frozen source changed. The [guide](../../lean-pressure/README.md#checking-the-top-theorem)
counts 4,318 project modules for the proof, 24 for the witness and 4,332
for their union. Counts include the roots and exclude Mathlib and `QS.lean`.

## What changed

* **Retirement `71184db`**, relative to `431c975d402e` after merging `int-RX`.
  Removed 207 module names and added one by moving the CK wave example
  unchanged into Tests. Net 4,852 → 4,646. Initially 203 non-test modules
  lay outside the retained proof closures. B6 still imported the statement
  of 43. `ForceFreeProfileOn` already lives in `Defs.Equilibrium`.
  Removed the angular specializations and imports of 41 and 43 from
  `ProfileForceFreeAssembly`. The top proof uses `of_charts` unchanged.
  The force-free example serves B5, and its leaf construction also
  serves the witness of 30.
* **Previously unreached files.** I checked the 43 files outside the original
  proof closures against tests, generators and certificate imports.
  `AngularDetSecond` serves the live negative test. The CK example tests a
  live library. The ten AngularEight library files, four tables, generator
  and two negative tests served only the isolated M197 benchmark.
  The other 19 proof and seven library files had no retained consumers.
  They include alternate drift, meridian, rank, join and signed-place
  calculations, disk and closure helpers, flow lemmas and specializations.
  Retired those, the two obsolete pressure interfaces and only the obsolete
  cases in the mixed interfaces. All 37 retained tests and 132 proof roots
  together reach the whole package.
* **Texts.** Moved the example and controls into 26′ and 29′, spelled out
  P6 ⇒ Π for 30, and placed the force-free example in B5. Updated the
  guide, dependencies, calculations and register. Historical comments in
  frozen Lean sources remain, including the reference to the old English
  file of 43 in `Defs.Equilibrium`.
* **Generators.** Deleted twelve scripts. Kept the four fixed-curvature
  stages of `quartic_release.py` for 23K, eight tables and one application.
  Updated two clock row comments at source. Replay exposed stale hashes
  after X327, so I refreshed eleven pressure table headers and their rows
  before the cutoff. The coefficients did not change. The shared checker,
  planted cases, generic interface script and M213/M220 certificates had
  no cases exclusive to retired modules. The historical row-lift measurement
  resolves against its prescribed `ac420cd`.
* **Jacobian cutoff `5a767e6`.** Applied X328's patch. The correction takes
  degree `m - 1` and `max 1 (m - 1)` keeps the cutoff positive for `InsOk.mono`.
  Regenerated the eight headers carrying the shape hash and updated their
  register digests. Only that hash changed in each table. The Python
  calculation still uses the wider cutoff and reproduces the same data.
* **Integration fix `022611c`.** The private lemma avoids changing the
  widely imported `RowLiftSound`.

## Checks and rebuilds

[audit.txt](audit.txt) gives the changed modules and their individual
reverse import counts. [rebuild.txt](rebuild.txt) lists the full union,
with flags for retirement, cutoff and integration fix in that order.
Counts include changed modules and predict invalidation by imports.

| Stage | Changed or moved | Reverse closure | Additional | Cumulative |
|---|---:|---:|---:|---:|
| Retirement | 32 | 2,196 | 2,196 | 2,196 |
| Cutoff | 9 | 2,045 | 139 | 2,335 |
| Integration fix | 1 | 7 | 1 | 2,336 |

* [Static audit](audit.py) passed steps 1 and 2, including all 396
  register hashes, embedded source digests and 4,647 files scanned.
  All imports resolve and the graph is acyclic.
* [Local commands and results](checks.txt) cover the light Lake builds,
  nine axiom probes, interface tests, release check and Markdown links.
  Five files with comment edits only were left for the cluster because
  of memory or expensive prerequisites. I compared their non-comment
  lines, retaining indentation and strings, with `431c975d402e`.
  They are `ClockSylvesterApplication`, `ClockQuadraticExample`,
  `ClockDiskInput`, `ClockDiskInputCharts` and `QuarticExampleHelix`.
* [Replay driver](replay.py) works in scratch, starting with no Data files
  or generated `ConicFifthValues`. The first trial exposed the stale
  hashes. A further trial showed that projected conversions must precede
  pivots. Both [completed runs](replay.txt) matched all 235 outputs from 48
  generators byte for byte, including all 202 data modules.

## Simplifications left for later

Both `EarlyPairConic` and `CubicPairConic` discard the last equality from
`reduce_at`. Keep `u.lvl = 3` and use it in `conics5`. For `Slow`, `NoEarly`
and absence of 31 exhaust the allowed slots at that level. This could
remove the level-four detour and its slow-case dependencies, subject to
the other uses in [X334's review](../X334/REVIEW.md). Leave the frozen
active-clock statement general. As [X337 observed](../X337/REVIEW.md),
`PressureP5Early.rowsAt` and `P5.taylorRowsThrough` could also share a small
lemma without importing the full Taylor argument.
