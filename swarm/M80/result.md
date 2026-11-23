Last updated 2026-11-23 12:42 by M80 (Claude Opus 5.5)

# M80 result: every point of the finite set F of M76's Theorem B passes; the v_s0 = 0 half of J11 is injective on all of X41's chart (exact, not refereed)

Scope: first order along the symmetric jets L, stage <= 11, the edge s0 = 0 of fact 5dcb6653; X41's chart
D = h0 g0 (g0+8h0)(g0+16h0)(g0-2h0)(g0-8h0) != 0 in M75's coordinates r = g0/h0, z = 1/h0^2. Proof: `theorem.md`
(Theorem C). Every check below is internal; nothing here is refereed.

## 1. Answer

**Theorem C (exact, computer-assisted; not refereed).** At every point p of F (M76's Theorem B: eight pivot orders,
targets U1, U2, U3) that is not on a decided curve, the A2-Macaulay matrix A_2(p) has rank 96, its generic rank. So
every e_U is in its row space, Prop. 1's hypothesis holds at every A2, and J11 restricted to v_s0 = 0 is injective at
every background over p. Points of F on the decided curves pass by M76's line results, points off F by Theorem B.

**Consequences (if the referee accepts):** fact 5dcb6653 holds on the whole chart, and with eae5508f (the five lines)
for every (h0, g0) with g0 != 0 (on h0 = 0 modulo the tail): exact, relative to qexp and X41's chart reduction. With
Gamma11's finiteness (a43ac028): at stage 11, off Gamma11, J11 is injective at every finite symmetric jet (h0 != 0;
on h0 = 0 modulo the tail), the first-order local statement of the brief.

No point of F fails. F is not located point by point (the brief's route); the proof bounds the rank at the
reductions modulo one prime of ALL points of F at once (Sec. 2). For the record: modulo l = 2^61 - 1 the points of F'
(F minus the decided curves) reduce to 44, 42, 44 (factor, orbit) incidences over F_l-bar for U1, U2, U3 (logs
`runs/floc_U*_2305843009213693951.txt`); the five low-rank orbits are non-chart points.

| Statement | Evidence | Files |
|---|---|---|
| rho = rank of A_2 over Q(r, z) = 96 | exact (fraction-free elimination over Z[r, z], pool empty; two pivot orders) | `rho.py`, `runs/rho_K2.txt` |
| Rank criterion: rank A_2(p) >= 96 => every e_U in the row space at p, every A2 | proof (Lemma R) | `theorem.md` Sec. 1 |
| Integrality: every point of F' is integral above l | exact mod l: Lemma V (tropical) globally, then local tests at the structural points at infinity: (u, r^2/z) = (0, 1/2), (0, 3/8) in u = 1/r; (r, 1/z) = (2, 0), (6/5, 0) | `tropint.py`, `infpar.py`, `runs/certify_*.txt` |
| Enumeration: every reduction of a point of F' is a listed orbit; rank 96 at all orbits except 5 non-chart rational points | exact mod l (resultants, gcds and factorisations over F_l and F_(l^k); ranks by regular representation) | `floc.py`, `runs/floc_U{1,2,3}_<l>.txt` |
| No point of F' reduces to (-8,40), (0,-1), (0,16), (0,24), (2,0) | exact mod l (Lemma V at the point; blow-up at (0,-1) along the common tangent (z+1)/r = -501/160) | `tropint.py --at/--blowup`, `runs/certify_*.txt` |
| Theorem C for U1, U2, U3 | exact (one prime suffices): l = 2^61 - 1, verdict "certificate complete for all three targets: True"; repeated at l = 2^62 - 57 (same verdict, same obstructions, same five points) | `certify.sh`, `check_certify.py`, `runs/check_certify_<l>.txt` |
| Automatic driver (obstructions found by the program, general toric charts, recursive local tests) | same verdict, U1-U3 | `autocert.py`, `runs/autocert_m76_2305843009213693951.txt` |
| Cross-check on ANOTHER elimination: the referee's three chart orders (`swarm/M76/review/indep_chart.py`, own code, another pivot rule) through autocert.py | UNFINISHED (stopped at the budget, U1 still in the enumeration after 21 min: with three orders F_ref is much larger); the elimination itself reproduced the referee's common factors | `runs/indep_chart_s0-10-11.txt`; stopped logs in `scratch/` |
| Lines r = -36/13, -4/3, 10/7, 18/7 (the rational r-lines of the referee's orders): every chart point passes at every A2 | exact (M76's line method, copied: `uelim_m76.py chart:r0 2 0,1,2,3`, every elimination ends in e_U; `rootcheck_m76.py` at the 7 common factors, all rank 96 and pass) | `runs/uelim_reflines.txt`, `runs/rootcheck_reflines.txt`, `decided_ref.txt` |
| Internal checks of the engine | rank_at = plain elimination over F_(l^k) (degrees 1-6) and nmod ranks at low-rank points; Newton polygons recomputed with qhull for all 254 undecided factors (identical); floc's F_p-points = brute force over F_1009^2 (17 points, U1); contain M76's seven fmeasure F_p-points at 65521 | `test_rank.py`, `tropcheck.py`, `brute.py`, `runs/test_rank.txt`, `runs/tropcheck.txt`, `runs/brute_p1009.txt`, `runs/fmeasure_compare_p65521.txt` |

Footing: M76's Theorem B with its factor sets (`swarm/M76/scratch/chart2_K2_{0,1-2-3,4-5-6-7}.json`, sha256 equal to
`swarm/M76/runs/SHA256.txt`, printed at the top of each certify log; git-ignored, regenerable by
`swarm/M76/chart2_elim.py 2 <seeds>`) and the decided curves of M76's REVIEW verdicts 4-5 (`decided_M76.txt`).
Reproduce: `swarm/M80/certify.sh <l> > out.txt; .venv/bin/python swarm/M80/check_certify.py out.txt` (12 min).

