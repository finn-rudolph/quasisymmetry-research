STATUS 16:20 | now: independent checks of the linear rows with sources (direct Euclidean strain) and of the repeated-block minor behind deg 37 | since last: shells.md §§1-2 verified (exact + 30-40 digit numerics): profile ODEs, root parametrization, closure, return angle (3), dTheta/de>0, de/dpsi!=0, I'=0 along flow; hand re-derivation of row sources, (6), g_c, the 88-14=74 order count, return.md (2)-(5) and both cases | next: line.md J_c geometry, closing example, result.md

# M186 notes (review of M181 referee additions at j = infinity)

## Done
- checks/shell_family.py(.txt), checks/closure_flow.py(.txt): shells.md "Reduction", "closed family", return angle. All claims reproduce.
  A2: the three normalized ODEs; A4: K'=0,(aP)'=0 forces K^2=-3; B1: Theta(e) increasing on a grid; B3: de/dpsi != 0;
  closure_flow: I constant along the profile flow to 1e-39 also off closure; dTheta/dpsi ~ -6.3 at e=1/2.
  (The "closure defect 5e-12" line of shell_family.txt is odefun's default tolerance, superseded by closure_flow.txt.)
- By hand (to be written in result.md): (1)-(2) of line.md; sources Q sigma, -omega sigma, 0, f sigma/2 from the strain
  contractions; commuted sources (4); D^2 sigma coefficient = (Q/c) g_c; (6); V-minor = binomial minor 1 * (-DC)^18 * 2 W_c;
  order count 40+48-14 = 74; return.md first-power inverse (3), (4), (5), Case 1/2 exponents; weighted (M1),(M3),(M4) with h=0.

## Dead ends / cautions
- rows_direct.py first version (generic sympy Functions + quartic psi) ran > 10 min with no output; rewritten with explicit polynomials.
