# M26 notes: the stellarator-symmetric vacuum theorem, written out and audited

**Status (16 Nov, 11:45 workstation time): FINISHED.** Document `stellarator_vacuum.tex` (34 pages, compiles with
`latexmk -pdf`): all proofs written out, evidence tables, "what is not proved", audit report, smallest computations,
pressure part, appendices. Independent checks c01-c08 ALL OK. New evidence for the statement (S0) that the audit found
missing. `result.md` written. The theorem remains CONDITIONAL on the finite statements.

## RESUME HERE (only if someone continues this lane)
1. Cluster answers to fold into Section 11 of the tex and into `result.md`: U3, AX, Z1/Z3, ZU, ZE, G1/G2 (M25); A1-A3
   (M24); B_ahw (M22); this lane's J1/J2 (`cluster/README.md`); the stage-10 guard list of job UP (ASK posted).
2. M27's Lemma F (`swarm/M27/theorem.md`, posted 11:36) is NOT audited. To audit it one must first re-derive M25's
   level-1 and level-3 line polynomials (R1, T11, D11) independently; c08 agrees with the stated formula of M25's
   Prop. 4 (b) (R1 at zero strain) on one slice, nothing more.
3. The exact-Q two-parameter (S0) attempt (`audit/s0_exactQ.py param 1 <dir>`, Singular over Q) did not finish here.
4. Compile: copy the tex to a scratch dir, `latexmk -pdf`. Build products are not committed.

## Dependency graph (final form; names as in the tex)

Notation: E = {Lap chi = 0, div u = 0, [u,B] = 0, u.B = 1}, B = grad chi; F = |B|^2, G = B(F), H = B(G),
W = det(grad F, grad G, B); S_u = sym Du; psi with grad psi = B x u; sigma = rotation by pi about l (x-axis).
On l: b = |B0|, e_par = B0/b, e_perp = e_par x e_x; k = b'/b, h = e_perp.B0'/b, a = b u0.e_perp, s = b S_u(e_x,e_perp),
g = e_perp.grad G / b^3; W = 2kg b^6. Normal form at a point: B0 = e_z, u0 = (0,a,1),
Hess chi = [[0,h,k],[h,0,0],[k,0,0]], Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]], s = (r+t)/2.

THEOREMS
- Thm 0 (local): setting (Sigma) [vacuum B, smooth normalised witness u, stellarator-symmetric near a segment I of l,
  B != 0 on I], F not constant on I, u x B not identically 0 on I. (P_G)+(U)+(S)+(S0)+(R*) => (i) a Killing normalised
  witness K with u = K on closure{W != 0}, or (ii) B helicoid (G = W = 0). If W not identically 0 on I: (i), needing only
  (P_G)+(U)+(S).   [M24 Thm 0 + M25 Thm L + A1 + A3]
- Thm A (elliptic axis): closed C^2 axis Gamma, vacuum B, C^2 normalised witness u with u x B = 0 on Gamma, DEFINITE
  transverse Hessian of psi on Gamma, sigma_* B = -B, sigma(Gamma) = Gamma. (P_G)+(U)+(S) => contradiction.
- Thm B (degenerate axis allowed): same with u smooth and the flux surfaces regular and nested about Gamma
  (psi != psi(Gamma), grad psi != 0 off Gamma); (P_G)+(U)+(S)+(S0)+(R*) => contradiction. Variant (= M24 Thm 2):
  u analytic and anti-invariant, Gamma a strict local extremum set of psi.
- Cor C: weak witness (div u = 0, B x u = grad psi, u(F) = 0), smooth up to the axis, C = u.B constant on the flux
  surfaces, and (elliptic axis or C != 0 on Gamma) => Thm A / B apply to u/C.

