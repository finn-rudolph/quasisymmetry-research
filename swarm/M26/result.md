# M26 result: the stellarator-symmetric vacuum theorem, written out in full and audited

Status (16 Nov 2026): **the document is written and the chain is audited. The theorem is still conditional: it is an
implication from finite algebraic statements that are verified on samples only.** No non-symmetric field, formal
solution or torus was constructed, and no unconditional non-existence theorem is claimed.

- Document: `swarm/M26/stellarator_vacuum.tex` (amsart, 33 pages, self-contained; `latexmk -pdf`; build products not
  committed). Dependency graph and working notes: `NOTES.md`.
- Independent checks: `checks/c01 .. c08` (own sympy code, all pass; logs in `checks/out/`).
- New computations: `audit/` (guards of the cluster job UP; evidence for the statement (S0)); cluster job: `cluster/README.md`.

## 1. What the document proves (LEMMA level: complete hand proofs, every identity re-derived independently)

Setting: vacuum field B = grad chi; normalised witness u (div u = 0, [u,B] = 0, u.B = 1); flux function grad psi = B x u;
stellarator symmetry sigma_* B = -B about a line l; closed axis Gamma (B != 0 tangent, u x B = 0 on Gamma).

| Statement | Hypotheses | Conditional on |
|---|---|---|
| **Theorem A** (elliptic axis): no such field exists | u in C^2 near Gamma; transverse Hessian of psi DEFINITE on Gamma | (P_G), (U), (S) |
| **Theorem B** (degenerate axis allowed): no such field exists | u smooth; flux surfaces regular and nested about Gamma (psi != psi(Gamma), grad psi != 0 off Gamma). Variant = M24's Theorem 2: u analytic and anti-invariant, Gamma a strict extremum set | (P_G), (U), (S), (S0), (R*) |
| **Theorem 0** (local, any segment of a symmetry line with F not constant and u x B not identically 0): u is a Killing field (on the closure of {W != 0}) or B is a helicoid field | u smooth | the same five |
| **Corollary C** (usual definition: weak witness div u = 0, B x u = grad psi, u(F) = 0; or Boozer form) | u smooth up to the axis; C = u.B constant on the flux surfaces (automatic unless iota is rational on an open set); elliptic axis, or C != 0 on the axis | as Theorem A / B |
| **Theorem P** (pressure; X36's P0a + P1): axisymmetry | one-system form, analytic, C != 0, definite Hessian of p on a closed stellarator-symmetric axis | (P_p), (B_p) of X32 / X36 |

Lemmas proved in full in the document (sources in brackets): identities u(F) = B(u.B) + B.[u,B], S_u B = 0 [M18, M22];
uniqueness u = grad F x grad G / W on {W != 0} [M24, M25]; Boozer => weak witness, weak => normalised witness, C != 0 on
an elliptic axis [L4, X10]; Lemma A (grad F = 2 F0 kappa != 0 on a closed axis) and Lemma B [X27]; Lemma N (definite
Hessian => W != 0) and Lemma K (Killing witness => Delta* psi = 0, no extremum) [M24]; a self-contained rank-two lemma
near the axis (special case of X10); normal form, line functions, third-order relations [X27, M22, M24, X29, M25];
propagation of zero strain from second order on, the base-case characterisation, Corollary 3 [M22] and a new version for
smooth witnesses; Lemmas H, S, ODE, Propositions R1, R2 [M24]; the chi-only formulation and its jet version [M25 + new];
Lemma 1G with pressure [M24].

## 2. The finite statements (NOT proved; CLAIM level unless marked Q)

All about real invariant stage-L jets in the normal form at a point of l, second jet (a,h,k,r,t), s = (r+t)/2, W = 2kg:
- (P_G): no jet with s a h g k != 0. Evidence: Q on one axis-type second jet (X29); mod p on 8 + 14 slices, one line,
  the umbilic second jet for all W off guards (cluster), an interval certificate near M18's point. **Four parameters, no
  parametric result: the weakest link.**
- (U): no jet with B of constant direction along the line and s a g k != 0. Evidence: 10 slices at two primes, one
  parameter line; the three-parameter job U3 is on the cluster.
- (S) / (B): zero strain along the line (a k [g] != 0) => Killing 2-jet of u. Evidence: Q on the slice (1,1,1,1,-1) off the
  zeros of a degree-1338 polynomial (X34), Q on five axis-type slices; mod p on 54 + 10 slices, two lines over F_1009.
  Parametric runs: out of memory / pending.
- (S0) (new, see 3.A1): the same for jets with W = 0 along the line. Evidence (this lane, mod p, stage 9): 14 slices at two
  primes; (h,r) free at 17 values of a (5 at two primes) with NO guard: the only exceptional second jets are complex
  (r^2 + 1/4 = 0 with h = r, and (r - a/2)^2 + 1/4 = 0). Three parameters: cluster job `cluster/README.md`.
- (R*): W = 0 along the line, a k s != 0 => chi_xxz = 2(h^2+k^2), k chi_xxy = 2h(h^2+k^2). Evidence: Q on 40 slices off
  the helical hypersurface (no jet); mod p on 83 slices, on the hypersurface for five values of a, on h = 0; complex-only
  exceptions 4h^2 + k^2 = 0. Four-parameter job A1 pending.
Complete tables with files, primes and what is not covered: Section 11 of the document.

## 3. Gaps and errors found in the chain

- **A1 (correction).** The summary "(P_G) + (U) + (S) + (R*)" (HANDOFF, M25's remark after Theorem L, the brief) is not
  sufficient for M24's Theorem 2: on a line with s = 0 AND g = 0 identically one needs M24's (B) at jets with W = 0,
  which (S) (= (B) on W != 0) and M25's computations do not cover. The extra statement is (S0). M24's own formulation
  ((P), (B), (R*)) is correct; Theorem 1 / Theorem A is unaffected.
- **A2 (gap closed).** M25's computations concern chi-only jets ("nominal stage L"), the others (chi,u) jets of stage L;
  the lanes identified the two without proof. Proved here: a (chi,u) stage-L jet with W != 0 has T = D = 0 through
  degree L-4 and u = grad F x grad G / W through degree L-3; so an M25-type result at nominal stage L implies the
  X29/M24-type statement at stage L (not conversely).
- **A3 (improvement).** Analyticity and anti-invariance of the witness, assumed in M24's Theorem 2, are not needed.
- **A4 (not covered by any theorem).** A degenerate axis on which the weak witness vanishes (u.B = 0 on the axis: the
  proof of C != 0 needs a definite Hessian); C not a flux function (all lines closed on an open set); a witness singular
  on the axis; finite regularity in Theorem B; zero-field axes; shells without the axis (conclusion there: axisymmetry;
  the case "F constant along the line" open).
- **A5 (evidence).** The cluster result for the umbilic second jet (job UP) holds off guard values of W that are recorded
  only in the cluster log. The three guards met through stage 9 (W = -2, -7/3 and one more residue) were checked here by
  numeric slices: unit at both primes. Stage-10 guards unknown.
- **A9 (positive).** An independent stage-5 computation (c08) reproduces the first hidden condition of the base case,
  (g+8) alpha_y = 6 (g+1) alpha_z on (1,1,1,1,-1), and it agrees with X29's exporter (M22/M24), with X34's
  identification W = -30 at k3v0 = 13/4, and with M25's Proposition 4 (b): both model families pass this test.
- No error was found in the proofs of X27, M22, M24, M25 (apart from A1), X29. M25's structural remark on the umbilic
  line is disputed by M27; it is not used. The sentence "a Euclidean-symmetric vacuum field has no nested flux tori" is
  false as stated (grad phi has them, without a witness); the correct statement is Lemma K.
- Stages 6-11 of the jet models, where the decisions are made, were not re-implemented.

## 4. Smallest computations that would remove the conditions (Section 14 of the document)

(U): job U3 (running); (S): Z3 / B_ahw (out of memory at 128 GB in one formulation, untested with three parameters in
the other); (S0): small, cluster job of this lane; (R*): A1 + A2 (A2 half done); (P_G): four parameters, out of reach by
Groebner bases at any memory size tried: needs a structural idea. Characteristic-zero certificates exist only on single
slices.

## Evidence levels
| Item | Level |
|---|---|
| Theorems 0, A, B, Corollary C, Theorem P as implications; all lemmas | LEMMA (hand proofs; identities checked by c01-c08) |
| (P_G), (U), (S), (S0), (R*) for all real second jets | OPEN (CLAIM on samples; Q on a few slices) |
| (S0) at 17 values of a for all (h,r); UP guard slices | CLAIM (exact mod p, this lane) |
| Agreement of the two jet models and an independent derivation at stage 5 | exact over Q (sympy), one slice |

## Files (swarm/M26/)
`stellarator_vacuum.tex`; `NOTES.md`; `result.md`; `checks/c01_identities.py`, `c02_axis.py`, `c03_lemma1.py`,
`c04_lemmaS.py`, `c05_jets.py`, `c06_chionly.py`, `c07_lemma1G.py`, `c08_level5.py`, `nser.py`, `checks/out/*.txt`;
`audit/up_guards.py`, `umbpt_slice.py`, `umbpt_guard_slices.txt`, `s0_sweep.py`, `s0_param.py`, `s0_analyse.py`,
`s0_fixed_a_batch.sh` and their outputs; `cluster/README.md`.
