# M29 notes (the human-readable guide)

**Status (16 Nov, ~23:00): FINISHED.** Final version of `swarm/M29/guide.tex` (31 pages, clean build; all cited paths
exist) after the second and last review (`swarm/M30/review_2.md`); summary in `swarm/M29/result.md`. The orchestrator
copies the guide to `reports/`. Table 5 (Sec. 6.4) is the only place to update when cluster results for (AX) arrive.

Draft 3 = final (after review 2): Table 2 row 6 corrected (Killing WITNESS excludes nested flux tori, M26 Lemma 20; a
Euclidean symmetry excludes nested invariant tori only with dense field lines, L4 Lemma 3; B = e_phi/R); same on p. 3;
14 stage-10 conditions: explicit on stage-9 jets, implicit on 3-jets (float count), Q5 "Equivalently" removed, 5-jet
(proved) vs 3-jet (numerical) reconciled; pressure analytic half tagged proved in outline (referee); App. D remainder
bounds per equation (j = 2, h0 = 0 uses the bound after sigma_0 = 0); [GLT] hedged (author query in refs/); [BKM]
quote marked as paraphrase; symbol analysis moved into 4.1; App. C (line system) merged into 5.6; Table 3 cut to one
paragraph (2026 papers cited by refs/ path), bullets after Thm 2 moved into Table 2 rows, near-axis merged into 2.3(b),
App. E dropped; added: flat metric with three prescribed entries (M28 Sec. 0 / C6), jets with pressure (X18 Sec. 1),
hidden symmetry (refs/generalized_grad_shafranov.tex l. 326), S as two functions, Positivstellensatz, no complex
exception known for (AX) ((ii-b) holds mod p for all complex (h, g)), Q7 coordinates (theta vs t).

## Files

- `guide.tex`: the guide (amsart, TikZ). Build products (`guide.pdf`, `.aux`, ...) are git-ignored and stay on disk.
- `worked_example.py`: worked example (sympy only, 80 s): `.venv/bin/python swarm/M29/worked_example.py` from the
  repository root, or `swarm/sw run M29 swarm/M29/worked_example.py`. Part 0: key identity, strain form, transport
  identity L_u Hess chi = L_B S + sym grad[u,B]; Part A: general jets, levels 2-4 (kernel n+5, cokernel (n-2)^2, the
  level-4 condition = Laplace(u.grad|B|^2)(0)); Part B: invariant jets on a symmetry line (second jet, W = 2kg, the
  level-3 relation 2a chi_xxz = ..., counts through level 5, the two level-5 conditions; kernel dimensions of levels
  2-10 at a = 1 and a = 0 agree: floor(n/2)+3, 48 coordinates at stage 10); Part C: Solov'ev tokamak in the
  one-system form, helicoid field with a non-Killing witness; Part D: complex solution chi = z + zeta^3,
  u = e_z + zeta^2 (1,i,0) of E with non-zero nilpotent strain.
- `outline.md`: the outline fixed after M30's question list (with a list of structural changes).

## Structure of draft 2 (section: point)

0. How to read: status tags, AI-only refereeing, notation table (with the letters that changed: N jet order, N_fp,
   cal T / cal D, I segment, K_B), first-reading hint.
1. The answer: Thm 1 (elliptic axis; status: via (AX) PROVED IN OUTLINE because M25's line ODEs are "in outline",
   via (P_G),(U),(S) PROVED); Thm 2 = near-symmetry rigidity (X15 Thm 1 + Cor 1) displayed with quantifiers, regularity
   impossible for 6 <= L <= 8 (Krull + count table; my argument), list (X18, X25 Thm A, X26, X25 Thm G/Cor H, X17/X22);
   structural theorems; general case open; what changed.
2. The problem: forms; one system; identities; Boozer C, D; known solutions; counts (N-jets, 4N+8 explained;
   Garren-Boozer "argued"; Plunk-Helander remark, not checked); vacuum set-up rewritten (definition (u, psi), why E,
   key identity (6) here, where |B| went).
3. Landscape: classes; U vs W (W != 0 <=> dF^dG != 0 on solutions; G(0) = -2a h13; M18 Prop 4); Table 2 without the
   middle block (class (c) row as a full statement); routes; general case with the reconciled stage-10 count
   (28 on 23 = 14 + 14 on 14 + 9); near-axis cut to six lines.
