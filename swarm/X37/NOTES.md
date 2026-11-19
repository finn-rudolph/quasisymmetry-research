Last updated 2026-11-18 21:33 by X37

# X37 work log

Active. Stage-10 (AX)(ii-a), s0 = 0, k0 = 1, nr2 != 0. M41 had no bulletin entry at launch. Local comparisons use the same four cores, 3 GiB address limit, exact sparse F4, 2000 pairs and 180 s per solver probe. The historical baselines and their different resource settings are in PRIOR_ART.md.

- generate.py specializes M31's Cartesian export, performs the b_j shear, checks every named affine pivot, substitutes fraction-free, strips monomial units and records the remaining rows and input hash. It regenerates a missing rational export inside X37. The names s1v, s2v, ... in its output denote b1, b2, ... on this chart. The four a-pivots and six y-pivots worked on both lines.
- On g0 = -8h0 the chart has 21 polynomials, 8 solver variables including the inverse, degree at most 26. Exact solver run at 65521 gave NO ANSWER in 180.1 s, peak 1,507,144 KiB. Largest printed matrix at degree 17 was 212,776 x 241,452 (diag_chart_gen.txt and diag_chart_probe.txt in runs/). This is a timing result only. The same chart with g0 = 6 and h0 unrestricted retains 15 solver variables. Several available high-jet pivots have a factor h0. Its solver is running.
- Next: run M27's independent generator on the two benchmark lines; the stage-11, degree-drop and large-prime saturation comparisons; calibrate on a slice and append only established targets on g0 = -8h0. Test rescaling the nonsymmetric coefficients by the invertible nr2 and, if beneficial, separating h0 = 0. Baseline.py / campaign.sh preserve the native M27 variable order and redirect all generated files here. No cluster request yet.
