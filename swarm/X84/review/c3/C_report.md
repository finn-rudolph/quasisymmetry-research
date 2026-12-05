Fork C (p >= 2, outer_faces.md) summary, as returned to the referee:

Reruns: all 13 lane transcripts identical (angular_infinity, angular_edges, angular_rank, tie_angles order 5, seven
angular_gb modes, outer_audit, outer_second), 15-109 s each (C_rerun_times.txt); row cache sha ca6a54dc... as recorded.
Own engine: eng.py rows with all Laurent terms, own_conic.build chart, own solves (C_face.py, C_delta1.py,
C_face_cmp.py, C_triple.py, C_model.py, C_dcheck.py, C_four_fix.py), 2-60 s each.
- At (2,1) general profile o != 4 the leading coefficients equal the lane's H, W, B, B2, J, Z times unit monomials
  (weighted-homogeneous, so in full modulo jf = (4-o) l a^2). Derivative rows DW, DB, DB2, DZ, DH equal own up to
  adding beta a (row), beta = -20, -24, -24, 12, -16 (frozen-speed Euler term; in the ideal, columns unchanged). DDH
  not matched, but own E^2 H30 reproduces every result that uses it. Angular polynomials contain no profiles except
  o, K; p>2 faces and the p = 2, delta > 1 face contain only face variables (GBs over Q).
Verdicts:
1. Bound v(P) >= min{v(A), v(L), v(F), v(e)/2}: ACCEPTED (rows vanish on a=l=f=j=0 by the pure conic and no pure
   positive T powers; column rank 4 for o != 4, also without DDH (W, H - W/3, B, DW); rank 3 at o = 4).
2. p > 2, delta > 1 (o != 4) and p > 2 all delta > 0 at o = 4: three faces [1]: ACCEPTED. Own general profile
   (5,3), (4,2), (3,1) [1] (Singular, units inverted); own o=4 sample (3,2), (4,2), (3,1) [1]; lane polynomials =
   own times unit monomials (C_face_cmp_*.txt).
3. p > 2, delta = 1, o != 4: ACCEPTED. Base model c'=0, d'=V, V'=AV, A'=-A^2, F=-12cAV kills the top part of all 13
   eng rows incl. Laurent terms (C_model.txt); own (3,2) general profile both orientations: face ideal (W, f+12);
   from 17 own rows the 3x3 minors of (dW, df, l column) vanish only at 512 c K0 + 15 = 0 and 16 w4 = 3, i.e.
   32k = 5, 16o = 67 (C_delta1_*.txt); impossible by transcendence of c-bar.
4. p = 2: ACCEPTED with the correction below. delta > 1: [1] with j inverted (own). delta = 1 o != 4 triple tie:
   own GB at (2,1) general profile with K solved from own H30 (pivot -96af) gives [1] in 19 s (C_triple.txt).
   o = 4: four_a, four_le [1]; four_triple corrected [1]; own sample with K0 = 62/15 also [1].
5. Coverage for p >= 2 complete (L never leads for p > 2; v(x) >= 0 inside delta > 1; x == 0 impossible since
   Dx = h != 0; o = 4 every delta > 0 in a face; region I, forced tie, C3 for delta < 1/2 from elsewhere).
Errors:
- K0 set to zero at o = 4: angular_system.py:16 (lFG = ((4-o)K/c - o omG)/2 forces K0 = 0 at o = 4),
  outer_faces.md:7 and :31, speed_faces.md:33. DB, DB2 carry -4cK0 a^3 l^2 and -2cK0 a^3 l^2 at o = 4 (C_kterms.txt);
  dropped in four_triple (p = 2, delta = 1) and four_la (1 < p < 2, A = L tie). With cK0 free both ideals are still
  [1] (Singular over Q, sympy mod 1000003; C_four_fix.txt, 3 min). Conclusion unchanged. "equations free of the
  singular radial term" (line 7) true for H30 only.
- H40 Laurent term omitted in stationary_chart.py (H40 branch): L^2 A^4/T (-(2/3) omF omG^2 - 2 omF lGG
  - (4/3) omG lFG - 2 mFGG) (C_laurent.txt). J weight-4 part right; DJ at weight 5 misses a term ~ l^2 a^2 f; DJ used
  only on faces with l a f = 0 and never in GBs or ranks: harmless. outer_audit's "all 13 coincide" runs both raw
  tables through the same chart code, not evidence for DJ itself.
- outer_second checks only the 'fixed' profile (o = 0, K = 0); superseded by the general-profile checks.
Open for p >= 2: nothing locally.
