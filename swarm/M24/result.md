# M24 result: the stellarator-symmetric vacuum case after M22 / X29

Status (16 Nov 2026): **the implication is proved, (R) for all stages is reduced to one finite statement by a hand
lemma, the pressure analogue of the propagation lemma is proved; the three finite statements themselves are still
decided on samples only.** No non-symmetric field, formal solution or torus was constructed, and no unconditional
non-existence theorem is claimed. Proofs: `theorem.md`. Working history: `NOTES.md`. Cluster jobs: `cluster/README.md`.

Setting and notation as in M22 / X27 / X29 (`theorem.md`, Section 1): E = {Delta chi = 0, div u = 0, [u, grad chi] = 0,
u.grad chi = 1}, B = grad chi, sigma = rotation by pi about the line l, chi odd, u anti-invariant; second jet
(a,h,k,r,t) at a point of l, s = (r+t)/2 the strain on l, W = 2kg, Phi = a h^2 - k(r - h).

## 1. What is proved here (LEMMA level: hand proofs in theorem.md, exact symbolic checks)

| Statement | Where | Check |
|---|---|---|
| **Theorem 1.** Vacuum field, C^2 normalised witness, closed axis with DEFINITE transverse Hessian of the flux function, stellarator symmetric: (P) + (B) => contradiction (no such field). (R) is not needed (dG != 0 at the crossing); the witness is automatically analytic and anti-invariant near the axis. | theorem.md Sec. 5 | - |
| **Theorem 2.** The same without any assumption on the Hessian (analytic witness, axis a strict extremum set of psi): (P) + (B) + (R*) => contradiction. | Sec. 6 | - |
| **Theorem 0** (local form, replaces M22's conditional theorem). Analytic stellarator-symmetric solution of E near a segment of l with F' not identically 0 and u x B not identically 0 on it: (P) + (B) + (R*) => u Killing, or B a helicoid field d phi + c Z. | Sec. 6b | - |
| **Lemma S.** chi_h harmonic with G_h = 0, chi = chi_h + xi harmonic, u(G) = 0 with u not tangent to l: xi = O(rho^m), m >= 4 => xi = O(rho^(m+1)). (The leading normal part of G is harmonic and, by u(G) = 0, a pure power of one real linear form.) | Sec. 3 | lemmaS_check.py A, C |
| **Proposition R1 / R2.** dG = 0 on l and B restricted to l helicoidal => B is that helicoid field. With (R*): dG = 0 on l and s not identically 0 => B = grad(d phi + c Z), G = 0. So "R(L) for all L" is replaced by the single stage-9 statement (R*). | Sec. 3 | lemmaS_check.py A, D |
| **Lemma S'.** Two vacuum fields with T = det(grad F, grad G, grad H) = 0 and W != 0 on a line transversal to u and B which agree to order 4 along the line coincide. A stellarator-symmetric QS field with W != 0 on l is determined by the two complex functions c_1(x), c_3(x). | Sec. 3 | lemmaS_check.py B, C |
| **Lemma Phi.** For an invariant jet with g = 0, a != 0: chi_xxz - 2(h^2+k^2) = -Phi/a. So the first equation of (R*) is M22's helical hypersurface. | Sec. 4 | parametric model, a free |
| **Lemma K.** A Killing witness near a closed axis forces Delta^* psi = 0 in the meridional plane: no extremum of psi on the axis (no nested tori), without any hypothesis on Q or on the density of field lines. | Sec. 3b | - |
| **Lemma N.** Definite Q => W != 0 on the axis; on {W != 0} the normalised witness is grad F x grad G / W (analytic, anti-invariant). | Sec. 3b | - |
| **Lemma 1G, Corollary 1P, Proposition 2P, Corollary 3P** (pressure). M22's Lemma 1 for ANY divergence-free B with the parity structure of the line: S_v = O(rho^n), n >= 2, v in V(B) => v = Killing + c(x) eta^(n+1) e_x + ..., and c * (e_x.(B.grad)B) = 0. Vacuum: F'. Force balance: P' with P = p + |B|^2/2. For a QS equilibrium with C != 0: v = u/a(p) is in V(B); S_v = O(rho^2) on l and P not constant on l => u = a(p) K, K Killing (analytic case). | Sec. 8 | lemma1g_check.py |

The three finite statements, in the form the theorems use (theorem.md, Section 4; all for REAL invariant jets):
- (P): no stage-11 jet with s != 0 and W != 0;
- (B): a != 0, k != 0, zero strain along the line (x-order <= 6) at stage 9 => alpha_y = alpha_z = 0;
- (R*): k != 0, s != 0, W = 0 along the line (x-order <= 5) at stage 9 => chi_xxz = 2(h^2+k^2), k chi_xxy = 2h(h^2+k^2).

How the hypotheses and special loci are covered (theorem.md Sec. 4 remarks, Sec. 5, 6):
- Analyticity: automatic in Theorem 1 (u = grad F x grad G / W near the axis), assumed in Theorem 2.
- F' = 0: never needed (grad F != 0 on a closed axis, X27 Lemma A; so k != 0 on a dense subset of the line).
- The axis crossing a = 0: an isolated point of the line; (B) is applied on the complement and alpha is continuous. This
  matters: over C, B(9) FAILS on the axis plane (cluster), exactly at h = +-ik/2, r = h, with no real points.
- dG = 0 on the line: impossible for definite Q (Theorem 1); otherwise case (3) of Theorem 2, closed by (R*).
- Loci that can hold identically along a line (h = 0, pivot factors): must be covered by the statements themselves.
  For (B) the only pivot factor of the full job B_ahw is h (orchestrator), so (B) = B_ahw + the h = 0 job.
- Real versus complex: all three statements have complex exceptions (M18's quadric; 4h^2 + k^2 = 0 for R and B).

## 2. (R): the reduction, and the evidence for (R*)

Why (R*) suffices. If g = 0 on l and s != 0, (R*) at the points of l says B0'' = 2|B0'|^2 B0'/(B0.B0'), whose solutions are
exactly the restrictions v1/(x - x0) + v2 of helicoid fields; then xi = chi - chi_hel is odd with grad xi = 0 on l, so
xi = O(rho^3); g = 0 kills the cubic harmonic part; Lemma S kills every higher order. No stage beyond 9 is needed, and
C7's classification of G = 0 fields is not needed either.

Evidence for (R*) (CLAIM level: exact mod p; exact over Q where stated):
- 83 fixed second jets (M22's special ones and seeded random ones: 30 off the helical hypersurface, 53 on it, of
  which 16 have a = 0, h = r and 12 have h = 0, r = 0), stage 9, at p = 32003 AND 65521: off the hypersurface no jet
  at all (M22's R(9)), on it both targets lie in the radical of the ideal (msolve, Rabinowitsch). `rstar_sweep.py`,
  `runs/rstar_sweep_L9_p{32003,65521}_seed1.{txt,json}`.
- Random points of the stage-9 variety on (1,1,1,2,1): chi equals the Taylor polynomial of the helicoid function of
  (h,k) in degrees 1..7 (all levels that stage 9 determines); the free coordinates are the jet of the witness's
  arbitrary function alpha(R). `hel_jet_check.py`.
- Exact over Q, a = k = 1, (h, s, omega) free (`rpar_core.py`, `rpar_r1.py`, `rpar_branch.py`, `rpar_onphi.py`): the
  pseudo-eliminated core has 24 equations in (z, k3v1, k4v2, k5v1), z = k3v3. chi_xxz = h^2 - h + r + 2 with no free
  variable, so chi_xxz - 2(h^2+1) = -Phi; k chi_xxy - 2h(h^2+1) = 2z - (2h - 1) Phi. The first compatibility
  condition (level 7) is  h L1 L2 k3v1 + B1(z) = 0  with  L1 = 8 h z + Phi (4r + 4h^2 - 1)  and  B1(0) = s h Phi (...):
  the strain and Phi are explicit factors. L1 divides the coefficients of k4v2 and k5v1 in all other equations. ON
  Phi = 0 EVERY CORE EQUATION IS DIVISIBLE BY z, the helicoid value being z = 0.
- The whole helical hypersurface at a = 1, (h, s) free (mod p): the system of cofactors (core equations / z on Phi = 0)
  with the guards s, z, h, 3h - s != 0 is the unit ideal at 32003 (65 s); the pivot loci s = 3h and h = 0 on the
  hypersurface are unit as well. So at a = 1 every stage-9 jet with W = 0 along the line, s != 0 and Phi = 0 has the
  helicoid chi_xxy, for ALL (h, s) in the algebraic closure of F_32003 (no complex exception on the hypersurface).
- The generated cluster-type input (`cluster/gen_rstar.py --test xxy --onphi --pseudo all`, (h, s, omega) free, guards
  h and the second pivot factor) is [1] for a = 1, 2, 1/2, 5/3, -3 at BOTH primes 32003 and 65521 (105-250 s, 0.7 GB
  each; `rstar_batch.sh`, `runs/rstar_batch_xxy.txt`).
- The umbilic stratum h = 0, (s, omega) free, no pivot guard: both tests (no jet off r = 0; helicoid chi_xxy on r = 0)
  are [1] for a = 1, 2, 1/2, -3, 5/3 at both primes (`runs/rstar_h0_batch.txt`). With a free as well ((a, s, omega) free,
  22 variables, 71729 terms; guards a, s): the helicoid test on r = 0 is [1] at 32003 and 65521 (0.2-0.5 s); the test
  off r = 0 timed out locally (1100 s, 3.2 GB): no conclusion, cluster job A2 (`runs/rstar_h0_asw.txt`).
- Off the hypersurface at a = 1, (h, s, omega) free, mod 32003 (`rpar_branch2.py`, `rpar_offphi.py`): the branch L1 = 0
  has exactly the exceptional set 4h^2 + 1 = 0, r = h or r = h + 1/2, t arbitrary (reduced basis: (h^2+1/4)^2,
  (h^2+1/4)(r-h-1/2), (r-h)^2 - (r-h)/2 + (h^2+1/4)/2): M22's complex locus, with its equations; with the guard 4h^2 + 1 != 0 the branch is
  empty (unit ideal, 13 s). The branch L1 != 0 was reduced to 6 polynomials M_j(z; h, s, omega) of degree 23-31
  (resultants in k3v1 after eliminating k4v2, with the factor L1 removed); msolve crashed on them (rc -11 after 535 s):
  NO conclusion locally; this is the cluster job A3. The pivot locus 2h^2 - hs - h + s + omega = 0 off the hypersurface
  (guards s, Phi, 4h^2+1, h): unit (330 s, 1.3 GB; `runs/rstar_pivlocus_phi.txt`). So at a = 1 the only part of (R*) not
  decided locally mod 32003 is the branch L1 != 0 off the hypersurface with h (2h^2 - hs - h + s + omega) != 0.
- Off the hypersurface otherwise: M22's results (40 second jets exact over Q; planes over small fields; cluster: the
  (h,r)-plane at a = k = t = 1 has only the complex exceptions 4h^2 + 1 = 0).
- The four-parameter input (a, h, s, omega free; `--pseudo monomial`) generates locally in 6 minutes: 21 variables,
  40 equations, 693126 terms, pivot guards h and s. The on-hypersurface test on it was stopped locally at 2.75 GB
  (no conclusion; `runs/rstar_ahsw_xxy_local.txt`): cluster jobs A1, A2 (submitted).
- NOT done: (R*) with all four parameters free, and any characteristic-zero parametric certificate.

## 3. (B): status

- M22: B(9) on 54 zero-strain second jets (46 at two primes), exact over Q on 5 axis-type slices, two lines over
  F_1009. B(7) is false.
- Cluster (orchestrator, 15/16 Nov): on the axis plane a = 0 with (h, omega) free B(9) is NOT unit, at both primes, with
  and without pseudo-elimination: exactly two exceptional second jets for the alpha_y test. Identified (this lane,
  confirmed by the orchestrator's full basis at 32003: omega - h, h^2 + 1/4): h = +- i k/2, r = omega = h, t = -h, i.e.
  4h^2 + k^2 = 0 on the hypersurface h = r (W = 0). Complex only. Local check at 65521 (i/2 = 44909): the line a = 0,
  h = 44909, omega free is non-unit exactly at omega = 44909 (`bline_probe.py`, `runs/a0_hI.txt`).
- Pivot loci of that job (h and 5h - omega): both lines unit for both tests at 32003 (`bline_probe.py`).
- The umbilic line a = 1, h = 0, omega free, all kernel coordinates free, no guard: unit for both tests at 32003.
- The full job B_ahw (a, h, omega free, chart a != 0) has the single pivot factor h (orchestrator). So
  "(B) for all second jets with a != 0, mod p" = B_ahw + B_h0_aw (h = 0), both submitted, results pending.
- For the theorems the axis plane is irrelevant (theorem.md Sec. 4, remark 2). If B_ahw or B_h0_aw is non-unit, the
  elimination ideal in the parameters decides; a real exceptional CURVE of second jets would be the jet curve of a
  candidate zero-line-strain solution and would have to be followed to higher stages.
- Is B(9) linear-algebraic in the Killing 2-jet (question in the brief)? No. On (1,1,1,1,-1), exactly over Q
  (`show_b.py`): only the first hidden condition (level 5) is linear in the non-Killing coordinates,
  8 k3v0 k3v1 + 48 k3v0 k3v3 - 12 k3v1 + 12 k3v3 = 0 (k3v1 = -alpha_y/2, k3v3 = alpha_z/2, k3v0 the Killing-potential
  coordinate); the level-6 conditions are already quadratic in (k3v1, k3v3) and involve the level-4 non-Killing
  coordinates (k4v1, k4v2) linearly; at level 9 the degrees are 4-5 in (k3v1, k3v3), 2 in (k4v1, k4v2) and up to 8 in
  k3v0. The parametric problem therefore has 4 unknowns and 8 parameters (a, h, omega; k3v0, k4v0, k5v0, k6v0, k7v0):
  this, not the number of variables, is why it is heavy (M22's runs with the Killing-potential coordinates
  specialised took seconds). On a = 0 the exceptional set in these 8 parameters is the pair of complex points above.
- No structural proof of (B) was found. What was tried: the n = 1 analogue of Lemma 1 (the leading part of u - K is not
  c eta^2 e_x, which parity forbids, but the turning of the osculating Killing field); Lemma S' with a symmetric
  comparison field (needs u0 affine, which is the claim); the level-set formulation of M20 (Codazzi is inhomogeneous).

## 4. (P): status, and what a proof needs

Unchanged from X29: exact over Q on one second jet, mod p on 7 slices and one line, two parameter models on the
cluster. The full statement has four parameters at stage 11; X29's one-parameter line already has 229159 terms, so a
brute-force parametric run is out of reach. Theorem 1 needs (P) only for second jets with W != 0 arbitrarily close to
axis-type jets (a = 0, Q = diag(h - t, r - h) definite), but that is still an open set of second jets.
Two remarks that may help a future attempt:
- Lemma S' turns the invariant problem into an overdetermined system of ordinary differential equations along l for
  four real functions (c_1, c_3): chi is determined by them, u = grad F x grad G / W, and the conditions are the normal
  Taylor coefficients T_3, T_5, ... of T = det(grad F, grad G, grad H) (T_1 = 0 determines c_5, T_(2j+1) = 0 gives 2j
  real conditions and determines c_(2j+5)). This has 4 unknown functions instead of a number of kernel coordinates
  growing quadratically with the stage.
- A parametric certificate for (P) with guards must be completed on each guard locus by the corresponding statement
  WITH line conditions (as (B) and (R*) do for s = 0 and g = 0): theorem.md Sec. 4, remark 3.

## 5. Pressure (task 5)

Lemma 1G / Corollaries 1P, 3P / Proposition 2P (theorem.md Sec. 8): for a QS equilibrium with C != 0, stellarator
symmetric, analytic, with total pressure P = p + |B|^2/2 not constant on l (automatic at an axis crossing): if the
strain of u/a(p) vanishes to second order on l, then u = a(p) K with K Killing. The base case and the pointwise
statement with pressure are X32's (stage 12, undecided); the dG = 0 alternative with pressure was not examined.

## 6. What remains open
1. (P), (B), (R*) for all real second jets: parametric answers (cluster), then characteristic zero.
2. A structural proof of (B) and of (P).
3. With pressure: the finite statements, and the analogue of Lemma S (the linearised equilibrium operator is not
   elliptic: pressure-profile modes are pure powers of the linear form vanishing on B0, to be played against u0).

## Evidence levels
| Statement | Level |
|---|---|
| Theorems 1, 2 (implications), Lemmas S, S', H, K, N, ODE, Propositions R1, R2 | LEMMA: hand proofs; expansions checked symbolically |
| Lemma 1G, Cor. 1P, Prop. 2P, Cor. 3P | LEMMA: hand proof + exact symbolic check |
| (R*) on 83 second jets, two primes | CLAIM: exact mod p |
| (R*) on the whole helical hypersurface at a = 1 (and the other a of the batch), pivot loci included at a = 1 | CLAIM: exact mod p |
| Structure of the a = 1 core (level-7 relation, divisibility by z on Phi = 0) | exact over Q (python-flint) |
| Exceptional axis jets of B(9) are h = +-ik/2, r = h | CLAIM: exact mod p (cluster basis at 32003, local at 65521) |
| B(9) on the pivot lines of the axis plane and on the line a = 1, h = 0 | CLAIM: exact mod 32003 |
| (P), (B), (R*) for all real second jets | OPEN (cluster jobs submitted) |

## Files (swarm/M24/)
theorem.md, result.md, NOTES.md, cluster/README.md, cluster/gen_rstar.py (generator for the (R*) jobs);
lemmaS_check.py, lemma1g_check.py (symbolic checks; logs runs/lemmaS_check.txt, runs/lemma1g_check.txt);
hel_jet_check.py, rstar_sweep.py, rstar_batch.sh ((R*) on fixed second jets / fixed a);
rpar_build.py, rpar_core.py, rlib.py, rpar_look.py, rpar_r1.py, rpar_branch.py, rpar_onphi.py, rpar_onphi_solve.py,
rpar_offphi.py (parametric core at a = 1, over Q and mod p); bline_probe.py (B(9) on lines, with affine relations);
show_w.py, show_w2.py (the fixed-slice W-line equations, level by level).
Reproduce the central checks:
    SW_TIMEOUT=3000 swarm/sw run M24 swarm/M24/lemmaS_check.py      # Lemma S, S', H, ODE (about 25 min; Part A alone 1 min)
    swarm/sw run M24 swarm/M24/lemma1g_check.py                     # Lemma 1G (1.5 min)
    swarm/sw run M24 swarm/M24/rstar_sweep.py 9 32003 1 20 40       # (R*) on 83 second jets (2 min)
    swarm/M24/rstar_batch.sh xxy "1 2 1/2 5/3 -3" "32003 65521"     # (R*) on the helical hypersurface, fixed a (2-4 min each)
    # the a = 1 core over Q and its structure (the two JSON cores are not kept; 10 s to rebuild):
    swarm/sw run M24 swarm/M24/rpar_core.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega --prime 0 --tag core_hsw
    swarm/sw run M24 swarm/M24/rpar_r1.py     swarm/M24/runs/core_hsw_p0_L9.json     # level-7 relation, factors
    swarm/sw run M24 swarm/M24/rpar_onphi.py  swarm/M24/runs/core_hsw_p0_L9.json     # divisibility by z on Phi = 0
    swarm/sw run M24 swarm/M24/rpar_onphi_solve.py 32003 s,z,h,piv                   # cofactor system: [1]
    swarm/sw run M24 swarm/M24/rpar_core.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega --prime 32003 --tag core_hsw
    swarm/sw run M24 swarm/M24/rpar_branch2.py swarm/M24/runs/core_hsw_p32003_L9.json 32003 c   # branch L1 = 0: [1]
    swarm/sw run M24 swarm/M24/bline_probe.py --pars 0,44909,1,1,-1 --free omega --prime 65521 --tag a0_hI --g 2   # B(9) axis point
