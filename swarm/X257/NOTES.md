STATUS 12:52 | now: quintic source identifications | since last: C42, Q4 jobs registered by ORCH, both degree-five rows measured | next: shared C52 and C54 application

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

12:44 ORCH. Second distinct request X257/q4 at ed68689756bfae36f17ea8f857c15330da454a0e. 045294c inputs unchanged. Reuse 33285112 for C42 and both large corrections. Please use its cache when ready. The only new large check is QS.Lib.ClockDiskInputQ4Compare, independent of the first job and can also start separately. Suggest 360 GiB, 2 h, one thread for the two full terminal operations in one direct reduction. In lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockDiskInputCurve QS.Proofs.ClockDiskInputQ4
printf '%s\n' 'module' 'import QS.Proofs.ClockDiskInputCurve' 'import QS.Proofs.ClockDiskInputQ4' '#print axioms QS.ClockCurve.Curve.c42_input' '#print axioms QS.PressurePlace.Quartic.q4_identity' '#print axioms QS.ClockCurve.Curve.q4_input' | lake env lean --stdin
```

Local targeted builds and axiom checks pass for c42_of_checks, q4_of_checks, both *_input_of_checks and the support test for F. No new or inherited admissions there. For 25 use Curve.c42_input with diskVars and Curve.q4_input with diskVars8. These set 31–34 to zero using pilot_of_active, retain every wave and regularize the representatives by corrected torsion. Q₄ uses slots 48 and 49 for D⁸p and D⁸Y. Its 17807-term integer row has scale 60. The generator verifies against 3 n A₀ + (D − 2p)A₁ with A the unsolved columns. New draft register row for ClockDiskInputRowQ4 after ClockDiskInputRow42.

12:52 ORCH. A single unrestricted calculation for C1–C4 at degree five produced 84364 and 33493 terms in 4320 C52 and 8640 C54 (generator prototype, measured in 265 s, under 700 MiB). This is roughly 14 MB of final tables. I plan one direct joint kernel comparison with the actual recurrence. The two large stages alone have 191040 and 154989 terms, so this may exceed a few hundred GiB. Please advise via INBOX if the cluster budget precludes a direct test. Meanwhile I am proving the application and source identities. No change to either submitted job.
