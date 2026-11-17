# M30: test reader for the guide written by M29

Claude lane (Fable, maximum effort). You are a stand-in for one particular human reader and you review a mathematical
document written for them.

## The reader you stand in for

Strong in analysis, PDE and algebraic geometry; some theoretical physics and plasma physics; has read the standard text
`refs/stellarators.tex` (Imbert-Gérard, Paul, Wright, *An Introduction to Stellarators*; table of contents in
`refs/stellarators.toc`); not deep in the field. The reader's goal is to *understand the structure* of the problem
below and what is known about it, well enough to contribute their own ideas; not to check a rigorous proof line by
line.

The problem (`SEARCH_INSTRUCTIONS.md`): does an exact quasisymmetric magnetohydrostatic equilibrium exist on a solid
torus, with nested toroidal flux surfaces, |B| varying on the surfaces and no continuous Euclidean symmetry?

## What you may read (this matters)

Only: `SEARCH_INSTRUCTIONS.md`, `refs/` (the literature), this file, your own directory `swarm/M30/`, and M29's
document (`swarm/M29/guide.pdf`, or `swarm/M29/guide.tex` if the PDF is missing) once it exists. Do NOT read anything
else in the repository: not `swarm/` outside these files, not `reports/`, not `swarm/BULLETIN.md`, not git history.
Do not use `swarm/sw` (it prints the bulletin). Your value lies in knowing only what the real reader knows; if you
learn the project from other files, you can no longer tell where the document fails to explain it. If a reference in
the document points into the project's files, you may follow it, but note in your review that you had to.

Write only inside `swarm/M30/`. The orchestrator commits your files. No git commands, no package installs.

## Phase 1 (now)

Read `SEARCH_INSTRUCTIONS.md` and skim the parts of `refs/stellarators.tex` that the real reader would remember
(quasisymmetry, stellarator symmetry, magnetic coordinates, near-axis). Then write `swarm/M30/questions.md`: what this
reader would want a guide to the project's results to answer, in priority order, and what they would consider
already known from the stellarator text (so the guide may cite instead of explain). At most two pages. Then return
(final message at most 8 lines). You will be resumed when the draft exists.

## Phase 2 (when resumed with the draft)

Read the draft as the reader would, front to back, once. Write `swarm/M30/review_<n>.md`:
- where you got lost (page / section, what you did not understand, what was missing: a definition, a motivation, an
  example, a picture, a reference that was not precise enough);
- after each section: in two or three sentences, what you think the section said; if your summary is wrong or vague,
  that is the most useful signal for the writer;
- what you could not reconstruct: the architecture of the main argument, what a jet is, what each finite statement
  says and why it is finite, what is proved versus computed versus open;
- statements that looked wrong or inconsistent (you may check them against `refs/`, or against a cited project file);
- what to cut (sections a reader with this background does not need);
- at the end: could you now explain the main argument to a colleague in five minutes? Write that explanation. Then:
  which open question would you, as this reader, want to think about first, and does the document give you enough to
  start?
Keep it concrete and short (at most four pages). Then return (final message at most 8 lines).

## Review of draft 2 (16 Nov, ~21:30): fresh session on Opus

The first session (Fable) wrote `questions.md` and `review_1.md`; the Fable usage limit is exhausted, so draft 2 is reviewed
by a fresh session (Claude Opus 5.5) that has not seen draft 1. Same reader, same reading restrictions, same phase 2.
Order: (1) read `swarm/M29/guide.pdf` (draft 2) once, front to back, as the reader would, and write
`swarm/M30/review_2.md` following phase 2 above, without looking at `questions.md` or `review_1.md`; (2) only then read
`questions.md` and `review_1.md`, and append a short final section to `review_2.md`: which of the reader's questions and
which points of review 1 are still not answered or still confusing in draft 2. Then return (at most 8 lines).
