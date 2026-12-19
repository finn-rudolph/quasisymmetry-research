# X262 · Pressure input tables

**Complete.** Job 33300010 passed on `7d028565e76e58167e1f817fc90fe2a994ab2f05`.
Commit `31eb6b4` then removed the fourteen superseded draft modules. Those
deletions are the entire pressure diff from the tested revision. No frozen
source changed. I found no mathematical GAP, new or inherited `sorry` in
the checked roots, or reason to change a frozen statement.

## Proof status

All names below have prefix `QS.`. The regrouping preserves the existing
proofs and their mathematical inputs. No new companion statement was assigned.

| Statement | Status |
|---|---|
| `PressureQuartic.c43_of_keys`, `PressureQuartic.c43_identified_keys` | Proved by the keyed checks and their soundness lemmas. |
| `PressureInput.c43_input` | Proved. In the pilot regime the value of `jet_C43_0` is `360 * Pressure.C d 4 3 l` on the given set. |
| `PressureInput.inputIdentification` | Proved using Q₂, C₃₂, Q₃ and C₄₃. |
| `PressureInput.physical_reduced_identified` | Proved with the input identification discharged. |
| `PressurePlace.Quartic.c43_identity` | Proved for the unrestricted row using the same tables and the projection differences. |
| `RowLift.row_C_model`, `RowLift.row_M_model`, `RowLift.row_N_model` | All proved on the installed Laurent route. |
| `ClockCurve.Curve.four_rows`, `ClockExclusion.Data.four_rows` | Both proved. |
| `PressureQuartic.M213Replay.c43_identified` | Proved again in the separate whole-table replay. |

The [targeted commands](cluster/README.md) covered four consumer modules,
six controls and all eleven `cert/M213` and `cert/M220` entry points. The
[job log on swarm](../../rounds/R24/cluster_out/X262_inputs/inputs_33300010.txt)
was committed at `85e37ff`. All 32 axiom reports (23 distinct declarations)
used subsets of `propext`, `Classical.choice` and `Quot.sound`. The job took
33 min 14 s. [Checks and axiom lists](checks.txt) include the replay lemmas.
These are internal targeted checks. No package check, comparator or repeat
Lean build was run after retirement.

## Grouping and reuse

The mathematical route is unchanged. For the calculation index I suggest
the following summary.

> For `F = beforeFree d 4 (shape d 3)`, `PressureQuartic.five_C43` reduces
> the last pivot to two entries before the free correction. The checked
> jet is `72 ([u v³] Pv(F) − 4 [v⁴] Pu(F)) = 360 C₄₃`.
> `PressureInput.c43_input` uses `PressureQuartic.c43_identified_keys` in
> [PressureQuarticKeyChecks](../../lean-pressure/QS/Lib/PressureQuarticKeyChecks.lean).
> [pressure_quartic_tables.py](../../lean-pressure/gen/pressure_quartic_tables.py)
> and [pressure_quartic_keys.py](../../lean-pressure/gen/pressure_quartic_keys.py)
> supply the inputs. `PlaceProjectionTables` adds differences from
> [place_projection.py](../../lean-pressure/gen/place_projection.py) for
> `PressurePlace.Quartic.c43_identity`.

| Family | Files before → after | Why each group stays together |
|---|---:|---|
| M213 | 9 → 5 | A and B are successive longitudinal and Jacobian corrections. Wv holds both required components of W(F) modulo u². S holds the dot product and density terms of both entries. E holds the resulting pair. |
| M220 | 7 → 3 | X holds the vector Xl(Y) modulo u⁴, P the twelve products for the longitudinal correction, M the three Jacobian minors. |
| M205 | 3 → 3 | The three stages give the source entries with the corrections, W at the advanced shape, then Pu and Pv there. |
| RowLift data | 14 → 14 | The common base, seven jets and the multiplier and Laurent identities for C, M and N are separate inputs. Q2, C32, Q3 and C43 label specific coefficients. |
| Optional guarded N experiment | 7 → 3 per block length | Partial products, their checks and the check of their sum are distinct. The lengths 64, 256 and 1024 determine the products. No output is installed. |
| AngularEight and PlaceProjection | 4 → 4 and 1 → 1 | The determinant, jets, full minors and leading minors have separate roles. The projection differences form one family. |

The pilot and unrestricted proofs share all 14 M213 and 18 M220 tables.
Changing only the pilot to direct evaluation would remove no tables.
[M220's matched test](../M220/result.md) also measured 445.5 s user CPU
for the four whole checks and 399.7 s for the keyed route. The whole-table
replay still needs the higher keys. The empty `puD` table is the checked
zero density contribution.

Each correction now has one scale and one ordered list. The existing
homogeneity tests use `takeWhile` and `dropWhile` at the u⁴ and u³ cutoffs
in `PressureQuarticKeyDefs`. Their concatenations reduce to the original
lists by `rfl` in `PressureQuarticKeyControls`. All eleven Key comparison
sources, the toolchain and cluster infrastructure are unchanged. The
256-term literal fragments are declarations within files. They determine
no file boundary. I found no further size partitions in the assigned scope.

## Reproduction and integration

- After retirement, `bash swarm/X262/replay.sh` regenerated the data and
  wrappers in isolation. They match byte for byte. [compare.py](compare.py)
  compared the imported lists with `4adc7b5`. All 32 scales and ordered
  lists match across 105 entries and 131,641 terms. A has scale 144 and
  B has scale 288. RowLift data, rates and M205 data differ from the base
  only in generator or input hashes.
- The same run reproduced the optional experiment's declarations in order.
  The earlier `bash swarm/X262/replay.sh --lean-blocks` checked all 707
  partial products and three sums in isolation. Each depended only on
  `propext`. The regular Laurent route stays installed.
- The ten build targets and eleven replays import none of the retired
  modules. The transitive QS import counts excluding the root fell from
  115 to 107 for `PressureInputIdentification` and from 127 to 119 for
  `PlaceProjectionQuartic`. Only the grouped quartic data paths changed
  in those import sets.
- **ORCH** owns `STATEMENTS.md` and `CALCULATIONS.md`. [REGISTER.md](REGISTER.md)
  contains 25 verified draft rows with generator commands and hashes, plus
  the fourteen retired paths. Six paths are new, E and M remain, and
  seventeen rows change only in hash. Keep the main branch's `rounds/R24/JOBS.md`
  at integration. The lane copy has the earlier request from `a5ef5af`.
