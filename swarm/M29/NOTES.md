# M29 notes (the human-readable guide)

**Status (16 Nov, 20:40):** writing `guide.tex`: Sections 1-6 written and test-compiled (figures render); next Section 7 (open questions), appendices A-E, bibliography; then latexmk in swarm/M29 and DRAFT 1 sync.

## Plan

1. Read: SEARCH_INSTRUCTIONS, HANDOFF, report (Outcome, reformulations, rigidity, rounds 3-5), M26 document, M27, M28,
   M25, referee notes (end), JOBS.md, vacuum background; then `refs/` for the literature part.
2. `outline.md` (after M30's question list, if it appears in time), sync INFO.
3. `guide.tex` complete first draft; `worked_example.py` (low-order jets on the symmetry line, sympy, must run);
   compile with latexmk; sync "DRAFT 1 ready: swarm/M29/guide.pdf (N pages)"; return to the orchestrator.
4. Revise after `swarm/M30/review_1.md` (at most two rounds); then `result.md`, final NOTES, final sync.

## Done so far

- Read: MISSION, README, SEARCH_INSTRUCTIONS, HANDOFF, report (all rounds), M26 `stellarator_vacuum.tex` (all),
  M27 `theorem.md` + `result.md`, M25 `theorem.md`, M28 `result.md`, `vacuum_U_background.md`, referee notes from M22
  on, JOBS.md.

- Literature read (by line range): stellarators.tex Secs. 9.3, 10.5, 12.1, 12.4 (equation numbers obtained by compiling a
  scratch copy: quasisymmetry (301), two-term form (315), stellarator symmetry (334)); Landreman-Sengupta (count: 9
  functions / 10 equations at second order; no QS at third order); Constantin-Drivas-Ginsberg (definition, Grad's
  conjecture, overdetermined problem statement); Burby-Kallinikos-MacKay (Thm 4.2, 4.5, 10.5, 10.7, Perspectives);
  Rodriguez-Helander-Bhattacharjee (eqs. 15a-c, 19, 20); Burby et al. 2024 (admissible u); Gomez-Serrano et al.
- M26 statement numbers (from its .aux): Lemma 7 (stellarator symmetry), 10 (witness unique), 17-21 (axis), 22-25 (line
  functions, normal form), 27 (jets), 31 (propagation), 33-35, 36-41 (helicoid), statements 42-48, Prop 53, Thms 56-58,
  Cor 60, Sec. 11 evidence, Sec. 12 not proved, Sec. 15 pressure.
- Counts to present: general vacuum jets: level L has L+5 kernel directions and C(L-2,2) genuine conditions (M16);
  dim Z_L = 28,35,40,42,40,33 at L=4..9; count 20, 0 at L = 10, 11. Symmetry line: 4 real line functions (k,h,a,g), n real
  ODEs at normal level n = 1,3,5,...: levels 1,3 determined (12-dim phase space), level 5 = first overdetermination
  (nominal stage 9); invariant jets: kernel floor(n/2)+3, genuine conditions 0,2,2,6,6,12,12,20 at L=4..11 (X27).

- M30's question list read; its two computations confirmed by hand (D = (MG' + NI')/(iota M - N); div of the first
  one-system equation = div u = 0 = two-term form). Orchestrator's note: lead with the scope of the headline result and
  put a status on every step.
- `worked_example.py` (sympy, 44 s): Part A general jets levels 2-4 (kernel n+5, cokernel (n-2)^2, the level-4 condition
  = Laplace(u.grad|B|^2)(0)); Part B invariant jets on the symmetry line (second jet, W = 2kg, counts 4,4,5,5 and
  cokernel 0,1,1,6, the two level-5 conditions in closed form); Part C Solov'ev in one-system form, helicoid field with
  a non-Killing witness. Checked separately (scratch): M21's strain identity and u(F) = B(u.B) + B.[u,B].

## RESUME HERE

Write `guide.tex` section by section following `outline.md`; compile with `latexmk -pdf` in `swarm/M29/`; then sync
"DRAFT 1 ready: swarm/M29/guide.pdf (N pages)" and return to the orchestrator.