## 2. The method (new; why it worked)

1. Rank instead of membership. Where A_2 has its generic rank 96, every e_U in the generic row space is in the row
   space (the 97-minors of [A_2; e_U] vanish identically). Rank is lower semicontinuous under reduction: its value at
   the reduction of a point modulo a prime bounds the rank at the point from below. So one prime speaks for all points
   of F at once, provided every point of F reduces to a computed affine point.
2. Integrality by tropical geometry (Lemma V). A point of F' that is not integral above l has its valuation vector on
   a common ray of factors of all eight orders, with a common root of their edge polynomials (all coefficients
   l-units). Cheap and exact (Newton polygons of ~250 factors, gcds of small polynomials). It leaves for every target
   only structural directions: h0 -> 0 with g0^2 = r^2/z in {1/2, 3/8} (exact gcd of the edge polynomials
   (2T - 1)(8T - 3)^5) and the origin along g0 = 2h0 (U3 also g0 = (6/5)h0); local Newton-polygon tests in toric
   charts exclude them. The same local test excludes the non-chart points where the rank drops.
3. Enumeration (`floc.py`). For each factor phi of a base order, gcd over the other orders of prod Res_z(phi, psi) mod l,
   then the z-coordinates by gcds over F_(l^k), all orbits over F_l-bar (python-flint fq_default), ranks over the
   residue fields by the regular representation. About 3 minutes per target.
The brief's route (exact resultants of factor pairs) was timed and dropped: a (23, 41) x (21, 37) pair took 41 s, the
large pairs minutes each, ~10^3 pairs would be needed.

## 3. What failed or stayed unfinished

- First integrality certificate tried: Sylvester-assignment degree bounds of Res_z(phi, psi) attained mod l. It fails
  for the large factors (their resultants lose degree structurally: the common branches at infinity of Sec. 2). DEAD
  as a certificate; replaced by the tropical test (`floc.py` still prints which orders are "tight", for information).
