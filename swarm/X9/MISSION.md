# X9: draft the round-3 section of the report (writing lane, no new mathematics)

Codex lane. Protocol: `swarm/README.md`, with your ID X9. Your cores are 0-3. This lane writes; it does not
compute new results. Write only inside `swarm/X9/` (never edit `reports/`): the orchestrator reviews your draft and
merges it into `reports/quasisymmetry.tex` itself.

## Task

Draft a new section for `reports/quasisymmetry.tex`, to follow `\section{Round 2: ...}\label{sec:round2}` (lines
~616-772) and precede `\section{Files}`:

    \section{Round 3, 14 November 2026}\label{sec:round3}

covering the ended lanes M1-M16 (Claude) and X2-X6 (Codex). Lanes X1, X7, X8 are still running: give each one line
("running at the time of writing", with its question) and leave a LaTeX comment `% TODO X1/X7/X8` where their results
will go.

**Source of truth: `swarm/ORCH/referee_round3.md`** (the orchestrator's referee report, one section per lane). Every
statement in your draft must match the referee's verdict for it: what was ACCEPTED as a proof is stated as proved
(with its hypotheses, exactly as narrow as the referee states them); CLAIMs (numerical or finite-field evidence) are
stated as evidence, with the evidence level; corrections and withdrawals the referee lists must appear. Use the lanes'
own `result.md`, `theorem.md`, `NOTES.md` only for precise formulas and hypotheses, never to upgrade a verdict. Do not
add claims of your own. When the referee and a lane disagree, the referee wins. Also read `swarm/README.md` (sections
"Round 3", "Round 3, continued" and the Codex section) for the roster and dates.

Structure (follow the style of `sec:round2`: plain, compact, `description` lists, `\path{}` for files, the report's
macros such as `\B`, `\uu`, `\J`):
1. A short opening paragraph: the lanes, how they were run (Claude lanes M1-M16, Codex lanes X1-X9), refereeing.
2. `\subsection{Proved and refereed}`: Theorem C (M12 Boozer form, X2 general form, with exact hypotheses), M6/M11/X6
   on Theorem B (what is now proved, what is open), M8 (P-failure set, class (b) is the whole non-symmetric problem),
   M14 (Conjecture T false; Lemma F), X4 Lemma E/R (the explicit translation-invariant class-(b) family), X3 (the
   validated stage-9 vacuum certificate; the affine cutoff 2h > L+1), M1, M4, M16 formulation, and the others the
   referee accepted.
3. `\subsection{The magnetically symmetric class-(b) germ}`: X4/X5's explicit field (formula), why it is not a
   solution, and what it changes (class-(b) jets never end; stage counts can only exclude magnetically non-symmetric
   class (b); Lemma F excludes it on nested tori; its symmetry-breaking deformations are obstructed at cubic order,
   finite-field evidence).
4. `\subsection{Evidence (not proofs)}`: the stage counts (M15 exact chart counts; M16's vacuum count), searches
   (M15, X3, X5), near-axis (M3, M10, M13), closed lines (M7), and other CLAIMs, each with its evidence level.
5. `\subsection{Corrections to earlier sections}`: from the referee report: M1's correction of the round-2 sentence
   on the helical vacuum axis ("rank stays 163"); M5's correction of L1's radius labels; M9's correction of my M2
   note; M15/X5's correction of the reading of M9 (class (b) at stage 11); M13's (1,2)-mode correction; anything else
   the referee lists as a correction. Quote the sentence of the earlier section that is affected (with its line in
   `reports/quasisymmetry.tex`) so the orchestrator can fix it.
6. `\subsection{Open after round 3}`: a short list.

Length: comparable to `sec:round2` (about 150-250 lines of LaTeX). Precision over completeness: fewer items stated
exactly beat many items stated loosely.

## Checks before you finish

- Compile: copy `reports/quasisymmetry.tex` (and whatever it `\input`s or needs) into `swarm/X9/build/`, insert your
  section before `\section{Files}` there, run `latexmk -pdf` (or pdflatex twice) in `swarm/X9/build/`, and fix every
  error and undefined reference. Do not commit PDFs or LaTeX aux files (add a `swarm/X9/build/.gitignore` with `*`
  except the .tex if needed; `swarm/sw` refuses files over 2 MB anyway).
- Go through your draft item by item against `referee_round3.md` and record the check in `swarm/X9/NOTES.md`
  (item -> referee section -> verdict -> how stated).

## Output

`swarm/X9/round3_section.tex` (the section only, ready to paste), `swarm/X9/corrections.md` (the list of earlier
sentences to fix, with line numbers and proposed replacement text), `swarm/X9/NOTES.md`, and `swarm/X9/result.md`
(short: what is in the draft, what is left for X1, X7, X8).
