Last updated 2026-11-27 14:13 by X49

Status: Step 1 earlier-pole gate. Exact high-column elimination extends
the A1 graph from levels 3–7 integral to levels 3–6 integral, with levels
7 and 8 unrestricted. Verify the residue/rank calculations with a second
solver. The original raw Stage A "FAIL" overstates; see REVIEW.md.

The continuation uses partial49.py (p-integral rational monomial pivots,
guards h*s*g1) and projface49.py (guarded face and graph Jacobian).
Partial7 gives the exact s=0 graph and no rank-drop locus. Partial6
closes on the z=0 sheet off a finite rank-drop locus, and has a finite
z=1/8 face. Need carefully measure both finite sets and see whether
the lost rows of the two-level blocks improve the normalized pivots.
Partial5/4 handle earlier levels only after the late tests. The naive
scaling of v0 by min(h,s) misses coefficients in the lower normals
(scaled49.py); the projection exposes those normals before division.

No cluster. Continue Step 1 only until the gate decides the later work.