- No independent engine (other author) for the decisive step: all checks of Sec. 1 are internal.
- Cross-check on the referee's three orders (unfinished; Theorem C does not depend on it). With three orders the
  set F_ref is much larger: many points on the rational r-lines of those orders and on irrational r-lines such as
  13r^2 = 48, with residue fields of degree up to 40 and more. Attempt 1 (decided set of M76) stopped at the 4 GB limit
  (regular representation of A_2 at an orbit with [E : F_l] >= 42; all orbits met had rank 96). floc.py `--minor`
  (a fixed 96 x 96 minor nonzero at a random point first; for [E : F_l] > 12 the rank over F_(l^[E:F_l]) itself with
  fq_default Gaussian elimination; checked against the regular representation at degrees 14, 15 and against nmod_mat
  at the low-rank points) removed the memory problem. The four rational r-lines of those orders were then decided
  exactly (table above) and added to the decided set (`decided_ref.txt`); attempt 3 was still in U1's enumeration
  after 21 minutes and was stopped at the budget (logs `scratch/autocert_indep_stopped_*.txt`).
- No cluster requests. M76/CHARTELIM (r-only elimination) is no longer needed for 5dcb6653 (a cross-check at most;
  the orchestrator may cancel it). Unfinished run: the referee-order cross-check above (needs `SW_TIMEOUT` of 2-3 h,
  one core, under 1 GB with --minor; or decide the irrational r-lines of those orders first).

## 4. Next steps

1. Referee (2-3 h, Opus, local, one core): `theorem.md`; code `rho.py`, `tropint.py` (Lemma V: hull, inner normals,
   edge polynomials, gcd test; the local modes --at, --infz, --infpar, --blowup and the axis check), `infpar.py`,
   `floc.py` (resultants mod l, the gcd shortcut, the fq_default steps, the regular representation), `certify.sh`,
   `check_certify.py`; rerun `certify.sh` at a third prime (12 min). Points to scrutinise: that Steps 1-2 cover every
   non-integral point (Lemma V, the chart transforms, the axis cases), and the coverage logic of `check_certify.py`.
2. An independent second engine for the decisive step (1-2 h): e.g. the referee's own Newton-polygon test, or
   Singular mod l on the zero-dimensional ideal of three orders' products (saturated by the decided curves and the
   chart units) compared with the orbit lists.
3. Finish the cross-check on the referee's orders: `swarm/sw run M80 swarm/M80/autocert.py 2305843009213693951 96
   swarm/M80/decided_ref.txt U1,U2,U3 swarm/M80/scratch/indep_chart_conv.json --minor` with SW_TIMEOUT=10800 (2-3 h,
   one core, < 1 GB); regenerate the input first (`indep_chart.py 2 0,10,11 --json ...` 15 min, `conv_indep.py`).
   It would give Theorem C for a second, independently coded set of eliminations.
4. Reuse (K77): the rank criterion + reduction + tropical integrality needs no resultants of big factors and locates
   nothing; it applies to any two-parameter K77 exceptional set (e.g. the stage-10 half on the chart, b1f6d4ba: there
   only two of three e_U are in the generic row space, so apply it to the submatrix where they are; or containers of
   Gamma11). About 1 h per setting once the eliminations exist.

## 5. What this says about the structure

(heuristic) F consists of pivot-order artefacts: the Macaulay matrix keeps its generic rank at every point of F off
the decided curves (all orbits mod l except five non-chart points), as M76 saw at its F_p-rational points. All eight
orders share branches toward the boundary of the chart where X41's chart reduction degenerates: toward h0 = 0 at
g0^2 = 1/2 and 3/8 (the latter with multiplicity five in the gcd), toward the origin along g0 = 2h0 (U3 also
6h0/5), and through the non-chart points (r, z) = (-8, 40), (0, -1), (0, 16), (0, 24), (2, 0) (rank 39, 22, 22, 22,
94 there); at (0, -1) all orders even share the tangent (z + 1)/r = -501/160. None of these is a failure: the half
is injective at every chart point.

## 6. New ideas and unexplained observations

- Idea: semicontinuity of rank + reduction modulo one prime + tropical integrality certifies a pointwise statement on
  a zero-dimensional exceptional set without locating it (no big resultants); the integrality test is a
  Newton-polygon computation; leftover structural points get a local Newton-polygon test in a toric chart or a
  blow-up.
- Unexplained: the structural values g0^2 = 1/2 and 3/8 on h0 = 0 common to all eight orders (3/8 five times); the
  extra vertical asymptote r = 6/5 for U3 only; the common tangent (z + 1)/r = -501/160 at the non-chart point
  (r, z) = (0, -1); the rank values 39, 22, 94 at the five non-chart points.
