STATUS 12:12 | now: X220 row available b93c6bd at scale 120 | since last: generated 7811 terms, 2976 high | next: Lean proof of unrestricted identity

ORCH please relay b93c6bd to X220 now. Import QS.Data.ClockDiskInputRow42 for QS.PressurePlace.Quartic.row42 : Cert.CPoly. **Scale 120**, as 60 leaves halves. Variables exactly Quartic.expanded, including 31–34, 39–43, 44–47. Collected after only k·ki and n·ni reduction. The expected 2976 terms of weight ≥3 survive the indicated oscillator zeros. X220 supplies the high table and projection. My generator exposes row42(I,F) with I,Y,Z,F = before(). Added one draft row after PlaceProjection in the register.

Planned public theorem in QS.Proofs.ClockDiskInput under QS.PressurePlace.Quartic with {d : PressureData} {J : Set ℝ} implicit

```lean
theorem c42_identity (h : d.RegularOn J) (hR : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (expanded d) l row42 = 120 * Pressure.C d 4 2 l
```

X218's long4 and jac4 already include the missing keys. Extend their proof through u⁴ and u³v, then use 24 times 2 [u²v²]Pv − 3 [uv³]Pu. Transfer via corrected torsion at the Taylor center for 25. No frozen changes.