LEMMAS (statement | hypotheses | source | status in the chain | my audit)
- Lemma id / Cor uF: u(F) = B(u.B) + B.[u,B] (curl-free B); u(F) = u(G) = u(H) = 0, S_u B = 0 | any C^1 u | M18 L1(a), M22 (I1) | hand | ok, c01
- Lemma unique: grad F x grad G = W u; on {W != 0} u = grad F x grad G / W analytic, unique, anti-invariant | E | M24 N(b), M25 L1 | hand | ok (one vector identity)
- Lemma VB (M22 Lemma 0): (F1) [v,B] = grad f, (F2) Lap f = 0, (F3) v(F) = 2B(f) on V(B) | chi harmonic | M22 | accepted | ok, c01
- Prop boozer / Lemma norm: Boozer => weak witness with C = M G0; weak => normalised iff C != 0 and u(C) = 0 | vacuum | L4 V2 | hand | ok
- Lemma Cnonzero: C != 0 on an ELLIPTIC axis | weak witness C^1, psi C^2, C constant on flux surfaces, closed axis | L4 Lemma 2 / X10 Thm 3 | accepted | ok; needs definite Q (A4)
- Lemma A (X27): theta, F constant on Gamma, grad F = 2 F0 kappa != 0 | [u,B] = 0, u(F) = 0, u = theta B on closed Gamma | "in outline" | full proof written, ok
- Lemma B (X27): grad G = -(theta sqrt F0)^(-1) Q J grad F | + grad psi = B x u | outline | full proof, ok, c02 (sign fixed)
- Lemma N (M24): W = -theta^(-1) (J grad F).Q(J grad F) on Gamma; Q definite => W != 0 | accepted | ok, c02
- Lemma K (M24): Killing witness near a closed axis => rotation, Delta* psi = 0, no strict extremum | accepted | ok, c02
- Lemma rank (new; special case of X10 Thm 4): regular nested flux surfaces about a closed axis => W not identically 0 | self-contained proof
- Lemma linefn / nf / third: line functions, normal form, grad G = g(e_y - a e_z), W = 2kg, H = -ag;
  2a chi_xxz = 2a(h^2+2k^2) + 2k(r-h) + (1+a^2)g; a = 0: g = 2k(h-r), Hess psi = diag(h-t, r-h, 0); k' = chi_xxz + h^2 - k^2,
  a' = t - h + ka, (E0) | X27, M22 Prop 6(a), M24 Lemma Phi, X29 Lemma A, M25 Lemma 3(c) | outline | hand proofs written, c05
- Lemma prop (M22 Lemma 1): S_v = O(rho^n), n >= 2, F' != 0 dense => O(rho^(n+1)) | chi harmonic with (L), v in V(B) smooth | accepted | ok, c03
- Prop base (M22 Prop 2): zero strain on l; S_v = O(rho^2) <=> v0'' = 0 | anti-invariant v in V(B), C^3 | outline | full proof, c03
- Cor killing (M22 Cor 3): analytic u, S_u = O(rho^2) on I, F not constant => u Killing | accepted | ok
- Prop smoothK (new, A3): smooth u => a Killing witness K, u = K on closure{W != 0}
- Lemma H, Lemma S, helicoid fields, Lemma ODE, Prop R1, Prop R2 (M24 Sec. 3) | "in outline" | full proofs, c04; u in C^1 suffices in Lemma S
- Prop chionly (M25 Lemma 1 + NEW jet version, A2): (a) on W != 0: witness exists iff T = D = 0; (b) a (chi,u) stage-L jet
  with W(0) != 0 has [T]_d = [D]_d = 0 for d <= L-4 and u = u^chi through degree L-3 | proof + c06
- Pressure part: Lemma P1 (one-system consequences), Lemma 1G (M24), Cor 3P, Thm P (X36 P0a + P1) | proofs written; c01, c07;
  X32's jet model and X36's exact counterexamples NOT re-examined.
- Not used in the proofs (context or evidence only): M22 Prop 4, Prop 6(b),(c); M24 Lemma S'; M25 Prop 2, 4, 5,
  Lemma 3(a),(b); M18 Lemma 2, 3, Prop 4; X27 symbol counts; X10 Thm 1-4 (only the special case "Lemma rank").

FINITE STATEMENTS (real invariant stage-L jets in normal form; "holds" = holds for some L)
- (P)   no jet with s != 0, kg != 0                                             [X29, L = 11]
- (P_G) no jet with s a h g k != 0                                              [M25]
- (U)   no jet with constant direction of B along the line and s a g k != 0     [M25]
- (B)   a k != 0, zero strain along the line => alpha_y = alpha_z = 0           [M22/M24, L = 9]
- (S)   (B) for jets with g != 0                                                [M25]
- (S0)  (B) for jets with W = 0 along the line                                  [M26: needed for Thm B, see A1]
- (R*)  a k s != 0, W = 0 along the line => chi_xxz = 2(h^2+k^2), k chi_xxy = 2h(h^2+k^2)   [M24, L = 9]
Line conditions (stage L): strain [x^j](d_y u_x + d_x u_y)(x,0,0) = 0, j <= L-3; W: [x^j] d_y G(x,0,0) = 0, j <= L-4;
direction: [x^j] d_y chi(x,0,0) = 0, 1 <= j <= L-2.

## Audit findings
- A1 (correction; posted). (P_G)+(U)+(S)+(R*) is NOT enough for Thm 2 / Thm B: the line case "s = 0 and g = 0 identically"
  needs (B) at W = 0, i.e. (S0). M24's own formulation ((P),(B),(R*)) is correct; Thm 1 / Thm A unaffected.
- A2 (gap closed). M25's computations are about chi-only jets ("nominal stage L"), the others about (chi,u) jets; the
  needed implication (C at nominal stage L => J at stage L, on W != 0) is Prop chionly (b); checked in c06 (orders sharp).
