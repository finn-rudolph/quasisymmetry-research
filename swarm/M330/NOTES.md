STATUS 05:50 | now: self-review of the harvested files | since last: CALCULATIONS entry, replay byte-identical, c03 probe (chains c03-free; full 19π slots not), result.md | next: final checks, commit

# M330 notes

## Plan (05:27)

Harvest of M279's route-independent arithmetic into `lean-pressure/`, renamed after the plan's §3 statement names
(X325 has frozen nothing yet; INBOX has only the orchestrator's 05:20 request "clean and efficient").

| M279 module | new module | change |
|---|---|---|
| `Lib.ProjectedCheck` | `Lib.CertProducts` (namespace `QS.Products`) | unchanged content |
| `Lib.ProjectedStep` | `Lib.CertStep` (namespace `QS.Products`) | `shiftP` → `liftP` (no clash with `QS.Cert.shiftP`); unused `mono_one/two/var` dropped |
| `Data.ProjectedFullCert` | `Data.FullSpeedTestCert` | renamed |
| `Data.ProjectedHalfCert` | `Data.HalfSpeedTestCert` + `Data.ThirdSpeedExclusionCert` | split by family |
| `Data.ProjectedFullConvert` | `Data.FullSpeedTestConvert` | owns `Lreg`; no import of the evaluator; dead strip factors dropped |
| `Data.ProjectedHalfConvert` | `Data.HalfSpeedTestConvert` | owns `Breg`; no import of the evaluator; dead factors dropped |
| `Data.ProjectedThirdConvert` | `Data.ThirdSpeedExclusionConvert` | dead factors dropped |
| `Data.ProjectedFullPole` | `Data.FullSpeedTestPole` | renamed |
| `Data.ProjectedFullEval` / `HalfEval` | `Data.ConicFifthSlotsFull` / `Half` | target imported from the conversion |
| `Proofs.Projected{FullCert,FullChain,FullPole}` | `Proofs.FullSpeedTestChain` | merged |
| `Proofs.Projected{HalfCert,HalfChain}` | `Proofs.HalfSpeedTestChain` | merged; unused `relB_fS` dropped |
| `Proofs.ProjectedThirdChain` (+ 26C part of HalfCert) | `Proofs.ThirdSpeedExclusionChain` | merged |
| `*_eq_contraction` | `Proofs.ConicFifthSlotsEval` | `*_contraction_excluded` dropped (route (b): 19π gives the polynomial) |
| `ProjectedBridge*` | — | stays on branch M279 (brief) |

## Done (05:50)

- All 15 modules built and measured (`build_times.txt`), axioms standard (`axioms.txt`), steps 1-2 of check.py pass
  (`static_check.py`), replay byte-identical (`replay.sh`), M279 comparison only the intended differences
  (`compare_m279.sh`), c03 probe (`c03_probe.py`, `.txt`).
- Refused by the permission mode: `lake env lean` / profiling a scratch copy; deleting build artifacts to re-measure
  the Lib peaks; `/usr/bin/time` around lake. Not retried.
