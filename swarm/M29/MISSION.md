# M29: a human-readable guide to the problem and to what the swarm found

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M29, except where this brief
says otherwise. Cores 0-3 (`swarm/sw run M29 ...`), memory at most 2 GB. No heavy computations are needed.

## Why this lane

The project's owner, a human mathematician, asked for it in these words: they have "currently no clue how the proof even
works on a high level and what the finite algebraic statements are". The goal of the whole project "is not to forcefully
prove some rigorous statement, but to understand the structure of the problem". They want a clean, principled,
human-readable account, so that they understand it themselves and can contribute their own ideas for the next steps.

Everything so far was written by AI lanes for AI referees: lane files, bulletin lines, the chronological report
`reports/quasisymmetry.tex`, and M26's 34-page audit document `swarm/M26/stellarator_vacuum.tex`, which is complete but
was written for checking, not for understanding. Your document is for this human reader.

## The reader

Strong in analysis, PDE and algebraic geometry; some theoretical physics and plasma physics; has read the standard text
`refs/stellarators.tex` (Imbert-Gérard, Paul, Wright, *An Introduction to Stellarators*); not deep in the field.
Consequences:
- Do not explain what that text explains (flux surfaces, magnetic coordinates, Boozer coordinates, quasisymmetry in the
  usual form, stellarator symmetry, near-axis expansions in outline). Cite it precisely instead: section titles and
  equation numbers, or line ranges of `refs/stellarators.tex`.
- Do not explain standard mathematics (Gröbner bases, ideals, Nullstellensatz, Cauchy–Kovalevskaya, unique continuation,
  formal power series). Do explain how the project uses them, and what a computation does and does not establish
  (modulo p versus over Q, what a certificate is, what "guards" are).
- Do explain everything project-specific: the witness form of quasisymmetry, the strata and classes, jets / levels /
  stages, line functions, the finite statements, every lemma that carries weight.
- Wherever you leave out details, give a precise reference: file plus statement number (e.g. "M26, Lemma 21",
  "`swarm/M27/theorem.md` Sec. 2, Lemma F"), section of a paper in `refs/` (the `refs/*.tex` files are the published
  literature the project uses), or line range. "See the lane files" is not a reference.

## What the document must give the reader

1. **The problem**, briefly, in the form the project uses (`SEARCH_INSTRUCTIONS.md`): the equations, the witness /
   symmetry-field form of quasisymmetry and why it is equivalent, why the problem is overdetermined (the counting
   argument, and what the literature says: Garren–Boozer, Constantin–Drivas–Ginsberg, Grad; cite `refs/`).
2. **The landscape**: what is established about the general problem (near-symmetry rigidity, the excluded rank-one
   stratum, class (b), vacuum versus pressure, near-axis results), and which construction routes were tried and why they
   failed, as one compact table with references. The general case far from symmetry is open: say clearly what is known
   about it and why it is hard (memory explosions are a symptom; what is the mathematical reason?).
3. **The stellarator-symmetric vacuum theorem, as an argument the reader can follow.** Architecture first: a diagram
   (TikZ) of the case split (elliptic axis via (AX), M27; degenerate axis via Theorem B of M26 with W != 0 / W = 0 on the
   line; what is not covered). Then the ideas, one at a time: why stellarator symmetry gives a line crossing the axis;
   parity on the line and the line functions; the witness u = grad F x grad G / W where W != 0; why zero strain along
   the line forces a Killing field (propagation lemma) and why a Killing witness contradicts nested tori about an
   elliptic axis; Lemma F (unique continuation at the axis point); the helicoid branch (W = 0). For each step: the
   statement, the idea of the proof in a paragraph, and the reference to the complete proof (mostly M26 and M27).
4. **Jets and the finite statements**, so that the reader really understands them:
   - what a jet is here, levels and stages, why each level's equations are linear in that level's unknowns, where the
     compatibility conditions come from, the counts (unknowns versus equations per level) and where the
     overdetermination starts to bite;
   - a small worked example at low order that the reader can redo by hand or with a few lines of sympy (put the
     script in your directory and make sure it runs);
   - each finite statement ((AX), (P_G), (U), (S), (S0), (R*), and (P)/(B) if you use them) in words and in symbols:
     unknowns, parameters, guards, why it is finite, why it is false over C (complex exceptions) and what that means
     for certificates;
   - how they are checked and what each kind of check means: msolve / Gröbner bases modulo primes, rational
     certificates (example: M22's B(9) at the second jet (1,1,1,1,-1), proved over Q for every k3v0 on 16 Nov by two
     parameter certificates whose targets have gcd c (4 k3v0 - 13)^4: the certificate is an identity sum h_i f_i =
     D(k3v0), checkable by plain multiplication but 13 GB and about an hour of computer time, and it trusts the code
     that generates the f_i), and why symbolic parameters make computations explode;
   - the evidence for each statement as one table, kept in one section so that later cluster results only change that
     section (current state: `swarm/ORCH/cluster/JOBS.md`, the bulletin, the newest referee sections);
   - honestly, what the computations hide: they show that and where symmetry is forced, not why (e.g. the condition C8
     with 32799 terms in M27). What would a structural explanation have to explain?
