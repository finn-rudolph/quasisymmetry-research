# M29 notes (the human-readable guide)

**Status (16 Nov, ~21:00, Opus continuation):** revising DRAFT 1 into DRAFT 2 after `swarm/M30/review_1.md` and
`swarm/ORCH/guide_factcheck.md`. Done so far: `worked_example.py` extended (transport identity L_B S = L_u Hess chi;
invariant kernel dimensions at a = 0 equal those at a = 1, so (AX) has 48 unknowns / 40 equations at stage 10; Part D:
explicit complex solution with non-Killing, nilpotent strain). Next: edit `guide.tex` (plan below), rebuild, sync
"DRAFT 2 ready", return.

**Revision plan (draft 2), by review item:** Thm 1 status -> [proved in outline] via (AX) (M25 Props 4, 5 are "in
outline"), [proved] via (P_G),(U),(S); Thm 2 + right column + five statements -> second reading (Sec. 5.7); displayed
near-symmetry theorem (X15 Thm 1 + Cor 1) with quantifiers, (R_L) impossible for L <= 8 by Krull + count table;
Table 2 middle block merged into it; 2.4 vacuum set-up rewritten (definition, why E, where |B| went); U vs W
(W != 0 <=> dF^dG != 0 on solutions; G(0) = -2aH13 is a pivot; M18 Prop 4); stage-10 counts reconciled (28 on 23 =
14 absorbed + 14 on 9); Lemma F: dictionary (E0), U formula, phase space, h0 = 0 case via D11_im; R1 (42 terms) and
S1 (48 terms) are the same equation in two coordinate systems; (AX) at a = 0: g = 2k(h-r), 48/40, reduced sizes
(M27 result Sec. 4); slices vs parameters; display of all equations for S (M21 Lemma A' (ii): Lop(S_v) = 0 is
automatic for v in V(B)); Corollary D exact; derivation of the strain form in App. B; complex example; cuts (3.4,
6.3 example, memory/queue states, history, lane names in text); letters renamed (jet order N, segment I, cal T/D,
nu in Lemma F, Lambda = k + ih, N_fp); fact check: (AX) row of Table 5.

## Files

- `guide.tex`: the guide (amsart, TikZ). Build products (`guide.pdf`, `.aux`, ...) are git-ignored and stay on disk.
- `worked_example.py`: the worked example of Section 4.3 (sympy only, 45 s):
  `swarm/sw run M29 swarm/M29/worked_example.py`. Part 0: the two identities behind the compatibility conditions;
  Part A: general jets, levels 2-4 (kernel n+5, cokernel (n-2)^2, the level-4 condition = Laplace(u.grad|B|^2)(0));
  Part B: invariant jets on a symmetry line (second jet, W = 2kg, counts through level 5, the two level-5 conditions
  in closed form); Part C: Solov'ev tokamak in the one-system form, helicoid field with a non-Killing witness.
- `outline.md`: the outline fixed after M30's question list.

## Structure of the draft (section: point)

0. How to read: status tags, AI-only refereeing, notation against the stellarator text.
1. The answer on one page: Theorems 1, 2 (stellarator-symmetric vacuum, conditional) with every hypothesis; what is
   unconditional; what changed since the search brief.
2. The problem: working form, table of forms with pointers, derivation witness -> one system, identities, C and D in
   Boozer terms (M30's formula confirmed), known solutions, why overdetermined (jet count, Garren-Boozer, Grad), vacuum.
3. The landscape: classes and strata; Table 2 (established results); Table 3 (routes tried); the general case and the
   five reasons it is hard; near-axis results.
4. Jets: definition, levels, stages, A_n w = b_n; Proposition (counts, closed form of the conditions); strain form;
   count table; transfer / finite type; worked example; jets versus fields.
5. The theorem as an argument: architecture figure; ideas 1-6; what is not covered.
6. Finite statements: common format; Table 4 (statements); (AX) displayed; real versus complex; kinds of check and
   the B(9) certificate; Table 5 = the ONLY place with the evidence (update here after cluster results); what the
   computations hide.
7. Open questions (9), Table 6.
Appendices: A glossary, B two derivations (C, D in Boozer terms; symbol and characteristics), C the line system,
D Lemma F in more detail, E reproducing.

## Things verified by me (not copied)

- D = (M G' + N I')/(iota M - N), C = p'(MG + NI)/(iota M - N) in the stellarator text's Boozer conventions (hand
  computation, Appendix B); the divergence of the first one-system equation is the two-term form.
- The counts kernel n+5, cokernel (n-2)^2 for n = 2, 3, 4 and the invariant counts through level 5; the closed form of
  the first genuine conditions; W = 2kg; M21's strain identity; the key identity (all in `worked_example.py`).
- Symbol and characteristics of the witness system (hand computation, Appendix B).
- Equation numbers of the stellarator text: from a scratch compilation of `refs/stellarators.tex` (its table of
  contents agrees with `refs/stellarators.toc`): quasisymmetry (301), two-term form (315)-(317), Boozer (140)-(142),
  stellarator symmetry (334). Theorem numbers of Burby-Kallinikos-MacKay likewise (4.2, 4.4, 10.5, 10.7).
- No error found in the sources. Two things worth knowing: (1) the naive count of invariant (chi, u) jets over a second
  jet is off by three against the chi-only count of M25 (three top-level directions per level are invisible to the next
  level's conditions); the guide therefore states the count on the line in M25's form (4 functions, 1 + 3 + 5 + ...
  equations). (2) X18's local theorem holds for smooth germs, not only analytic ones (the report's wording is
  consistent with this).

## Evidence state used in Table 5

`swarm/ORCH/cluster/JOBS.md` up to the entry of 16 Nov 19:50 ((AX) parametric jobs out of memory at 64 GB, resubmitted
with 380 GB after the maintenance window); M26 Section 11; M27 result.md Sections 2, 4; referee addendum 17:30
(B(9) at (1,1,1,1,-1) exact for every k3v0).

## RESUME HERE

1. Read `swarm/M30/review_1.md`. Revise `guide.tex` (keep Table 5 as the single place for evidence; check
   `swarm/ORCH/cluster/JOBS.md` and the bulletin for new (AX) results first).
2. Rebuild: `cd swarm/M29 && latexmk -pdf guide.tex`; check the log for overfull boxes and undefined references.
3. After at most two review rounds: `result.md` (what the document covers, what it leaves out, the open questions it
   states), final status line here, final sync.
