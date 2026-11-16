# M26 notes: the stellarator-symmetric vacuum theorem, written out and audited

**Status (16 Nov, ~14:00):** dependency graph v1 below; audit findings A1-A4; independent checks c01-c05 ALL OK (logs `checks/out/`); LaTeX document: Sections 1-10 written and compiling (definitions, identities, reduction, axis lemmas, symmetry line, zero strain, dG = 0, finite statements + chi-only reduction, Theorems 0, A, B, Cor C); to write: evidence tables (Sec. 11), not proved (12), audit (13), appendices, pressure part.
ALL OK (logs `checks/out/`); LaTeX document: Sections 1-5 written (intro, definitions, identities, reduction from the
usual definitions, axis lemmas incl. a self-contained rank-two lemma); Sections 6-13 and appendices to write.

## RESUME HERE
1. `checks/` : my own sympy scripts re-deriving every identity (list in "Check plan"); run each with
   `SW_MEM_GB=2 swarm/sw run M26 swarm/M26/checks/<name>.py`, logs in `checks/out/<name>.txt`.
2. Write `stellarator_vacuum.tex` section by section (outline in "Document outline"); compile with `latexmk -pdf`
   in a scratch dir (build products not committed).
3. Keep the evidence tables current: `swarm/sw read M26`, `swarm/ORCH/cluster/JOBS.md`.
4. Final: `result.md`, final sync.

## Dependency graph (v1)

Notation: E = {Delta chi = 0, div u = 0, [u,B] = 0, u.B = 1}, B = grad chi; F = |B|^2, G = B(F), H = B(G),
W = det(grad F, grad G, B); S_u = sym Du; psi with grad psi = u x B; sigma = rotation by pi about the line l (x-axis);
on l (normal form at a point: B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]],
Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]]): s = (r+t)/2 (strain), grad G = g(e_y - a e_z), W = 2kg.

