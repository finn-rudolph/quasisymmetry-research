STATUS 14:37 | now: PAUSED waiting for X262/inputs (33300010) | since last: all 710 block axioms only propext, regeneration and 25 register hashes verified, no frozen changes | next: check cluster evidence then retire 14 paths and report

Branch X262 from `4adc7b5`. On restart follow AGENTS.md, rules/lean/PROOF_LANE.md,
rules/COMMON.md, lean/README.md and lean-pressure/README.md. Pressure only.
ORCH owns STATEMENTS.md and CALCULATIONS.md. No GAP or frozen change found.

## RESUME HERE

ORCH submitted X262/inputs at the proof pin `7d028565e76e58167e1f817fc90fe2a994ab2f05`.
See [the request](cluster/README.md), INBOX and the X262 rows of the swarm branch
in rounds/R24/JOBS.md. All eleven Key sources compared by the cluster driver match
the base byte for byte. The worktree still contains the 14 superseded paths on
this testing pin. No consumer imports them. If the targeted builds and replays
pass and the axioms are standard, remove *only* those 14 paths, listed under
"Removed paths" in [REGISTER.md](REGISTER.md). Then rerun
`bash swarm/X262/replay.sh`, confirm the register and the import graph, write
result.md, commit named files and sync. If the run failed, inspect the first
failure, correct and request a cached retry before deleting the old files.
The local Git index needs named git add/commit with the approved git permission.
Run `swarm/sw sync X262` after that and confirm a clean worktree.

## Local checks and route

- [compare.py](compare.py) reconstructs the table lists from the Lean literals
  at the base and the current imports. Both original halves have equal scales
  (144, 288 respectively). The original boundaries happen to be exactly the
  cutoffs for `u⁴` and `u³`. KeyDefs provides takeWhile/dropWhile views only for
  the two homogeneity checks. The new tables and KeySound read the complete
  lists. KeyControls checks the concatenations by `rfl`. [checks.txt](checks.txt)
  records 32 identical scales and lists, 105 keys, 131641 terms including
  all higher keys needed by M213. The empty table puD still enters puD_check.
- All 14 M213 and 18 M220 tables enter the unrestricted row as base terms of
  `QS.Lib.PlaceProjectionTables` plus the X218 corrections. Dropping them in
  the pilot alone would remove no data. M220 job 33071365 also found no cost
  advantage for the four whole checks (445.5 vs 399.7 s user CPU, largest
  process 27.88 vs 4.67 GiB). No additional direct path is needed.
- Files follow distinct operations. A and B give sequential corrections. Wv
  stores the two W components read for Pv. S collects the summands of both
  entries, E the two resulting entries. X stores the three components of Xl(Y),
  P the twelve products for the longitudinal correction, M the three minors.
  M213 goes from 9 to 5, M220 from 7 to 3. M205's 3 files still describe
  beforeFree and its two source entries, W at the advanced shape, and Pu/Pv
  there. Its data and the 14 RowLift data files change only in source digests.
- AngularEightData/Jets/Minors/Lead cover the determinant, jets, full minors
  and leading minors. PlaceProjection stores a single difference family.
  RowLiftJet and Steps follow the actual labels Q2, C32, Q3, C43 and C, M, N.
  The optional b in RowLiftB is a mathematical block length. Its data, block
  checks and sum check now occupy three files per length in QS/Data, replacing
  three Data, three Chk and one Fin in QS/Lib at each of b = 64, 256, 1024.
  The 256-term CPoly fragments are declarations within files, with no control
  over file boundaries. No other size partition found in the assigned generators.
- `bash swarm/X262/replay.sh --lean-blocks` checks isolated regeneration and
  compares all guard experiment declarations with the baseline. The guarded
  build is private so the Laurent route remains installed. The full M213 and
  M220 Python --check controls passed. The baseline Lean axioms are recorded.
  The scratch area `lean-pressure/scratch/X262/` includes the import and register
  check `audit.py` and test logs. Read the updated INBOX before the next status.

## Suggested calculation index entry

`PressureInput.c43_input` uses `PressureQuartic.five_C43` to replace the last
pivot by two entries of the shape before the free correction. For `F` that
shape, the checked jet is `72 ([u v³] Pv(F) − 4 [v⁴] Pu(F)) = 360 C₄₃`.
`QS.PressureQuartic.c43_identified_keys` in `QS.Lib.PressureQuarticKeyChecks`
uses `gen/pressure_quartic_keys.py` and `gen/pressure_quartic_tables.py`.
`PlaceProjectionTables` adds the differences from `gen/place_projection.py`
and `QS.PressurePlace.Quartic.c43_identity` checks the unrestricted row.
