Own parts (referee, REVIEW_3), to be merged:

Region I + forced family: ACCEPTED (local argument).
- read line by line; scaled chart A = Fu, L = Fl, T = -bFu^2, e = -bF^2 l u^2: rows polynomial (no pure positive-T
  monomials; negative T only C3 T^-1 A^2 -> F and H30 T^-1 L A^3 -> L A F, R_pureT.txt), so regularity is automatic
  and divisibility by F^k is the content.
- own: R_region.py on the REVIEW_2 actual-derivation field (not frozen), general profile, own normal solve
  (joint W30/W31 at F unit), formulas of region_I.md reproduced at:
  (3/2, 1) forced tie axial (H30 q^2, H41/H42/TP q^3 incl. C terms), also reflected (H41 sign);
  (5/3, 1) region-I tie both roots, orders 9 and 11 (stable), reflected order 9;
  (4/3, 3/4) ul leading both roots (K-dependent coefficients), orders 15, 18; K = 0 affine: 175/54 u^2 at q^16;
  (2, 10/7) u^2 leading both roots, orders 12, 14;
  forced strict (2, 3/2) and (5/4, 3/4) axial, general and K = 0.
- lane reruns identical: region_certificate review/lane/reflected (4-5 s), region_second (6 s).

Upgrade of REVIEW verdict 4 (unforced conic reduction) and verdict 3's missing item:
- R_euler.py: Euler combination built on eng.py rows with eng.D (own derivation), W31 in lane normalization
  (eng/t); support: (1,1,5),(2,0,6) the only minimal monomials on p>1, delta>0 (any omega_F; strict on delta=1),
  and (1,1,5) unique at p=1, 0<m<1; (1,1,5) part = -16 t x (c5 + d5); on the crossing -16 X u^5 (c - d) and
  -256 c d u^6 (c + d). Control with the eng normalization fails (support violated, different forms).
- R_smooth.py: own frozen chart, P and V units: weight-0 parts of all rows vanish (smooth conic exact), T column
  zero, W31 n-column -192 c d S^3, reduced 3x3 after W31 identical to fast.md, 4x4 det -32768 S^6 c^2 d^3 u^8;
  omega_F = 4: (W31, W30, H41) in (n, L, A) det -24576 S^6 c^2 d^3 u^6.
