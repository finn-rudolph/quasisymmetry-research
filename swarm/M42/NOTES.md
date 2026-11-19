Last updated 2026-11-18 21:35 by M42 (Claude Opus 5.5)

# M42 notes (memory; a fresh agent continues from MISSION.md + this file)

Status: started 21:34. Task (A) for (AX)(i): upper bound "generic fibre of the stage-9 cover over K-bar,
K = Q(h0, g0, s0), has <= 536 points" + exact slice at p0 = (1, -2, 3/2) in the same system.

## Plan
1. Stage-9 core at p0 (M31 qexp/slices passes), B-face forms, full zero set of top forms (not only torus).
2. Symbolic stage-9 core (pivots polynomial in params, non-zero at p0, recorded as guards).
3. Properness near p0: elements of the ideal with symbolic p whose top forms at p0 have only the trivial zero
   (weighted projective closure P(1,B) or toric). Residual equations along the B-curve (syzygies of in_B forms).
4. Exact slice: RUR at p0, 536 simple points, stage 10 non-zero at each; second check off qslib (Singular).

## Log
- 21:40 `core_slice.py 1 -2 3/2`: p0 core = 5 polys in (s1v, s2v, nr2, nr3, ni2), tdeg 6,8,5,7,9 (as prior art);
  stage 10 adds 13 polys. `faces.py`: A-faces = nr2^k * (linear form in ni2, nr2, s1); B-faces 16..54 terms.
- 21:48 writing `core_sym.py` (symbolic core, parameter pivots non-zero at p0, guards recorded).
