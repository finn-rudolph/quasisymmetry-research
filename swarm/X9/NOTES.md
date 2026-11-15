# X9 writing lane — memory

Status: active, 14 November 2026. Protocol, search instructions, and mission read in order. No previous X9 work. Write only in `swarm/X9/`; no mathematical computations or new research. All git/bulletin operations through `swarm/sw`; no network or package installation.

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

## Next round

1. Read precise statements for M1, M6/M11/X6, M8, M16, X3, X4.
2. Write the section and corrections; sync immediately after the draft is reviewable.
3. Build a local copy in `swarm/X9/build/`, compile, and audit each item against the referee. Only TeX and `.gitignore` in build may be committed; generated files remain ignored.
4. Write result and final sync. No computation is running.
