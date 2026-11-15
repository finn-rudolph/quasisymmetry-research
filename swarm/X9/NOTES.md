# X9 writing lane — memory

Status: first complete draft written, 14 November 2026; compilation and item audit next. Protocol, search instructions, and mission read in order. No previous X9 work. Write only in `swarm/X9/`; no mathematical computations or new research. All git/bulletin operations through `swarm/sw`; no network or package installation.

## Scope and decisions

- Deliver a 150–250-line section for insertion before `\\section{Files}` in `reports/quasisymmetry.tex`, plus corrections with original line numbers, an item-by-item referee audit, and a final `result.md`.
- Source of truth: `swarm/ORCH/referee_round3.md`, 573 lines at initial read. Read completely. Cover M1–M16 and X2–X6; reserve X1/X7/X8 as running, as the mission requests. X9 is the writing lane.
- Important ordering: the referee's later M9 note corrects its M2 interpretation; X5 supersedes M15's open question about whether all class-(b) jets end. They do not: an explicit magnetically symmetric, non-Killing-u analytic germ survives all orders. No result on global nested tori follows.
- Keep accepted proofs, computer-assisted certificates, finite-field computations, floating-point evidence, and speculative counts visibly distinct. In particular M8's codimension argument is an accepted proof sketch, not a fully detailed characteristic-zero proof; M8's operator identification is computational.
- Theorem C has different hypotheses: Boozer form C^10/adapted 9-jet (M12), general form C^12/adapted 11-jet (X2), only near the stated seeds/open set, grad p and C nonzero. Theorem B remains conditional after X6.
- Lemma F must include its global solid-torus setting, dense irrational tori, and nonvanishing div n and u.n on a dense set of tori. Do not silently claim it for shells or arbitrary closed-line foliations.
- Some required corrections concern referee/lane notes, not sentences already present in the report. Record that explicitly instead of inventing report quotations or line numbers.

## Work completed

- Read report preamble, round-2 structure, current open items and relevant earlier statements. No external TeX inputs or bibliography found. `latexmk` and `pdflatex` are installed.
- Read M14's Lemma F and X2's theorem for exact hypotheses; located remaining proof files for targeted reading.
- Searched repository and ancestor instruction files; no applicable AGENTS.md found.
- Wrote `round3_section.tex` (229 lines) with all six requested subsections, all ended lanes, and X1/X7/X8 TODOs. Wrote `corrections.md` with report quotations, line numbers, replacements, and separately identified corrections that existed only in referee/lane/bulletin notes.
- Read precise statements in M1, M12, M14, M16, M8, M11, X2, X4 and X6. Later sources win over superseded notes; no unrefereed updates from running lanes were added.

## Next round

1. Build a local copy in `swarm/X9/build/`, compile, and audit each item against the referee. All build products will be ignored; retain a reproducible copy/build helper and text validation summary.
2. Fix any wording or LaTeX defects, write result and final sync. No computation is running.
