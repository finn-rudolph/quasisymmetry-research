STATUS 17:06 | now: final consistency pass on result.md, then return | since last: result.md complete; iso2d (joining-jet identities and degrees 16/37 on an exact local isodynamic field, two primes) and example_linear (closing example's leading coefficient from linearized Grad-Shafranov, exact) both pass; Volterra remainder of the example re-derived by hand; X155 section 4 hypotheses checked for line.md's use | next: sync and final message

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
- checks/generic2d.py (two primes, two seeds): own derivation on a generic cubic psi. Nine columns deg 16/37 with ratio 1; V-entry degrees
  (i+2,i,i) and tops; eight columns in X155 coordinates: row orders, deg 21, a21 = a16 det(M_f)^2 J^2 I'^5 d (ratio +1); six columns
  (y,d,u,e,s,w): deg 14, a14 = a16 G, G = (T F + A m F^2)/I' (ratio +1)  -> Lemma A of result.md section 5.1; transport orders.
- checks/fixed_mode_degrees.py: degree table of the weighted fixed-mode estimate matches M181 review/check.txt.
- checks/iso2d.py (two primes): exact local isodynamic field. H=0, chi=0, g=eta t, Shat=-2(1+eta)t, p_u=2g, beta=rho P/b, Jc/Q=2P/b^2,
  j_u, c_u=0, k/G, X x, omega+C, g_c formulas all True; eight-column determinant identically 0 (w column vanishes); nine columns 16/37, ratio 1.
- checks/example_linear.py: closing example. ahat = a + eps psi^m, linearized G-S with Cauchy data on the join (does not use the normal-flow
  system (4)). |B|^2-1 = -eps (2K0-a0P0)/((m+1)(rho_J^2-a0)^2) s^(m+1) + O(s^(m+2)), no lower terms. Exact, m=1,2,3, two base points.
- By hand, second pass: Volterra remainder of the example (L(t) linear, different strip splitting per Neumann term); X155 section 4 applies to
  a37 (finite order incl. C^18 transversally; loss is a power of F, not N); section 5.1 (star) and Case 1 exponents; section 5.2 relation
  with row 8 (row 7 would do) and the Wronskian.

## Simplifications found (CLAIM, internally checked; result.md section 5)
- 5.1: with h=0 the first six rows give |G||W| <= C Lambda^-1 d^-2 H_5 |W| + C d^-1 E_n; Case 1 of return.md without the degree-21 polynomial,
  the slow factor or Lemma 5.
- 5.2: W_c is the Wronskian of (1, J, g_c + J^2); three points on a meridian replace the degree-37 polynomial when a(0) != 0.

## Dead ends / cautions (continued)
- example_linear.py first version: MemoryError at 2 GB (sympy expand of an untruncated substitution). Rewritten with truncated ring arithmetic.
- eight_indep.py: Z-translation-invariant references are degenerate for the eight-column determinant (identically 0). Do not use them to test deg 21.
- The line "a16(full)" in eight_indep.txt is not a test of Lemma 6 (columns not in X155 coordinates).