MAIN THEOREMS (target)
- Thm A (= M24 Thm 1 with M25's refinement): vacuum, closed axis Gamma, C^2 normalised witness, DEFINITE transverse
  Hessian Q of psi on Gamma, stellarator symmetry.  (P_G) + (U) + (S) => no such field.   [or (P) + (B)]
- Thm B (= M24 Thm 2): no assumption on Q; Gamma a strict local extremum set of psi; witness analytic (M24) -- I think
  C^infty suffices (see A3).  (P_G) + (U) + (S) + (S0) + (R*) => no such field.          [or (P) + (B) + (R*)]
- Cor C (the question): weak witness (div u = 0, B x u = grad psi, u(F) = 0), nested tori, C = u.B constant on the tori
  (automatic unless iota is rational on an open set), u regular up to the axis => normalised witness => Thm A / B.

Each node: statement | hypotheses | source | status in the chain | my audit
- N0  identity u(F) = B(u.B) + B.[u,B] for curl-free B; hence u(F) = u(G) = u(H) = 0, S_u B = 0 on E | any u | M18 L1(a), M22 (I1) | hand | ok
- N1  uniqueness: on {W != 0}, u = grad F x grad G / W (analytic; anti-invariant if sigma_* B = -B) | E | M24 Lemma N(b), M25 Lemma 1 | hand | ok
- N2  Lemma A: on a closed C^2 axis with u = hB, h != 0: h, F constant on Gamma, grad F = 2 F0 kappa nowhere 0 | B, u in C^2, [u,B] = 0, u(F) = 0, curl B = 0; CLOSED axis | X27 | "in outline" | re-derived by hand, ok
- N3  Lemma B: grad G = -(h sqrt F0)^(-1) Q J grad F on Gamma | + psi in C^2..C^3, d psi = 0 on Gamma | X27 | outline | re-derived, ok
- N4  Lemma N(a): Q definite => W != 0 on Gamma | N2, N3 | M24 | accepted | ok
- N5  Lemma K: u Killing near Gamma => rotation, Gamma a circle, Delta* psi = 0, no extremum | E near Gamma, u x B = 0 on Gamma | M24 | accepted | ok (needs the neighbourhood to contain a tube around the whole circle: true)
- N6  M22 Lemma 0 (F1-F3 on V(B) = {div v = 0, S_v B = 0}) | chi harmonic | M22 | accepted | ok
- N7  M22 Lemma 1 (S_v = O(rho^n), n >= 2, F' != 0 dense => O(rho^(n+1))) | chi harmonic with (L); v in V(B) smooth | M22 | accepted | re-derived line by line, ok
- N8  M22 Prop 2 (zero strain on l: Dv = omega x, S_1 = alpha(e_x e_x - e_perp e_perp), v_2; S_v = O(rho^2) <=> v0'' = 0) | chi odd, v anti-invariant in V(B) | M22 | outline | re-derived, ok (sign of e_perp differs between M22 and M24 Sec. 8: immaterial)
- N9  M22 Cor 3 (S_u = O(rho^2) on l, F' not identically 0, analytic => u Killing) | analytic (chi,u) | M22 | accepted | ok
- N9' (new, for A3) smooth version: u in C^infty, S_u = O(rho^2) on a segment => a Killing K with u - K flat on the segment
       => K is an analytic witness on N => u = K on {W != 0}, hence on N if W is not identically 0 | N1, N7 | M26 | to write
- N10 M22 Prop 6(a): on l, grad G = g(e_y - a e_z), W = 2kg, B(G) = -a g | E, parity | M22 | outline | to check by jets
- N11 Lemma H, Lemma S, helicoid functions, Lemma ODE, Prop R1, Prop R2 | see M24 Sec. 3 | M24 | "in outline" | re-derived by hand, ok; u needs only C^1 in Lemma S
- N12 Theorem 0 / Theorem L (case analysis on the line) | analytic solution near a segment | M24, M25 | outline | ok, but see A1
- N13 chi-only reduction of jets (M25 Lemma 1(a) at jet level: a (chi,u) stage-L jet with W != 0 has T, D = O(L-3) and
      u = grad F x grad G / W through degree L-3) | NEW, needed to use M25's computations as evidence for the jet statements | M26 | to write (proof sketched in A2)
- N14 X10 Thm 1/4 (rank one excluded) | regular weak-QS torus foliation, vacuum | X10 | accepted | NOT used by M24's Thm 1, 2;
      needed only for "W not identically 0 on N" in the smooth version of Thm B (or use the parity argument:
      W = 0 near the crossing => G = phi(F) with G odd, F even => G = 0 => F constant on tori, contradicting grad F != 0 on Gamma)
- N15 reduction from the weak witness: B(C) = 0; u/C is a normalised witness iff C != 0 and u(C) = 0 | vacuum | L4 V2 steps 1-2 | hand | ok
- N16 C != 0 on Gamma | u in C^2 up to the axis, Q invertible, C constant on the tori, closed axis | L4 Lemma 2 / X10 Thm 3 | accepted | ok; NOT available if Q is singular (see A4)
- Not used in the proofs of Thm A/B (context or evidence only): M22 Prop 4 (helical family), Prop 6(b),(c); M24 Lemma S',
  Lemma Phi; M25 Prop 2, Lemma 3, Prop 4, 5; M18 Lemma 2, 3, Prop 4; X27 symbol counts; X29 Lemma A (a = 0: g = 2k(h-r)).

FINITE STATEMENTS (all about REAL invariant stage-L jets in the normal form; each may be taken at any stage L)
- (P)   no jet with s != 0, W != 0                                   [X29; L = 11]
- (P_G) no jet with s a h g k != 0                                   [M25; = (P) off a = 0 and h = 0]
- (U)   no jet with chi_y(x,0,0) = 0 along the line (h = 0 on l, to the visible order) and s g a k != 0     [M25]
- (B)   a k != 0, zero strain along the line => alpha_y = alpha_z = 0                                        [M22/M24; L = 9]
- (S)   (B) restricted to g != 0                                      [M25]
- (S0)  (B) restricted to W = 0 along the line (g = 0 on l)           [needed for Thm B: see A1]
- (R*)  k s != 0, W = 0 along the line => chi_xxz = 2(h^2+k^2), k chi_xxy = 2h(h^2+k^2)                      [M24; L = 9]

## Audit findings so far
- A1 (gap in the summary of the chain, not in M24's proofs). M25's Theorem L assumes W not identically 0 on the line and
  refers the case W = 0 on l to "M24's case (3)", but M24's case (3) is "g = 0 on l AND s not identically 0". The case
  "s = 0 and g = 0 identically on l" is part of M24's case (2) and uses (B) at W = 0. So (P_G) + (U) + (S) + (R*) is NOT
  enough for Theorem 2: (B) on jets with W = 0 along the line, called (S0) here, is needed too. Theorem 1 is unaffected
  (W != 0 at the crossing). Evidence for (S0): M22's B(9) slices (all g, since the third jet is free); M25's Z-jobs do
  NOT cover it (they declare g a unit).
- A2 (missing link between the two families of models). M25's computations use the chi-only system (T = D = 0, u := grad F
  x grad G / W) at "nominal stage L"; X29/M22/M24 use (chi,u) jets of stage L. Not the same finite statement. What is true
  (proof: N13): a (chi,u) stage-L jet with W(0) != 0 gives a chi L-jet with T = D = 0 through degree L-4 and u agrees with
  grad F x grad G / W through degree L-3. So an M25-type exclusion / implication at nominal stage L implies the X29/M24-type
  one at stage L (on W != 0), not conversely. Good direction for the theorem.
- A3 (hypothesis that can be weakened). Theorem 2 assumes an analytic witness. On {W != 0} the witness is analytic
  anyway; where W = 0 on the line the proof can use: zero strain to all orders along a segment => a Killing field K with
  u - K flat there => [K,B] = 0 and K.B = 1 on N by analyticity of B => u = K on the dense set {W != 0}. So u in C^infty
  suffices. To be written and checked.
- A4 (case not covered by either theorem). The passage from the usual (weak) witness to the normalised one needs
  C = u.B != 0 on the axis; the only proof (L4 Lemma 2 / X10 Thm 3) needs an invertible Q. With singular Q and u = 0 on the
  axis the normalised witness is singular on the axis and neither theorem applies. Also not covered: C not a flux function
  (all lines closed on an open set, class (c)).

## Checks done (own code; `swarm/sw run M26 swarm/M26/checks/<name>.py`; logs in `checks/out/`)
- c01_identities.py (ALL OK): N0, N6 (I1-I3), Lemma 0G, N15, curl(B x u), the algebra of N13 and of Lemma 1 (M25), 2nd
  derivatives from the strain, Killing fields.
- c02_axis.py (ALL OK): Lemma B and the W formula of Lemma N on an axisymmetric field with arbitrary polynomial Psi (signs:
  with grad psi = u x B: grad G = +(h sqrt F0)^(-1) Q J grad F, W = +(1/h)(Jq).Q(Jq); with grad psi = B x u both signs flip);
  Lemma A on I0 grad phi; Lemma K on an axisymmetric vacuum field (u = R e_phi / I0 = grad F x grad G / W, Delta* psi = 0).
- c03_lemma1.py (ALL OK): Lemma 1 for n = 2,3,4 with arbitrary B0(x) (solution space c eta^(n+1) e_x; the two expansions);
  Prop 2 (first normal part of the strain, v_2).
- c04_lemmaS.py (ALL OK): leading part of G(chi_h + xi) - G(chi_h) for m = 3,4,5 (chi_h arbitrary); Lemma H; helicoid
  functions; Lemma ODE.
- c05_jets.py (ALL OK; 8 min, or seconds with M26_CACHE=<pickle>): own invariant jet computation, stages 2-4, second jet
  symbolic: normal form; grad G = g(e_y - a e_z), W = 2kg, H = -ag; 2a chi_xxz = 2a(h^2+2k^2) + 2k(r-h) + (1+a^2)g
  (Lemma Phi for g != 0, = M25 Lemma 3 (c)); a = 0: g = 2k(h-r), Hess psi = diag(h-t, r-h) for grad psi = B x u; k' = chi_xxz
  + h^2 - k^2, a' = t - h + ka, (E0); kernel dimensions 4, 5 at levels 3, 4; Prop 2 coefficients.
  Convention fixed for the document: e_perp = e_par x e_x (= e_y in the normal form), grad psi = B x u.
- still to do: c06 (chi-only reduction N13 on a truncated example), c07 (smooth Killing step / helical family jets).

## Document outline
1 Introduction and statement; 2 Definitions (vacuum QS: Boozer, weak witness, normalised witness; nested tori; closed
axis; stellarator symmetry); 3 Identities; 4 The axis (Lemma A, B, N, K, C != 0); 5 The symmetry line: normal form, jets,
line functions; 6 Zero strain (Lemma 0, 1, Prop 2, Cor 3); 7 dG = 0 on the line (H, S, ODE, R1, R2); 8 The finite
statements; 9 Main theorems and proofs; 10 Evidence tables; 11 What is not proved; 12 Audit: errors and gaps found;
Appendix A computations (models, reproduction, hashes); Appendix B the chi-only system; (Part II: pressure, if time).