5. **What is open**, as precise questions the reader could work on, each with what is known and the smallest next
   step: the general case far from symmetry; a structural proof of (AX); an analogue of (AX) at a crossing with W = 0
   (would replace five statements for the degenerate axis); pressure (X36's conditional statement); whatever else you
   find worth stating.

## Standards

- **Status visible everywhere.** Mark each result as one of: proved (with who refereed it: all refereeing so far is by
  AI; no human has checked anything); proved in outline; exact computation over Q; computation modulo primes
  (CLAIM); numerical; open. The authoritative grades are in `swarm/ORCH/referee_round3.md` (newest sections at the end)
  and `reports/quasisymmetry.tex`; when they disagree with a lane's own summary, the referee grade wins. Formal jets are
  not fields: say so where it matters.
- **Do not re-audit the chain** (M26 did that); do not redo proofs in full. But do not copy a claim you do not
  understand: if something does not make sense, check the source, and if it is wrong, post it on the bulletin (tag
  CLAIM or DEAD, with the correction) and say so in the document.
- **Length**: what it takes to be readable, probably 20-35 pages; main text readable in one sitting, details in
  appendices. Prefer pictures and tables to prose where they carry the structure.
- **Format**: `swarm/M29/guide.tex`, self-contained LaTeX (amsart or article; TikZ allowed), compiles with
  `latexmk -pdf` in your directory (build products are not committed; the PDF stays on disk for the reader). Never put
  personal data (names of people, user names, home or cluster paths, e-mail addresses) into the document.
- The orchestrator will copy the final version to `reports/`.

## Read (by line range; your context is finite)

`SEARCH_INSTRUCTIONS.md`; `swarm/ORCH/HANDOFF.md` (sections 1, 3, 8); `reports/quasisymmetry.tex` (Outcome, sections
on reformulations, formal rigidity, and rounds 3-5); `swarm/M26/stellarator_vacuum.tex` (introduction, definitions,
the line, jets, finite statements, theorems, what is not proved); `swarm/M27/result.md` and `theorem.md`;
`swarm/M28/result.md`; `swarm/M25/theorem.md` (line functions); the last ~400 lines of `swarm/ORCH/referee_round3.md`;
`swarm/ORCH/vacuum_U_background.md` (the general vacuum case). For the literature: `refs/*.tex` (titles: `grep -m1
title refs/*.tex`); `refs/stellarators.tex` has a table of contents in `refs/stellarators.toc`.

## A test reader, and how the work proceeds

Lane M30 is a test reader with the owner's background and no knowledge of the project. It reads only your draft, the
references you cite in `refs/`, and `SEARCH_INSTRUCTIONS.md`. It first writes `swarm/M30/questions.md`: what a reader
with this background wants such a document to answer. Read it (when it appears) before you fix your outline.

1. Outline first: `swarm/M29/outline.md` (sections, the one-sentence point of each, figures and tables planned).
   Sync it (tag INFO).
2. Write the complete first draft, compile it, sync with the line "DRAFT 1 ready: swarm/M29/guide.pdf (N pages)".
   Then return to the orchestrator (this counts as condition (a) of the protocol's rule 9). You will be resumed with
   M30's review of the draft (`swarm/M30/review_1.md`).
3. Revise. At most two review rounds; then the final version, `swarm/M29/result.md` (what the document covers, what it
   leaves out, the open questions it states), NOTES.md with a status line, and a final sync.

## Continuation (16 Nov, ~20:30): fresh session on Opus

The first session (Fable) wrote DRAFT 1 and returned; the Fable usage limit is exhausted until 22 Nov, so the revision
is done by a fresh session (Claude Opus 5.5, maximum effort) with the same ID M29, cores and rules. Start from
`swarm/M29/NOTES.md` (RESUME HERE) and `swarm/M29/outline.md`; then read in full: `swarm/M30/review_1.md` (the test
reader's review of draft 1: where it got lost, its summaries, what to cut, its five-minute retelling and the question it
would take first) and `swarm/ORCH/guide_factcheck.md` (the orchestrator's fact check: one wrong cell in Table 5).
Revise `guide.tex` accordingly: fix every place where the reader got lost or summarised wrongly, resolve the
inconsistencies it lists, make the cuts that are justified, and add what it asks for in its section 6 if it fits (one
display with every equation the strain satisfies; one explicit complex non-symmetric jet; the exact statement of
Corollary D with its excluded locus; a derivation of the strain form in an appendix). Keep the length near 30 pages.
Then rebuild, sync with "DRAFT 2 ready: swarm/M29/guide.pdf (N pages)" and return (at most 12 lines, including a list
of what changed in response to each numbered point of the review). A fresh test reader will review draft 2.
