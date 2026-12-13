STATUS 16:36 | now: generic (non-symmetric) 2D-series control of the 8- and 9-column polynomials, then result.md | since last: rows with sources verified against the strain equations (rows_direct); repeated-block minor exact (vblock_minor); J_c==0 on join iff outer pairing B.K_+ = 0 (jc_geometry); independent reimplementation reproduces deg 16 / deg 37 / top coefficients at 3 samples (nine_indep); Nishida statement read in source | next: write result.md

# M186 notes (review of M181 referee additions at j = infinity)

## Done
- checks/shell_family.py(.txt), checks/closure_flow.py(.txt): shells.md "Reduction", "closed family", return angle. All claims reproduce.
  A2: the three normalized ODEs; A4: K'=0,(aP)'=0 forces K^2=-3; B1: Theta(e) increasing on a grid; B3: de/dpsi != 0;
  closure_flow: I constant along the profile flow to 1e-39 also off closure; dTheta/dpsi ~ -6.3 at e=1/2.
  (The "closure defect 5e-12" line of shell_family.txt is odefun's default tolerance, superseded by closure_flow.txt.)
- By hand (to be written in result.md): (1)-(2) of line.md; sources Q sigma, -omega sigma, 0, f sigma/2 from the strain
  contractions; commuted sources (4); D^2 sigma coefficient = (Q/c) g_c; (6); V-minor = binomial minor 1 * (-DC)^18 * 2 W_c;
  order count 40+48-14 = 74; return.md first-power inverse (3), (4), (5), Case 1/2 exponents; weighted (M1),(M3),(M4) with h=0.

- checks/rows_direct.py: X155 (12) + sources (Q sigma, -omega sigma, 0, f sigma/2) are fixed combinations of the 4 strain/divergence
  equations (exact, generic 2D reference); brackets; (6) of line.md.
- checks/vblock_minor.py: all 84 3x3 minors obey the degree bound; rows (6,7,8): top coeff = (-C)^18 q^3 2W exactly; 88-14=74.
- checks/jc_geometry.py: N(x) = rho G^5 J_c cubic; J_c==0 on the join iff zeta = -1/A (Phi=1), zeta' = -P/A, i.e. iff B.K_+ = 0 on T_0.
- checks/nine_variant.py: referee's nine.py reproduces; second sample passes (shares referee code).
- checks/nine_indep.py: own derivation from rows_direct rows + bracket only. deg 16 / deg 37, a37/pred = 1, a16 = J^2 I' det(L M_f^i),
  X155 unsimplified fast row == (18), at three Z-translation-invariant samples.
- checks/eight_indep.py: on Z-translation-invariant references the 8-column determinant is identically 0 AND the exact slow factor d = 0
  (H != 0).  Consistent with the product formula; such samples are degenerate (separated solutions e^{kappa Z} exist for every D), so they
  cannot test deg 21.  The referee's nine.py sample is of this class -> generic 2D control in checks/generic2d.py.
- Baouendi-Goulaouic JEDP 1977 section 1 read (scanned pdf): Nishida's theorem with real t in [-T,T], hypotheses (1),(2) as used in shells.md.

## Dead ends / cautions
- rows_direct.py first version (generic sympy Functions + quartic psi) ran > 10 min with no output; rewritten with explicit polynomials.