4. Jets: definition (normal form u(0) = (a,0,1)); Prop counts; strain form with Lemma A' stated correctly
   (L_chi(S_v) = 0 automatically for div v = 0, S_v B = 0; content only on jets); display (12) of every equation S
   satisfies; counts table with 3n+14 explained; Prop 7 = M21 Corollary D exactly; worked example incl. a = 0.
5. Theorem as an argument: figure (right column = second reading); ideas 1-5; Idea 5 now contains the line system
   ((18) dictionary s, U; (19) R1, cal T11, cal D11: five real equations, four independent; 12-dim phase space;
   symmetric family with free a(x) where pivot sa = 0) and Lemma F with the h0 = 0 case (Im cal D11); 5.7 second
   reading: Thm 13 (degenerate axis) + helicoid fields; 5.8 what is proved / not covered (history cut).
6. Finite statements: format; Table 4 (first row (AX), rest second reading); (AX) with g = 2(h - r), size 48/40 and
   the reduced sizes (M27 result Sec. 4); real vs complex with Example 16; checks; what slices say about free
   parameters; certificate example (5 lines); Table 5 one line per statement (fact-check correction applied);
   what the computations hide (kept).
7. Open questions (Q1 human check ... Q8), Table 6.
Appendices: A glossary; B three derivations (Boozer C, D; the strain form step by step + linearised Ricci meaning;
symbol); C line system (R1 vs S1 explained); D Lemma F in detail (h0 = 0 corrected); E reproducing (plain python).

## Things verified by me (not copied)

- D = (M G' + N I')/(iota M - N), C = p'(MG + NI)/(iota M - N) in the stellarator text's Boozer conventions (hand
  computation, Appendix B); the divergence of the first one-system equation is the two-term form.
- The counts kernel n+5, cokernel (n-2)^2 for n = 2, 3, 4 and the invariant counts through level 5 and the invariant
  kernel dimensions through level 10 at a = 1 and a = 0; the closed form of the first genuine conditions; W = 2kg;
  the strain form (derived by hand, Appendix B, and checked); the transport identity; the key identity.
- (R_L) of X15 cannot hold for 6 <= L <= 8: (R_L) makes Z_L a manifold of dim 3L+14 near s, Krull gives every
  component of Z_L dimension >= params - conditions = 40, 42, 40 > 32, 35, 38 (not refereed; stated as mine).
- Lemma A' of M21: L_chi(S_v) = 0 for EVERY v with div v = 0, S_v B = 0 (so the conditions are automatic on actual
  solutions; they have content on jets only). The draft-1 wording ("the conditions express that Bochner survives")
  was kept as interpretation but made precise.
- Lemma F, h0 = 0: Re nu = 0 comes from Im D11 at X^(j-2) (coefficient 8 g0 (j-1)j(j+1)(j+2)), and 2 sigma_1 =
  -(j+2) Im nu from Re T11 at X^(j-1) (M27 theorem.md Sec. 2 (v)); draft 1 showed only the T11 coefficient.
- R1 (42 terms) and S1 (48 terms): the same order-1 equation in (k,h,a,g) resp. with s (M25 Prop. 4).
- Equation numbers of the stellarator text from a scratch compilation of `refs/stellarators.tex`: (301), (315)-(317),
  (140)-(142), (334); BKM Theorems 4.2, 4.4, 10.5, 10.7.

## Evidence state used in Table 5

`swarm/ORCH/cluster/JOBS.md` up to the entry of 16 Nov 19:50 (no later entries at 22:00): (AX)(ii-a) parametric run
AXP2 at 65521 running since 15:08, not finished; (AX)(i) parametric (AXP1, M25 AX) not started; guard loci of (ii-a)
out of memory at 64 GB; all pending (AX) runs resubmitted with more memory, after the maintenance window (17 Nov).
M26 Section 11; M27 result.md Sections 2, 4; referee addendum 17:30 (B(9) at (1,1,1,1,-1) exact for every k3v0).
The guide states only "cluster runs not finished" (the review asked for no memory sizes or queue states).

## RESUME HERE

Nothing left to do for M29. If resumed: only update Table 5 (`guide.tex`, Sec. 6.4) from `swarm/ORCH/cluster/JOBS.md`,
rebuild with `latexmk -pdf guide.tex`, sync.
