# M29 result: a human-readable guide to the quasisymmetry problem and to what the swarm found

Status (16 Nov 2026, final): `swarm/M29/guide.tex` (amsart, TikZ; `latexmk -pdf` in `swarm/M29/` gives `guide.pdf`,
31 pages, clean build). Written for the project's owner (analysis, PDE, algebraic geometry; has read
`refs/stellarators.tex`), revised twice after reviews by a test reader with that background (`swarm/M30/review_1.md`,
`review_2.md`) and one orchestrator fact check (`swarm/ORCH/guide_factcheck.md`). The worked example
`swarm/M29/worked_example.py` (sympy only, about 80 s; `.venv/bin/python swarm/M29/worked_example.py`) runs and
checks everything the guide attributes to it. Everything in the guide is AI-written and AI-refereed; the guide says so on
page 1 and tags every result (proved / proved in outline / exact over Q / mod p / numerical / count / open).

## What the document covers

1. **The answer on one page**: the conditional non-existence theorem for stellarator-symmetric vacuum fields with an
   elliptic axis (Theorem 1, all hypotheses; status: via (AX) proved in outline, because M25's line ODEs are accepted
   in outline only; via (P_G), (U), (S) proved), the near-symmetry rigidity theorem displayed with its quantifiers
   (Theorem 2, X15), structural restrictions, and the open general case.
2. **The problem**: the symmetry-field (witness) form and its equivalence with the Boozer and two-term forms (with
   pointers into [IPW], [RHB], [CDG], [BKM], [BKMPP]); C and D in Boozer terms (derived in App. B); the known
   solutions; three reasons to expect rigidity (jet counts, Garren-Boozer, Grad); the vacuum set-up (system E, and
   why the condition on |B| is implied).
3. **The landscape**: classes (a)-(d), the strata (U = {G != 0, W != 0}); one table of established results (with the
   corrected statement about Killing witnesses versus symmetric fields); the construction routes in one paragraph; the
   general case far from symmetry, with the stage-10 count in its two forms (28 on 23 = 14 + 14 on 14 + 9) and five
   mathematical reasons why it is hard; near-axis results in three lines.
4. **Jets**: definition, levels and stages, the symbol (n + 5) and why overdetermination is invisible at first
   order, the counts and the closed form of the conditions [Delta(u.grad F)]_{n-4}, the strain form and its meaning
   (identities for solutions, constraints for jets), one display of every equation the strain satisfies, the problem
   as a flat metric with three prescribed entries, the count table (3n + 14 versus the count; why regularity needs
   L >= 9), finite type (M21 Corollary D, exact statement and excluded locus), a worked example including the
   axis-type point a = 0, and what jet statements say about fields.
5. **The stellarator-symmetric vacuum theorem as an argument**: architecture figure, five ideas (the line and parity;
   the axis and the witness formula; propagation of zero strain; Killing witness versus nested tori; the line system
   and Lemma F at the crossing, with the h(x0) = 0 case), the degenerate axis as second reading, what is not covered.
6. **The finite statements**: common format, (AX) written out with its parameters and size (48 unknowns, 40
   equations at stage 10; the reduced systems actually solved), real versus complex (with an explicit complex solution
   whose strain is non-zero but nilpotent), what each kind of check means and what slices say about free parameters
   (Positivstellensatz as the real tool), one evidence table (the only place to update after cluster results), what
   the computations hide.
7. **Open questions**, each with what is known, why the method stops, and the smallest next step; summary table.
Appendices: glossary; derivations (C, D in Boozer terms; the strain form step by step with its linearised-Ricci
meaning); Lemma F in detail (remainder orders per equation).

## What it leaves out

- Full proofs (given as ideas with precise references to `swarm/M26/stellarator_vacuum.tex`, `swarm/M27/theorem.md`,
  `swarm/X15/theorem.md` and the other lane files); no re-audit of the chain (M26 did that).
- The polynomials of the finite statements and of the 14 stage-10 conditions (too large to print; the generators are
  named: `swarm/M25/par_pt.py`, `swarm/M27/ax8_lazy.py`, `swarm/M27/ax9_post.py`, M21's `export21.py`).
- The pressure versions beyond the status of the analytic half and the absence of evidence for its finite statements;
  class (c) and the closed-line routes beyond one row and one sentence; the sizes of the rank-one, isodynamic and
  class (c) families; the Plunk-Helander expansion beyond one cautious sentence (the paper is not in `refs/`).
- Reproduction commands beyond the worked example and the Lemma F check (the cluster certificates are referenced by
  `swarm/ORCH/cluster/JOBS.md`).

## Open questions the guide states (Section 7)

Q1 a human check of the chain (M26 + Lemma F) and of the near-symmetry theorems; Q2 a proof of (AX) (smallest step:
part (ii-b) over Q, 11 polynomials in 4 unknowns and 2 parameters; then part (i), "why the strain vanishes where the
axis crosses the line"); Q3 an analogue of Lemma F at a crossing with W = 0 (would replace the five statements of the
degenerate-axis theorem); Q4 pressure (the line system with pressure and an analogue of Lemma F); Q5 the general case
(the 14 stage-10 conditions; uniqueness for the strain equations, which must use reality); Q6 the jet variety near
exceptional symmetric fields; Q7 symmetry orbits of finite trigonometric degree (degree 3 first); Q8 near-axis: closed
non-planar axes passing third order in vacuum; Q9 cases outside every theorem.

## Corrections and findings made while writing (all stated in the guide)

- Table 2 of draft 2 said "a vacuum field with a Euclidean symmetry has no nested tori about a closed axis"; false as
  worded (B = e_phi/R). Correct: a Killing *witness* excludes nested flux tori (M26 Lemma 20), and a Euclidean
  symmetry excludes nested invariant tori with dense field lines (L4 Lemma 3, whose hypothesis had been dropped).
- Regularity in X15's Theorem 1 cannot hold for 6 <= L <= 8 (Krull's principal ideal theorem plus the count table);
  argument of this guide, not refereed.
- M21's Lemma A'(ii): the strain-form conditions hold identically for every v with div v = 0, S_v B = 0; they are
  constraints only on jets. Draft 1's paraphrase was imprecise.
- Lemma F at h(x0) = 0 uses Im D11 (draft 1 showed only the T11 coefficient); the remainder bounds per equation are
  spelled out (at j = 2 Step B needs the improved bound after sigma_0 = 0).
- No error was found in the refereed sources. Evidence state: `swarm/ORCH/cluster/JOBS.md` to 16 Nov 19:50 (no (AX)
  result since; the parametric runs restart after the maintenance window on 17 Nov).
