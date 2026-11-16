# M24 notes (close the stellarator-symmetric vacuum case after M22 / X29)

**Status (15 Nov, 23:50):** working. New structural result for (R) (hand proof, to be written in theorem.md):
Lemma S + Proposition R1 below reduce "R(L) for all L" to ONE finite statement R*(9) at stage 9 (two level-3
identities). R*(9) confirmed on the slice (1,1,1,2,1) mod 32003; exact parametric elimination over Q in progress
(a = 1, (h,s,omega) free: core of 24 equations in 4 kernel variables built in 4 s).

## Setting (as M22)
E: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; sigma(x,y,z) = (x,-y,-z), chi odd, u anti-invariant,
l = x-axis; normal form at a point of l: B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]],
Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]], s = (r+t)/2, F' = 2k, grad G = g(e_y - a e_z), W = 2kg.

## Round 1: the structural part of (R)  (hand proofs; to be machine-checked)
- **Lemma S (rigidity of agreement with a G = 0 field).** chi_h harmonic with G_h = 0 and B_h not tangent to l;
  chi = chi_h + xi harmonic; u a smooth field with u(G) = 0, u perpendicular to l and non-zero on l. If xi = O(rho^m)
  on l with m >= 4, then xi = O(rho^(m+1)). Proof: the leading normal part of G is [G]_(m-2) = 2 (B_h0 . grad_perp)^2 xi_m,
  a HARMONIC polynomial of degree m-2 in (y,z) (xi_m is harmonic in (y,z)), and u(G) = 0 makes it a pure power
  gamma * lambda^(m-2) of the linear form lambda with kernel u0; a pure power of degree >= 2 of a real linear form is
  not harmonic, so both vanish, and (B_h0.grad_perp)^2 Re(c w^m) = m(m-1) Re(c beta^2 w^(m-2)) = 0 forces c = 0.
  Over C the argument fails only for isotropic u0 (a^2 + 1 = 0).
- **Proposition R1.** Stellarator-symmetric analytic solution, g = 0 on l (dG = 0 on l), and B restricted to l equal
  to the restriction of a helicoid field (B0(x) = v1/(x - x0) + v2, v1.v2 = 0): then chi IS that helicoid function.
  (xi odd, xi = O(rho^3); [G]_1 = 2 (B0.grad_perp)^2 xi_3 = g*lambda = 0 gives xi = O(rho^4); Lemma S; analyticity.)
- B0 is helicoidal on an interval iff it solves the ODE  B0'' = 2 |B0'|^2 B0' / (B0.B0')  (4-parameter solution
  family = the helicoid restrictions). In the normal form: chi_xxz = 2 (h^2 + k^2), chi_xxy = 2 h (h^2 + k^2) / k.
- So (R) for all L  <=  **R*(9)**: every real invariant stage-9 jet with W = 0 along the line (to visible order),
  s != 0, k != 0 has chi_xxz = 2(h^2+k^2) and chi_xxy = 2h(h^2+k^2)/k.   [then C7's theorem is not even needed]
- Check (hel_jet_check.py, mod 32003): on (1,1,1,2,1) the stage-9 W-line variety has chi = helicoid Taylor polynomial
  through degree 7 at random points (free: the witness's alpha(R) jet), strain 3/2.
- Hand facts: Hess_perp F = 2 B0' (x) B0' + 2 chi_(perp perp perp).B0 on l; with g = 0 and a != 0:
  Phi = 0 (rank one) <=> B0.B0'' = 2|B0'|^2 <=> chi_xxz = 2(h^2+k^2). Model confirms: chi_xxz = h^2 - h + r + 2 at
  a = k = 1 (no free variable), which equals 2(h^2+1) iff Phi = h^2 + h - r = 0.

## Round 2: R*(9) parametric, exact over Q (in progress)
- rpar_build.py / rpar_core.py: X29's ParametricModel + W-line conditions, over Q, a = 1, (h, s, omega) free:
  52 equations / 17 active after 3.6 s; pseudo-elimination (pivots h^j and 2h^2 - hs - h + s + omega) gives a core
  of 24 equations in (h, s, omega; k3v1, k3v3, k4v2, k5v1), 48178 terms. Helicoid target at a = 1: Phi = 0, k3v3 = 0.
- The level-7 relation is  h L1(z) L2(z) k3v1 + B1(z) = 0  (z = k3v3; L1, L2 linear in z), and
  B1(0) = s * h * Phi * (68 terms): the strain and Phi appear as factors, as they must.

## Global structure of the theorem (worked out; to be written)
- Definite transverse Hessian Q at the axis (L4's "regular axis"): dF ^ dG != 0 on the axis (X27 Lemma B), so the
  normalized witness u = grad F x grad G / W is automatically analytic and anti-invariant near the axis, and case
  (3) (dG = 0 on l) cannot occur: only (P) and (B) are needed. Killing u near the axis contradicts X27 Lemma C, or
  directly the maximum principle for Delta* (psi = -omega Psi).
- Degenerate Q allowed: analytic witness assumed; case (3) needs (R) = R*(9) + Lemma S; conclusion helicoid field,
  whose flux surfaces are cylinders: no tori. So in every case: NO such field (the symmetric alternative is empty).
- Exceptional loci: guards that are analytic functions on l not identically zero (a, k) are harmless; the umbilic
  stratum h = 0 can hold identically on l and must be covered by (P), (B), (R*) themselves.

## Plan
1. theorem.md (setting, Lemma S, Prop R1, R*(9), the theorem and its proof, gaps).
2. R*(9): finish the exact elimination at a = 1, then a free; else cluster jobs.
3. (B): cluster jobs for missing loci; structure.  4. (P): cluster job specs.  5. Pressure Lemma 1.
