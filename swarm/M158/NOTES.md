STATUS 17:49 | now: done; result.md final | since last: decide2 controls (16 non-unit + 2 exponent points found on the 21 survivors, 3 timeouts), surface rows of the hand closings from the graph nodes | next: handback

# M158 notes

## Plan (16:55)
- Engine 1: X78 face engine (own_engine.py, face mode, all T-layers, exactness checked) gives each raw polarized row as
  a Laurent polynomial in T with coefficients in x, l_k = D^k l, Z_k = D^k Z (Dx by the level-two field).
  At a curve place D = -(l/2) theta_T exactly, so with x = T^-m xi, l = T^-d lambda, Z = T^(1-w) zeta every monomial is
  T^(affine in m,d,w) times a convergent function; limits: l_k -> k!(d/2)^k L^(k+1), Z_j -> Z L^j prod_{i<j}(w-1+id)/2.
  Plus the slope row Dx - (h - x^2 + bTZ) with the curve derivative: groups (m/2)LX [m+d], -h [0], X^2 [2m], -bZ [w-2].
- Exponent space (m,d,w) (pole orders in units of nu(T)); charts: x,z nonzero; z == 0; x == 0.
- Fan: lazy common refinement, one row at a time; a cell is refined by the next row only if it survives the rows so far
  (coarsest fan of the rows used). Exact LP for cell feasibility.
- Decision per cell: Groebner basis of faces + guards (X L Z b h != 0), elimination to the exponent parameters, rational
  roots in the open cell.
- Engine 2 (cross-check of every face at a test point of each cell): M157's fj.py-type frame rows (section K = 1,
  canonical chart t,c,d,a, Euler jets), generalized to the cell's exponents.

## Done (17:55)
- `fan/rows_exact.py`: the 13 polarized raw rows of the X78 face engine, exact Laurent polynomials (N=26 and N=40 give
  the same sha256 80a721d6...; max jet index 6 < 8, so no silent loss). `fan/rows_exact.txt`.
- `fan/fanlib.py`, `fan/curve_fan.py` (engine 1 + enumerator + Singular decisions). Charts xz (x, z != 0; m = 0 plane
  and the 5 slope-tie planes AB, AC, AE, BE, CE for m != 0), x (z == 0), z (x == 0).
- Transcript `fan/curve_s3.txt` (stages S+C3+W11; +W30,W31; +H30,H40): stage 1 157 cells, stage 2 21 survivors,
  stage 3 (H30, H40) excludes nothing more. So the coarsest fan uses five rows: slope, C3, W11, W30, W31.
- Survivors (stage 2), in T-units (pole orders): type (i) (0,0,w<0), (0,0,0), (0,0,1), z==0 (0,0): R in {1,2}; wall
  R=2 or R=4/3 with Z^2=4.  Type (ii): d=1, m in {0,-1} (x -> X != 0, or x ~ X T with X = 2L), w in {0} or w < -1, or
  z == 0; L^2 = -1.  Type (iii): m=d=1, w in {<0, 0, 1} or z==0: (9X^2+1)(583X^2-5)=0 (h=1), and at w=1
  57904X^2+3711=0, 14476Z^2+119795=0 -- M137's numbers exactly.  Cancellation loci (Z^2 = L^2 or Z^2=(2X-L)^2: a
  Frenet quadrupole cancels): (0,d,d) d>1 [B2], (m,m,m) m>1 [U2], (-s,s,s), (m,2,2) m<-2, (-2,2,2), (-2,d,d) d>2,
  and x==0 (2,2).
- Engine 2 (`fan/engine2.py`, frame rows at section K=1, own parser and derivation): C3 and W11 groups agree with
  engine 1 EXACTLY (offset 0, factor 1); `engine2_exactjets.py` shows that the exact-jet key set equals engine 1's
  (limit-first creates zero-limit artifact keys). Polarized level-5 rows do not match key-for-key (polarization is
  section dependent); comparison of the unpolarized raw rows still to do (rows_exact_raw.pkl).
- Quadrupole charts (`fan/engine2c.py`, `fan/refined_fan.py`, transcript `fan/refined.txt`): primary x, l and c (or
  d); exact jets. Every survivor has the quadrupole at its nominal order; none has gamma < d where chart A has a
  cancellation cell. So every cancellation cell is closed (cross-chart argument; script to write).

## Done (17:15)
- curve_fan.py rerun with a coverage self-check (random rational points of every plane; 0 misses at every stage),
  JSON with cell inequalities: scratch/M158/curve_s3.json (regenerable). `fan/curve_s3.txt`.
- table.py (`fan/table.txt`): coarsest deciding fan = 120 cells excluded by S, C3, W11 + 41 cells of the W30/W31
  refinement (20 excluded, 21 survive). Survivors: 2+1 (i) bounded/z==0, 1 wall, 6 (ii), 4 (iii), 7 cancellation
  cells; for each cancellation cell w = d > 1 and c0*d0 in rad(E1) (Singular).
- refined_fan.py + cross_check.py (`fan/refined.txt`, `fan/cross_check.txt`): quadrupole charts c, d, c0, d0, 44
  planes, coverage 0 misses; no survivor with d > 1 and g < d: every cancellation cell closed.
- engine2.py raw (`fan/engine2_raw.txt`): all 13 raw rows agree with engine 1 key by key (offsets = gauge powers
  of T, factor 1).
- Consistency chart A vs chart c at type (iii), w = 1: chart c's leading equation vanishes mod chart A's ideal.
- `fan/check_certs.txt`: the 12 M155 certificates and M152 curve_ii_full PASS with the current check.py.
- weights.py: dilation weights (h weight 2), so h = 1 is a valid normalization.
- wline_four.txt: the brief's fan_rows.py with C3, W11, W30, W31 only: breakpoints {0,1,2}, same results.

## Done (17:36)
- curve_fan.py: exact tiling check per plane and stage (positive areas, disjoint interiors of bbox-overlapping
  pairs, areas add up, one top per row on every closed piece); bound_box with a common denominator (rational planes
  of the quadrupole charts). Reruns: curve_s3.txt and refined.txt pass, same cell counts; cross_check PASS.
- polar_check.py: W30, W31, H30, H40 rebuilt from engine 2's raw groups (offsets removed) = engine 1's, exactly.
- surface_wline.py: tangent prime, D-regular w-line: z==0 and w<0 excluded off a codim-3 constants locus (cubic in X);
  w=0, 0<w<1, w=1 (generic A), 1<w<2 survive at the face level.
- table.py rerun; curve_cells.json, refined_cells.json regenerated.

## Done (17:50)
- engine3c.py: quadrupole charts by substitution into engine 1's exact raw rows; charts c, d equal engine2c's groups
  (C3, W11, W12, W21; offsets 0,0,-1,1); c0, d0 differ by multiples of the slope row (engine 1 eliminated Dx by the
  field), legitimately. refined_fan3.py (engine 3 rows, X78 polarization): 202/148, 54/28/26, tiling + coverage OK,
  cross_check3 PASS.
- slope3c.py: slope rows of c, d, c0, d0 by hand = engine2c.
- decide2.py: sympy, no presolve: 93 + 47 chart-A exclusions agree; 112 + 56 quadrupole exclusions agree.
