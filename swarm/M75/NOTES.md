Last updated 2026-11-23 02:03 by M75 (Claude Fable 5.2)

# M75 notes

Status (02:03): route 1 under way (whole-chart msolve run at stage 10 in the background); route 2 not started.
Budget ends 04:27.

## Setup

- `m75lib.py`: loads X41's reduced residual rows (`swarm/X41/runs/reduced_L11.json.gz`, 56 rows, the 18 high normals
  eliminated by a-free pivots) and rescales them to X41's chart (r = g0/h0, z = 1/h0^2, A_n = a_n/h0^(2n-1),
  U = (v_s1/h0^2, v_nr2/h0, v_nr3/h0^3)). The weights a_n: 2n-1 pass the parity check on all 56 rows (assert in
  `scale_row`), so each row is h0^W times a polynomial in (r, z, A, U).
- `iiscaled.py Lmax p seed [timeout] [r=.. z=..]`: the homogeneous system M(r, z, A) U = 0 (s0 column dropped) with a
  random normalisation c.U = 1 and the chart guard w z delta(r) = 1, msolve mod p.

## Route 1 (the v_s0 = 0 half)

1. Structure (exact, read off the rows): the stage <= 9 block has 8 distinct rows; its U-columns contain A2..A5 (A5
   only in the row D[0,0,5]); stage <= 10: 23 distinct rows (A6 enters); stage <= 11: 51 distinct rows (A7 enters).
2. **The stage-9 block is NOT injective everywhere on the chart** (CLAIM, mod 65521): on the line r = 6 (g0 = 6 h0),
   z free, the stage <= 9 system has vdim 170 (296 basis elements, 0.3 s): for 170 values of z = 1/h0^2 (with
   multiplicity) some background carries a kernel vector with v_s0 = 0 through stage 9. At (r, z) = (6, 1) and (6, 2)
   it is [1] (X41's left inverse at (1, 6) is a point statement). So the referee's whole-chart stage-9 run
   (`swarm/X41/review/iihalf.txt`, died at 2.3 GB) could not have returned [1]: the stage-9 (ii)-failure set is a
   curve in the (h0, g0)-plane. Dimension count: 8 rows x 3 columns over the 6-dimensional base (r, z, A2..A5) would
   have a rank <= 2 locus of expected codimension 6 if generic; it has codimension 5.
3. With the stage-10 rows the line r = 6 gives [1] (0.1 s), also with stage 11. Whole chart ((r, z) both unknown),
   stage <= 10, p = 65521: running (`runs/iiscaled_L10_p65521_s1.txt`).

## Ideas

- Route 1 exactness: if the whole-chart run is [1] mod p, try Singular std over Q on the same scaled input (exact),
  and the guard lines and h0 = 0 (modulo the tail) from the raw J (`swarm/X41/prior/runs/J_L11.json.gz`).
- Route 2: on the chart the eliminated variables (a4..a7 and the high normals) are polynomial in (S, R2, R3, A, B)
  with chart-unit denominators, so for the face system "escape" = (S, R2, R3, A, B) -> infinity. Calibration cone:
  B -> infinity alone (X41's a3-pole on g0 = -6 h0).