- A3 (improvement). Analyticity (and anti-invariance) of the witness need not be assumed in Thm 2: Prop smoothK, Lemma rank.
- A4 (not covered). Degenerate axis with u.B = 0 on it (weak witness vanishing on the axis); class (c) (C not a flux
  function); witnesses singular on the axis; shells without axis (there the conclusion would be axisymmetry).
- A5 (guards of cluster job UP). Stage-9 guards: g0 + 1, g0 + 7/6, one more residue (36087 mod 65521 / 7163 mod 32009);
  numeric slices at these values are unit at nominal stage 10 at both primes (`audit/umbpt_guard_slices.txt`). The
  stage-10 guard list is only in the cluster log (ASK posted).
- A6 sign conventions (grad psi = B x u vs u x B; e_perp) differ between lanes; fixed here, immaterial.
- A7 (R*) is needed only for a != 0.
- A8 no error found in the lanes' proofs. M27 reports that M25's structural remark on the umbilic line (no hidden
  equation at level 3) is wrong; that remark is not used anywhere in the theorem.
- A9 (positive). c08: my own stage-5 computation on the slice (1,1,1,1,-1) with zero strain along the line gives exactly
  one condition on the 3-jet, (g + 8) alpha_y = 6 (g + 1) alpha_z. It equals the lanes' first hidden condition
  (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 (M22/M24, X29's exporter) under k3v0 = -1/2 - g/4, consistent with X34's
  "W = -30 at k3v0 = 13/4", and it agrees with the formula stated in M25's Prop. 4 (b) (coefficients 8kh + g and
  5k^2 + 4h^2 + ga - 4k' = -3(g+1) with k' = 3 + g; U_re = -alpha_z, U_im = alpha_y). For general g the comparison is
  with the relations the lanes REPORT; a direct run of the exporter confirms the case g = 0 (alpha_z = -(8/3) k3v1,
  alpha_y = -2 k3v1 on this slice with both line conditions, `audit/s0_exactQ_slices.txt`).
- Also: "a Euclidean-symmetric vacuum field has no nested flux tori" is false as stated (grad phi has nested tori for an
  arbitrary psi(R,z), but no witness for them); the correct statement is Lemma K (Killing WITNESS).

## Checks (own code; `SW_MEM_GB=2 swarm/sw run M26 swarm/M26/checks/<name>.py`; logs `checks/out/`)
c01 identities; c02 axis lemmas; c03 Lemma 1 / Prop 2; c04 Lemma S, H, ODE, helicoid; c05 own jet engine stages 2-4
(8 min; M26_CACHE=<pickle> caches the solve); c06 chi-only reduction on a perturbed jet + the non-helicoid axisymmetric
family with s = g = 0 on l; c07 Lemma 1G (pressure); c08 level-5 hidden condition on (1,1,1,1,-1). All: ALL OK.

## New evidence computed here (CLAIM, exact mod p; `audit/`)
- UP guard slices (A5): `up_guards.py`, `umbpt_slice.py`, `umbpt_guard_slices.txt`.
- (S0), formulation J (X29's exporter + M22's two line conditions, imported read-only), stage 9:
  * 14 slices, two primes: the variety is one point, alpha = 0 (`s0_sweep.py`, `s0_sweep_L9_p*.json`);
  * (h,r) free, no guards, a in {1,2,1/2,-3,5/3} at 32003 and 65521, 12 more a at 32003: exceptional second jets only at
    r^2 + 1/4 = 0 (h = r) [alpha_y, alpha_z] and (r - a/2)^2 + 1/4 = 0 [alpha_z]: complex only
    (`s0_param.py`, `s0_analyse.py`, `s0_fixed_a_batch.sh`, `s0_param_fixed_a*.txt`, `s0_param_more_a_p32003.txt`);
  * exact over Q on 20 rational slices: univariate gcd = one kernel coordinate, alpha a multiple of it
    (`s0_exactQ.py slice`, `s0_exactQ_slices.txt`);
  * all 44 fixed-a systems machine-checked against the pattern (`s0_pattern_check.py`, `s0_pattern_check.txt`);
  * with the single guard 4h^2 + k^2 != 0 the systems are unit at a = 1, 2, -3 (`s0_param.py --cguard`);
  * (a,h,r) free: > 1.9 GB locally with and without the guard / msolve crash with pseudo-elimination: cluster job
    `cluster/README.md` (J1, J2; ASK posted). Between 10:54 and 11:35 these long runs made little progress (wall clock
    +41 min, CPU time a few minutes, `timeout` did not fire; cause not determined): their printed elapsed times are not
    compute times. The Singular run was stopped by hand at the end, without an answer.
- msolve runs of this lane: `taskset -c 0-3`, a watchdog kills them above 1.9 GB.

## Files
`stellarator_vacuum.tex` (the document), `result.md`, `NOTES.md`, `checks/` (c01-c08, nser.py, out/), `audit/`
(scripts and outputs above), `cluster/README.md`.
