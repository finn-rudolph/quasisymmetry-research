# M29 outline of `guide.tex` (fixed after reading `swarm/M30/questions.md`)

Working title: *Is every quasisymmetric equilibrium symmetric? A guide to the problem and to what the swarm found.*
Target: main text about 20 pages (one sitting), appendices about 10. Every claim carries one status tag:
PROVED (hand proof, AI-refereed) / PROVED IN OUTLINE / EXACT (computation over Q) / MOD p (computation modulo primes:
evidence) / NUMERICAL / COUNT / OPEN. Page 1 says: everything is AI-produced and AI-refereed, no human check.

Answers to the two computations M30 asked to confirm (both correct; both go into Section 2):
- `D = (M G' + N I')/(iota M - N)` and `C = p' (M G + N I)/(iota M - N)` (primes d/dpsi, stellarator text's Boozer
  conventions, mu_0 = 1); with the helical flux `d psi_h = (iota M - N) d psi`: `C = (MG+NI) dp/dpsi_h`,
  `D = d(MG+NI)/dpsi_h`. The Boozer field `N e_theta + M e_phi` is the *normalised* (strong) symmetry field.
- The divergence of `curl B = -u - D(p) B` (with `div B = 0`, `B.grad p = 0`) is `div u = 0`, which is the two-term
  form: a sixth first-order equation. So: plain equilibrium (4 equations, 4 unknowns) + 2 further first-order
  equations with 2 free functions of one variable.

| § | Section | One-sentence point | Figures / tables |
|---|---|---|---|
| 0 | Reading guide | Status tags; AI-only refereeing; notation against the stellarator text | T0 notation table |
| 1 | The answer on one page | No solution and no general proof; the one near-complete result is a *conditional* non-existence theorem for stellarator-symmetric vacuum fields (displayed with every hypothesis); what is unconditional; what changed since the search brief | displayed Theorems; T1 "what is known" |
| 2 | The problem | The equations in the working form (witness / one-system), the equivalences with pointers into the literature, the list of identities, C and D in Boozer terms; why the system is overdetermined (4 + 2 equations; jet counts; Garren-Boozer; Grad; Constantin-Drivas-Ginsberg); why in vacuum rigidity means non-existence | T2 forms of quasisymmetry with pointers; T3 jet counts d_MHS / d_QS |
| 3 | The landscape | Strata and classes (a)-(d), isodynamic, rank one / rank two; what is proved near symmetry and on the strata; the construction routes that failed, one line each; the general case far from symmetry: what is known and the mathematical reason it is hard | F1 map of cases (TikZ); T4 established results; T5 routes tried |
| 4 | Jets: where the overdetermination comes from | A jet = Taylor polynomials of (chi, u) at one point; level, stage; each level is linear with a fixed matrix; kernel = new parameters, cokernel = conditions; all genuine conditions are Taylor coefficients of Laplace(u.grad|B|^2) and are linear in the strain of u; counts; the worked example; how a statement about jets is used for fields | T6 counts per level (general and on the symmetry line); worked example box; `worked_example.py` |
| 5 | The stellarator-symmetric vacuum theorem as an argument | Architecture first, then six ideas, each with statement, idea of proof, reference: (1) a symmetry line crosses the axis, parity, line functions; (2) on the axis |B| is constant and W != 0, so u = grad F x grad G / W; (3) zero strain along the line propagates to all orders: Killing; (4) a Killing witness has no extremal flux surface; (5) Lemma F: unique continuation at the crossing, so one pointwise statement (AX) suffices; (6) W = 0 along the line: the helicoid branch; then what is not covered | F2 architecture / case split (TikZ); F3 the line, the axis and the frame (TikZ) |
| 6 | The finite statements | Common format (unknowns, parameters, guards, why finite, real versus complex); (AX), (P_G), (U), (S), (S0), (R*) in words and symbols; what each kind of check means (slice, mod p, Q certificate, guards; the B(9) certificate as example; why parameters explode); ALL evidence in one table (the only place to update after cluster results); what the computations hide (C8 with 32799 terms) and what a structural explanation would have to explain | T7 the statements; T8 evidence (single place); T9 kinds of check |
| 7 | Open questions | Each with a precise statement, what is known, why the method stops, the smallest next step: Q1 general case far from symmetry (the jet variety: components, reducedness along the symmetric family); Q2 a structural proof of (AX); Q3 an analogue of (AX) / Lemma F at a crossing with W = 0; Q4 pressure (X36); Q5 finite trigonometric degree (M28); Q6 exceptional symmetric data (E113); Q7 near-axis: vacuum third order on a closed 3D axis; Q8 degenerate cases outside every theorem | T10 summary of open questions |
| A | Glossary of project words | lane, seed, slice, guard, level, stage, nominal stage, kernel coordinates, formulations J and C, unit ideal, class (a)-(d), U | table |
| B | Derivations the main text skips | C, D in Boozer terms; the identities; symbol and characteristics of the witness system; the count formulas | |
| C | The line system | Line functions, the dictionary (E0), the principal ODE, level 3 and the 12-dimensional phase space, branches G/U/S/W | |
| D | Lemma F in more detail | The comparison solution, the indicial table, the induction | |
| E | Reproducing | The worked example; the commands that re-check the key items; where the certificates are | |

Planned figures: F1 map of cases; F2 architecture of the theorem (case split elliptic / degenerate axis, W != 0 / W = 0,
with the finite statement used on each edge and a status colour); F3 geometry of the symmetry line (axis, line l,
frame e_par, e_perp, the half-turn).

Reading for the draft is complete (list in NOTES.md). The worked example script exists and runs (44 s).

## Changes made while writing draft 1

- F1 (map of cases) became a list of cases plus Table 2 (established results); the two figures are the architecture
  of the theorem (Figure 1) and the geometry of the symmetry line (Figure 2).
- Section 6 displays (AX) as a numbered finite statement; the evidence is in Table 5 only.
- Tables are `longtable`s (no floats), so that they stay in the order of the text.

## Changes made in draft 2 (after `swarm/M30/review_1.md`)

- Section 1: Theorem 1 status split (via (AX): proved in outline; via (P_G), (U), (S): proved); the degenerate-axis
  theorem moved to Section 5.7 (second reading); the near-symmetry rigidity theorem (X15) displayed with quantifiers.
- Table 2 lost its middle block (merged into Section 1); Section 3.4 cut to six lines.
- Section 4.2 gained the display of every equation the strain satisfies and the exact Corollary D (Proposition 7).
- Section 5: the line system and its dictionary moved from Appendix C into Idea 5; Idea 6 became Section 5.7.
- Section 6: (AX) with its size at a = 0; the explicit complex example (Example 16); what slices say about free
  parameters; Table 5 one line per statement.
- Appendix B: derivation of the strain form and its linearised-Ricci meaning.
