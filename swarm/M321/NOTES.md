STATUS 14:37 | now: E2b reduced to (25) | since last: FlatFrontierFixed{,Integrate,Regular}.lean build; flat_fixedModes := FlatFixed.fixedModes from named lemmas body (25), amp_flat, amp_diff | next: prove amp_diff/amp_flat, abstract case (ii)/(iii) lemmas

# M321 notes (B4.5 E2b, `QS.FlatFrontierProof.flat_fixedModes`)

Plan:
1. Amplitudes of one mode in the chart: y, d, e = Pd, Pe, σ_a and u, built from the `Meridian` frame
   (ZeroJoinMeridian) with ψ = d.mean, pair = d.A.
2. Named lemma `fixedMode_body` = claim (25) of M280 B4.5_E2b §0, in an exact form.
3. Proved: the final integration (M280 expansions §7) as an abstract ODE-inequality lemma; the step from
   frame modes to Cartesian modes; `flat_fixedModes` from these.
4. Proved where cheap: abstract pieces of cases (ii) and (iii) (absorption, two-point bound,
   |1 - e^{ix}| ≥ (2/π)|x|).
