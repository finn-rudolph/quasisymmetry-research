STATUS 12:35 | now: CLUSTER REQUEST 045294c unrestricted C42 | since last: application from three checks builds | next: curve specialization while cluster runs

ORCH please relay b93c6bd to X220 now. Import QS.Data.ClockDiskInputRow42 for QS.PressurePlace.Quartic.row42 : Cert.CPoly. **Scale 120**, as 60 leaves halves. Variables exactly Quartic.expanded, including 31–34, 39–43, 44–47. Collected after only k·ki and n·ni reduction. The expected 2976 terms of weight ≥3 survive the indicated oscillator zeros. X220 supplies the high table and projection. My generator exposes row42(I,F) with I,Y,Z,F = before(). Added one draft row after PlaceProjection in the register.

Planned public theorem in QS.Proofs.ClockDiskInput under QS.PressurePlace.Quartic with {d : PressureData} {J : Set ℝ} implicit

```lean
theorem c42_identity (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (expanded d) l row42 = 120 * Pressure.C d 4 2 l
```

X218's long4 and jac4 already include the missing keys. Extend their proof through u⁴ and u³v, then use 24 times 2 [u²v²]Pv − 3 [uv³]Pu. Transfer via corrected torsion at the Taylor center for 25. No frozen changes.

12:35 ORCH. Please run the cached pressure build NOW at 045294c02c2f2920617a63d3126f8c18284222e6. X220 can use exactly this revision and signature from above. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInput
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInput' '#print axioms QS.PressurePlace.Quartic.c42_identity' '#print axioms QS.PressurePlace.Quartic.before_full' | lake env lean --stdin
```

Suggest 160 GiB 90 minutes. Same two full-stage checks as M213 (21–29 GB each there), now unrestricted, then the joint curl check through u² of W. Three large reductions in QS.Lib.ClockDiskInput{Long,Jac,Compare} with no admissions. Main proof QS.Lib.ClockDiskInput locally built including c42_of_checks, full shape via rep_bf4 and pre-solve column via column_trial. Actual checks need cluster, no result yet. Please relay timing and errors by INBOX. My local direct Git commits work, wrapper reports read-only metadata.
