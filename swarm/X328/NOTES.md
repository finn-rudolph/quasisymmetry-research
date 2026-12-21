STATUS 06:51 | now: WAIT M330 for pivot checks | since last: free B03 cancels symbolically, all three conic charts and waves built | next: lower jets and Q pivots

Work from branch X328, see BRIEF. Keep B03 free. M330's third_excluded consumes the four raw post-pivot rows at A, ω, I. The pressure guide supersedes the global end check.

Exact symbolic check (X158 conic.pivoted with fmpq(4,3)) gives c21=c03, e13=e31=c03/2, aC=0, bC=4ω³/243. Residual polynomials have 6,20,35,29 terms in A, Ai, ω, I. The committed generator will compare with M330's raw inputs.
New QS.Lib.ConicOrbit: QS.Conic.orbit, Orbit.infinite (no MovesOn hypothesis), Orbit.independent generalize 23's real conic argument to all types. ConicChart / ConicWaves build against the retained pressure input tables. No use of retired modules. Next step is to write the kernel checks with the four polynomial endpoints in Data.ThirdSpeedExclusionConvert. Need M330 merge for that.

ConicRecurrence compiled, including the rational free solve and the cubic contribution through radial_ok.
