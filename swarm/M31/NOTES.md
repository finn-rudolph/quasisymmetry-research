# M31 notes: the finite statement (AX) exactly over Q

**Status (17 Nov, start):** reading done (guide, M27 result/theorem/NOTES, X34, generators). Nothing proved yet.

## Plan
1. (ii-b) over Q, (h, g) symbolic: independent characteristic-0 exporter (real Cartesian series over Q, no sqrt(-1)),
   cross-check against M27's mod-p system (`ax8_lazy.py --L 9 --n2zero 1`), then eliminate by hand / resultants:
   conditions = s_2 x cofactor; show the cofactors have no common zero with s_2 != 0 for real (h, g), g != 0
   (Bezout identity verified by python-flint; guard loci separately).
2. HomotopyContinuation.jl map of the components of (i), (ii-a) at random complex parameters.
3. Exact statements on (i)/(ii-a) beyond slices (open set / lines / local reducedness).
4. Cluster formulations.

## Log
- 07:50 start, reading.
