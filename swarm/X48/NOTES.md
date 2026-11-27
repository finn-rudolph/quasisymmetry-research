Last updated 2026-11-27 09:24 by X48

# X48 notes

Status: I105 in progress. The graph and order-one identity are exact. The genuine modular rank divisor is identified. The symbolic second-order expansion is in progress.

Run `i105_exact.py --cover` after the prior-art S cache. It gives the Laurent graph over (e3_1,e5_1,e6_4), the 23 unit normal pivots, the minor from rows 8,24,27 and the exact verified Cramer vector. `theorem.md` gives the formulas and the mixed-characteristic implication. The original (e8_3,e6_4,e7_0) chart is optional and has extra coordinate pivots. The chosen normal minor factors into a scalar Laurent unit, two chart factors and the genuine rank factor R (25 terms). `i105_den.py` checks both chart factors cancel exactly from every first-order coordinate. Every normal 3-minor is divisible modulo 65521 by R. The divided minors give `[1]` off R with hs inverted (`i105_geometry.py rankextra --solve`), so the rank-drop set is exactly R=0. Rank depth and the adapted lift remain to measure. `i105_w3.py` finds W3 identically zero on F over Q, independent of the omitted e6_2 coordinate.

`i105_order2.py --rank --order2` extracts [t^2] of S(g=delta*t,x=F+t*n) and projects through the 26 pivot rows. The first attempt uses the full delta and consequently expands many terms. Read its output before using a smaller denominator. For whole-plane cover use the two branches of U P5=0 and guard e3_3, e4_4-h^3s in that order (`i105_cover.py`); testing still needed.

I104: `i104_sigma.py` builds the augmented matrix to first order along the exact triangular low chart. Prove the constant slopes are multiples of P5 over Q or modulo exact EC9 equations before dividing by g. A mod-p identity alone can leave p/g unbounded. Need the zero-amplitude Wallace reduction and the full Sigma; earlier EC9+P5 alone leaves a curve.

Whole-plane coverage correction: the branch tests with e3_3 inverted are exact modular non-units, with 20 and 6 reduced basis rows (U, P5). Both have the same two short rows: h^2+4d^2-2d+7/16 and (d-1/8)(d-3/8)^2, d=e3_3. Their zero sets force 4h^2+1=0 on the extra residues. On d=0, the U-branch r=e4_4-h^3s guard is a unit and the P5-branch r is identically zero, as are all remaining graph targets after the cuts. Positive-dimensional vertical residues must be characterized. D1(a)'s proposed all-plane F assertion is false at the lift prime.
