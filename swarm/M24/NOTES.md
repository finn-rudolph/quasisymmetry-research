# M24 notes (close the stellarator-symmetric vacuum case after M22 / X29)

**Status (16 Nov, 00:30, FINAL unless cluster results arrive):** see `result.md` (summary, evidence levels),
`theorem.md` (statements and proofs), `cluster/README.md` (jobs; all submitted by the orchestrator).
PROVED (hand proofs + symbolic checks): Theorems 0, 1, 2 ((P) + (B) [+ (R*)] => no stellarator-symmetric vacuum QS field
with nested tori about a closed axis; all hypotheses explicit); Lemma S / Propositions R1, R2 ("R(L) for all L" follows
from the single stage-9 statement (R*)); Lemma S' (unique continuation along a line); Lemma K; Lemma N; Lemma 1G with
Corollaries 1P, 3P (pressure analogue of M22's Lemma 1 / Corollary 3).
CLAIM (exact mod p): (R*) on 83 second jets (two primes); on the helical hypersurface with (h,s,omega) free for
a = 1, 2, 1/2, 5/3, -3 (two primes; a = 1 including its pivot loci); on the umbilic stratum h = 0 for the same a; off the
hypersurface at a = 1: branch L1 = 0, pivot locus and h = 0 done, branch L1 != 0 undecided (cluster A3).
B(9): exceptional axis points are complex (h = +-ik/2, r = h); pivot lines of the axis plane and the line a = 1, h = 0 unit.
OPEN: (P), (B), (R*) for all real second jets (cluster jobs pending; then characteristic zero); structural proofs of
(B) and (P).
NEXT STEPS for a successor: (1) read swarm/ORCH/cluster/JOBS.md for A1-A3, B1-B3 and M22's B_ahw; a non-unit answer
needs the elimination ideal in the parameters (real zeros?). (2) If B_ahw + B_h0_aw are unit at two primes, (B) holds
mod p for all a != 0, and Theorem 1 rests on (P) alone. (3) (P): no parametric route in sight; Lemma S' gives an ODE
formulation in four functions (result.md Sec. 4).

## Setting (as M22)
E: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; sigma(x,y,z) = (x,-y,-z), chi odd, u anti-invariant,
l = x-axis; normal form at a point of l: B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]],
Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]], s = (r+t)/2, F' = 2k, grad G = g(e_y - a e_z), W = 2kg.

## Round 1: the structural part of (R)  (hand proofs, now in theorem.md Sec. 3; machine-checked: lemmaS_check.py)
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

## Round 2: R*(9) parametric at a = 1, exact over Q (continued in Rounds 3, 5)
- rpar_build.py / rpar_core.py: X29's ParametricModel + W-line conditions, over Q, a = 1, (h, s, omega) free:
  52 equations / 17 active after 3.6 s; pseudo-elimination (pivots h^j and 2h^2 - hs - h + s + omega) gives a core
  of 24 equations in (h, s, omega; k3v1, k3v3, k4v2, k5v1), 48178 terms. Helicoid target at a = 1: Phi = 0, k3v3 = 0.
- The level-7 relation is  h L1(z) L2(z) k3v1 + B1(z) = 0  (z = k3v3; L1, L2 linear in z), and
  B1(0) = s * h * Phi * (68 terms): the strain and Phi appear as factors, as they must.

