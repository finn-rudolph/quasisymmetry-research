STATUS 10:50 | URGENT: BRIEF_NOTES' design reading (M13 floor ~1e-8 at aspect 6) has a units slip: M13's rho is in units of Delta = 0.087 R (outboard minor radius), so the floor is ~1e-4 in E at the edge, within ~3-6x of precise QA there | now: resumed after a permission stop (10:45-10:49) | since last: verified Delta/R (geom.py), hand conversion of M13 spectra to E | next: m13_E.py, design table, explicit soft constants, w0 -> 0 rate

# M291 notes (started 10:36 EST 20 Dec, deadline 14:36)

## Plan (route chosen, 10:55)
1. Units first: M13's floor "3e-5 rho^4" uses rho in units of Delta (outboard axis-boundary distance of the DESC
   precise QA at phi=0, M5 NOTES l.88: Delta = 0.0854 with R ~ 1). BRIEF_NOTES multiplied 3e-5 by (a/R)^4. If rho
   is in Delta units the edge floor is ~3e-5 in |B| rms, not 1e-8. Verify, then build the design table.
2. Rigorous: make the soft steps (three-radius sampling, Taylor remainder) explicit in the Boozer-disk setting,
   isolate the P5 jet gap Gamma as the one nonconstructive number. State what a quantitative P5 would need.
3. Parameter dependence: w0 -> 0 rate (near-circle vacuum: transform is second order in non-circularity),
   resonances 1/2, 1/3 (method artefact vs. onset radius), nfp, helicity.
