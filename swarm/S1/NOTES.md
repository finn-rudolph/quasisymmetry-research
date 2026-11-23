Last updated 2026-11-23 10:03 by S1 (Claude Opus 5.5)

# S1 notes: physics behind the (AX) structure

Status: question answered; `result.md` written (10:03); stopping well inside the budget (11:55). No cluster jobs
submitted or running. Exploration lane, no bulletin (brief's special rules).

## Done (files in this directory; evidence words of rules/COMMON.md)
1. Dictionary (h0, g0, s0) <-> near-axis physics at the stellarator-symmetric crossing (`dictionary_check.py/.txt`,
   sympy exact from M71 Lemma 3's normal-form 3-jet): tau = g/2 - h (field-line torsion, free of k1, h1);
   Frenet-frame linearisations M_B = hK + tauJ, M_u = [[0,0],[2s,0]] (u is a pure Frenet shear of rate 2s);
   det(Hamiltonian flow of psi) = g v/4 = mu^2, mu = 2 pi (iota - N/M)/L (Boozer bookkeeping by hand);
   A^2 = g/v elongation; LS19 sigma equation at sigma = 0: sigma'_l = -2 A s; on s = 0 mu^2 = tau^2 - h^2.
   Bridge (section (6)): equals M23's near-axis variables (T = -h, nu = -mu, sigma'_M23 = 2As) and M40's Lemma 1
   (P'(0)) identically.
2. Explicit-field checks (`helical_check.py/.txt`, float64; `helical_line_check.py/.txt`, mpmath 30 digits): helical
   vacuum fields chi = z + Bessel harmonics, five helical axes (3 elliptic, 2 hyperbolic): kappa, torsion g/2 - h,
   tr(Poincare)/2 = cos(sqrt(gv) kappa L/2) (1e-10), a' = v/2 and U(x0) = 0 in line functions (1e-30).
3. Loci in physical variables (`loci_physical.py/.txt`): only tau = 0, A = 1, mu = 0 faces, s = 0 have meaning; the
   guard ratios -16, -8, -6, 8 are elongations A^2 = 4/5, 2/3, 3/5, 2 on s = 0 with no physical role found.
   First-order involution iota_1 (M23 K <-> M): (h:g:s) -> (-h : v : -s); algebra checked.
4. `involution_planes.py/.txt` (msolve via M68's m68lib, 48 fibres mod 65521): iota_1 is NOT a symmetry of the
   stage-9 escape locus D (images of D's g-planes: vdim 536 at 6/6; control h = s: 535) (CLAIM).
5. LS19 vacuum QA design at its crossings (`ls_qa_point.py/.txt`): iota0 = 0.4205 reproduced; (h0,g0,s0) =
   (0.342, 0.145, 0.951) and (-2.330, 2.672, -2.754): in D_ell, |s0| = O(1).
6. Literature (one web search): Rodriguez-Sengupta-Bhattacharjee 2021 (arXiv:2110.13703): weak QS without force balance
   solvable to all orders near the axis -> overdetermination = compatibility with current-free Maxwell (matches the
   project's Bochner origin of the genuine conditions).

## Dead ends / negative
- iota_1 as hidden symmetry of D: no (item 4). U10 lead weakened.
- No physical reading for the guard ratios, conics U13/U24, resonance sets, Galois data (result.md Sec. 2).
- A first dictionary_check with symbolic sqrt ran > 2 min, killed (own PID); fixed by truncated series.

## Next steps (detail in result.md Sec. 8)
Referee check of D1-D7; P1 = vacuum near-axis third order (M23's flow) as a reversible shooting problem; P3/P4 low
priority; put the dictionary table into the guide next to Statement AX.