## Global structure of the theorem (written: theorem.md Sec. 4-6b)
- Definite transverse Hessian Q at the axis (L4's "regular axis"): dF ^ dG != 0 on the axis (X27 Lemma B), so the
  normalized witness u = grad F x grad G / W is automatically analytic and anti-invariant near the axis, and case
  (3) (dG = 0 on l) cannot occur: only (P) and (B) are needed. Killing u near the axis contradicts X27 Lemma C, or
  directly the maximum principle for Delta* (psi = -omega Psi).
- Degenerate Q allowed: analytic witness assumed; case (3) needs (R) = R*(9) + Lemma S; conclusion helicoid field,
  whose flux surfaces are cylinders: no tori. So in every case: NO such field (the symmetric alternative is empty).
- Exceptional loci: guards that are analytic functions on l not identically zero (a, k) are harmless; the umbilic
  stratum h = 0 can hold identically on l and must be covered by (P), (B), (R*) themselves.

## Plan (done: 1, 5; partly: 2, 3; (P): only job specs / remarks)
1. theorem.md. 2. R*(9) exact / cluster. 3. (B): cluster jobs for missing loci; structure. 4. (P). 5. Pressure Lemma 1.

## Round 3 (15 Nov, about 23:15-23:50): orchestrator's cluster results, pivot loci, (R*) on the hypersurface
- ORCH: B(9) on the axis plane a = 0, (h, omega) free, is NOT unit at both primes: exactly two points. Identified here:
  h = +- i/2, omega = h (i.e. r = h, t = -h; 4h^2 + k^2 = 0, W = 0): complex only. Check: line a = 0, h = 44909 (= i/2 mod
  65521), omega free: msolve -g 2 gives omega = 44909 with all kernel coordinates determined (runs/a0_hI.txt). ORCH's
  full basis at 32003 confirms omega - h and h^2 + 1/4. The theorem never uses a = 0 (theorem.md Sec. 4, remark 2).
- Pivot loci of that job (factors h and 5h - omega): lines a = 0, h = 0 (omega free) and a = 0, omega = 5h (h free):
  unit for both tests at 32003 (bline_probe.py with --relations; 1-2 s). Umbilic line a = 1, h = 0, omega free, all
  kernel coordinates free, no pivot guard: unit for both tests at 32003 (106 s, 322 s).
- (R*) sweep (rstar_sweep.py): 83 second jets (23 special + 20 random off + 40 random on the hypersurface, incl. a = 0
  and h = 0), p = 32003 and 65521: (R*) holds on all (off: no jet at all; on: both targets in the radical).
- Exact over Q at a = 1 (rpar_core.py, rpar_r1.py, rpar_branch.py, rpar_onphi.py): core 24 equations in
  (h,s,omega; z = k3v3, k3v1, k4v2, k5v1). chi_xxz = h^2 - h + r + 2 (no free variable), so target_xxz = -Phi;
  k chi_xxy - 2h(h^2+1) = 2z - (2h-1) Phi. Level-7 relation: h L1 L2 k3v1 + B1(z) = 0 with
  L1 = 8 h z + Phi (4r + 4h^2 - 1), B1(0) = s h Phi (68 terms); L1 divides the coefficients of k4v2, k5v1 in all other
  equations. On Phi = 0 EVERY core equation is divisible by z (exact), and the cofactor system with guards s, z, h,
  3h - s != 0 is the unit ideal mod 32003 (65 s): on the whole a = 1 hypersurface the only W-line jets with s != 0
  have z = 0, the helicoid value. Pivot loci on it: s = 3h (unit, with guard h) and h = 0 (unit): done mod 32003.
  Without the pivot guards the cofactor system is not unit (spurious solutions at h = 0 from the pseudo-elimination).
- The generated job Rs_hsw_a1 (cluster/gen_rstar.py --test xxy --onphi --pseudo all) is [1] in 106 s / 0.7 GB locally;
  batch for a = 1, 2, 1/2, -3, 5/3 at 65521 and 32003 running (runs/rstar_batch_xxy.txt).
- msolve must NOT be run under `ulimit -v` (it reserves virtual memory; it then exits silently with an empty answer).
- 4-parameter build over Q (a,h,s,omega): 56 equations, 23 active variables, 113658 terms in 79 s; M22's full
  pseudo-elimination blows up (3.7 M terms at the 9th pivot; stopped). gen_rstar.py --pseudo monomial avoids it.

## Round 4: pressure (theorem.md Sec. 8)
- Lemma 1G: M22's Lemma 1 for any divergence-free B with the parity structure (L'); conclusion c * kappa_l = 0,
  kappa_l = e_x.(B.grad)B/|B|^2. Vacuum: F'/(2F). Force balance: P'/F, P = p + F/2. With pressure the element of V(B)
  is v = u/a(p), a'/a = (C'-D)/C. Proposition 2P, Corollary 3P. Checked: lemma1g_check.py (ALL OK).

## Cluster status (orchestrator's messages, 15 Nov about 23:55)
- Submitted for this lane: A1 (a,h,s,omega free; phi and xxy) and A2 (h = 0) at 32003 and 65521; A3 at a = 1, 2, 1/2, -3;
  B1 (B_h0_aw), B2 (Bnp_h0_aw), B3 (B_ahw at 65521, Bnp_ahw at 32003). Results: swarm/ORCH/cluster/JOBS.md.
- B_ahw's pivot factors are ["h"] only: (B) for all a != 0 = B_ahw (a h != 0) + B1 (h = 0). No other pivot locus.
- Still running there: M22's B_h, B_a, B_hw, B_ahw (32003), the 65521 replicas, R_hsw; X29's two (P) models.
- Axis plane a = 0 (not needed by the theorem): B(9) fails only at omega = h, 4h^2 + 1 = 0 (ORCH's full basis at 32003:
  omega - h, h^2 + 1/4); prime 65521 and the alpha_z test pending there; my local check at 65521 agrees.

## Round 5 (15/16 Nov, about 23:50-00:30): (R*) at fixed a, local runs
- On the helical hypersurface, (h,s,omega) free, generated input (gen_rstar.py --test xxy --onphi --pseudo all): [1] for
  a = 1, 2, 1/2, 5/3 at 32003 and 65521 (runs/rstar_batch_xxy.txt). At a = 1 the pivot loci (s = 3h; h = 0) are unit
  too, so the a = 1 hypersurface is complete mod 32003.
- Off the hypersurface at a = 1, branch L1 = 0 (rpar_branch2.py, mod 32003), without the complex guard the reduced
  basis in (h, r = s + omega) is
      (h^2 + 1/4)^2,   (h^2 + 1/4)(r - h - 1/2),   (r - h)^2 - (r - h)/2 + (h^2 + 1/4)/2,
  with s free and (k3v1, k4v2, k5v1) free: the complex locus is 4h^2 + 1 = 0, r = h or r = h + 1/2, any t. With the
  guard 4h^2 + 1 the branch is empty (13 s).
- Branch L1 != 0 (rpar_offphi.py): the resultants N_ij = L1^e M_ij; six M_ij of degree 23-31 (z-degree 5-7) in
  (z, h, s, omega); msolve with the product guard: rc -11 after 535 s (first attempt without removing L1: 1.7 GB after
  12 min, stopped). No conclusion; cluster job A3 phi covers it.
- Four-parameter generator (monomial pivots): 361 s, 21 variables, 40 equations, 693126 terms, guards h, s.
- B(9) structure on (1,1,1,1,-1) over Q (show_b.py): linear in the non-Killing coordinates only at level 5.
- Bug to remember: `--pars -3,...` is rejected by argparse; use `--pars=-3,...`.
