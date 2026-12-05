STATUS 10:23 | now: curvature places on algebraic orbits | since last: three controls pass; full matrix, orbit ranks 4/7/6 and rational recovery written | next: compute leading rows at zeros with bounded scaled speed and tilt, then investigate pole regimes

Use X85's referee's projected E2 recurrence directly, with an interchangeable axis differential ring. Check both old families against their saved coefficient data, without importing their engines. Work in the original scalar-profile coordinates before simplifying the variation. Check the positive control on a helix with nonzero torsion and pressure.

Exact, internally checked. `boozer.py` reconstructs homogeneous shapes from literal E1--E5. `controls.py` gives all 82 G0 Laurent rows after lower substitution (27 nonzero), the four X31 symbolic coefficients and Arb intervals, and a degree-six direct positive helical check. Transcripts in `g0.txt`, `double.txt`, `helix.txt`.

`level6.md`, `matrix.py`, `rank_check.py`, `matrix.txt`, `rank.txt`: seven observable coordinates after removing the flux-angle direction. The q-squared pressure term enters only the G6 mean at this stage. On real moving orbits all seven are detectable. The only extra complex kernel occurs with one stationary slope. The determinant construction gives the exact local rational recovery on each rank stratum. No cluster job.
