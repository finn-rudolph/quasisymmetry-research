# X9 writing lane — memory

Status: COMPLETE, 14 November 2026. Final draft, corrections, referee audit, build and result are ready for the orchestrator; no work or runs remain active. Protocol, search instructions, and mission read in order. Write only in `swarm/X9/`; no mathematical computations or new research. All git/bulletin operations through `swarm/sw`; no network or package installation.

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
- Wrote `round3_section.tex` (229 lines) with the requested opening and five subsections, all ended lanes, and X1/X7/X8 TODOs. Wrote `corrections.md` with report quotations, line numbers, replacements, and separately identified corrections that existed only in referee/lane/bulletin notes.
- Read precise statements in M1, M12, M14, M16, M8, M11, X2, X4 and X6. Later sources win over superseded notes; no unrefereed updates from running lanes were added.

## Item-by-item referee audit

Audit completed against all 573 lines of `swarm/ORCH/referee_round3.md`. Ranges below are referee lines, not draft lines. Each draft item was reread against its source; all ended lanes M1–M16 and X2–X6 are present. The table also records the exact limits kept in the text.

| Draft item | Referee section / lines | Verdict | How stated / audit decision |
|---|---|---|---|
| Opening and running lanes | README round-3/Codex roster; X9 mission | Roster, not a mathematical result | M1–M16 ended; X2–X6 ended; X1/X7/X8 running at the writing cutoff. Only refereed findings included. |
| Theorem C, Boozer | M12, 303–333 | ACCEPTED | Local class-(c) normal form, nonzero grad p and B, positive metric; C^10 and adapted 9-jet near A/C/D. C0 nonzero. k(psi)u Killing, C/D flux functions. No global or arbitrary-seed assertion. |
| Theorem C, general | X2, 405–429 | ACCEPTED | C^12 and adapted 11-jet; exact open-set acceleration, frozen-rank and 507-minor hypotheses stated. Bound is 36 top-three dimensions. Characteristic-zero argument includes structural bounds, not modular rank alone. |
| Curvature-lift mechanism | M12, 315–319; X2, 409–424 | ACCEPTED, symbolic identities reproduced | Allowed variations make R_tt second-order symbol zero; other five Ricci rows carry full curvature. No new proof added. |
| Theorem B boundary and accident | M6, 130–149; M11, 275–288 | ACCEPTED after M11 closes A3 | C^9, connected region, grad p/B/C nonzero, normalised label; formally symmetric boundary; exact Theta formula; A1/A2/A4 retained. Bad-jet codimension is not confused with dimension of its spatial preimage. |
| Global B and repaired B2' | M6, 146–158; M11, 286–294 | ACCEPTED under stated hypotheses | Closed bad set, empty interior, connected complement for extension of an existing Killing region; B2' retains finite nondegenerate critical orbits and nearby local regularity. No unconditional statement. |
| X6 limit-image bundle | X6, 512–518 | ACCEPTED | Rank 16 in reduced matrix; curve-independent containing space, equality only for generic-rank curves; curvature/shear zero separately, not together. Generic local regularity only on nonempty Zariski-open parts of the axisymmetric GS strata. |
| X6 counterexamples | X6, 519–531 | ACCEPTED | Rational critical saddle defeats sufficient E-intersection criterion, not original rank criterion or Theorem B. Determinant -347003/25 copied from source. Isodynamic example only illustrates necessity of hypotheses. |
| M8 kernel and failure set | M8, 222–237 | Computational identification accepted; codimension proof sketch accepted | V(B) quotient by Killing fields; 7-jet direction and 8-jet witness. Explicitly calls codimension-nine result a proof sketch with unwritten finite-field-to-rational step. Local Killing conclusion uses complement of closure(Z2). |
| M8 interpretation | M8, 238–245; X5, 486–496 | Referee's required reading | Nonzero strain supplies its own witness; class (b) contains the non-symmetric problem and is not an extra scalar obstruction. Does not infer magnetic non-symmetry from non-Killing u. |
| Conjecture T | M14, 344–350 | ACCEPTED counterexample | Strong-QS direction-field family, twist/curvature/divergence nonzero, translation symmetry, graph surfaces; not toroidal. |
| Lemma F | M14, 352–357; M14 lemma_tori.md for precise hypotheses | ACCEPTED | Solid torus around closed axis, independent tangent B/u, dense irrational tori, nonvanishing div n and u.n on a dense set; globally defined frame symmetry. Analytic continuation for local Killing fields; no shell or monodromy extension claimed. |
| M1 axis lemma and rank application | M1, 7–37 | Lemma A and Proposition B ACCEPTED; Corollary C conditional | C^2 witness, C^3 label, definite transverse Hessian and C=c(psi); normalise C=1. Axis strain not identically zero. Formal rescaling and finite near-axis control explicitly assumed, not constructed. |
| M4 torus identities | M4, 50–69 | Divergence argument and asymptotic torus exclusion ACCEPTED | Regular-locus identity repeats Theorem A. Nowhere-zero everywhere-asymptotic field on compact surface excluded; analytic propagation stated; smooth local and nonlinear class-(b) cases left open. |
| M2 affine chart formulation | M2, 99–102 | ACCEPTED level-counting argument | Fixed-low-jet extension linear. Kept separate from numerical solution existence. |
| M16 witness formulation and X3 cutoff | M16, 376–380; X3, 455–459 | ACCEPTED | C nonzero flux function, normalise C=1; four witness equations. Non-Killing branch requires strain. Vacuum cutoff 2h>L+1; does not change M2 convention. Omitted unreviewed chi-only formulation and X3 stage-2 normal form. |
| X3 stage-9 certificate | X3, 460–470 | ACCEPTED computer-assisted proof | Exact finite jet only, degrees 9/8, 33-dimensional family, nondegenerate invariants and no Killing symmetry of chi 5-jet; interval/IEEE754 assumptions stated. No stage-10 or field-existence conclusion. |
| Explicit germ and Lemma R | X4, 555–564; X5, 477–485 | Lemma E ACCEPTED; R accepted in outline; chart all-orders zero ACCEPTED | Formula and nonzero A/alpha/k copied from force_balance.md. Translation symmetry, p_z nonzero, multivalued annulus, no compact tori stated. Classification only inside M14 regular twisted chart with u(p)=0. |
| All-orders consequence | X5, 486–496 | ACCEPTED correction | Class-(b) jets never end. Stage counts target magnetically non-symmetric part; Lemma F invoked only with its global hypotheses. Initial FOUND tag explicitly withdrawn. |
| Germ deformations | X4, 565–573; X5, 500–502 | CLAIM, exact finite-field / float64 | Both quadratic null mixtures fail exhaustive cubic tests at two primes; all relevant lifts included. No real-rigidity claim, characteristic-zero transfer and other bases left open. |
| Chart evidence | M2, 103–123; M9, 251–267; M15, 433–448; X5, 497–503 | High-precision/float CLAIMs; exact modular counts accepted as computation | 8–10 stages and residuals, no certified radius. M9 overrides old M2 R interpretation. Counts 15/25/32/45/64 and increments 19/27 stay counts; valley decreases not a zero or minimum. X5 derivative correction and scale-normalised deterioration retained. |
| Hidden symbol / torus tests | M2, 121–123; M4, 60–69; M8, 246–247 | Numerical identification and exact finite tests, CLAIM | No full lower-order hidden equation asserted. Surface ranks are evidence at sampled seeds. Pointwise witness is floating-point evidence at one jet. |
| Vacuum stage-10 evidence | M16, 381–395; X3, 471–473 | Exact computations + count; negative numerical CLAIMs | 28 conditions on 23-dimensional quotient is not nonexistence. 12 paths and guarded endpoints inconclusive; strong strain alone insufficient. |
| M3 obstruction structure | M3, 77–95 | Structure ACCEPTED with support qualification; zeros/floors CLAIMs | Formula exact at fixed seed for modes 0, ±n; no unrestricted multimode theorem. 0.09557 and 7.8e-13 are numeric. No bounded fourth-order zero from two seeds and no fifth-order seed, not universal obstruction. |
| M10 dependence and degeneracy | M10, 197–216 | CLAIM / heuristic count | Derivative evidence at three stellarator-symmetric n=2 points, not global factorisation. Three parameters/four components is a count. Other modes/asymmetric bases open; 3D vacuum tower not run in those lanes. Codimension/large-step corrections identified as numerical. |
| M5/M13 optimisation | M5, 163–179; M13, 535–551 | Float64 CLAIMs; radius correction accepted | M5 max-mode/rms distinguished from M13 six-line objective. Local Hessian only ten directions. One-basin quartic/cubic scaling, resolution caveat and QH incompleteness. (1,2) explicitly quartic. |
| M7 closed-line tests | M7, 183–193 | CLAIM, partial | Float64 degrees ~26, target ~63, convergent control; no resolved target M=12 floor attributed to the referee. X1 remains running. |
| Other finite tests | M14, 359–365; X6, 529–531 | CLAIM | Strong-QS deformations without force balance only through tested order; F19 scan not a proof of weak G1. |
| Corrections and open list | Full referee, especially later M9/X5 corrections | Endpoint verdicts govern | All requested corrections appear in draft or explicitly detailed companion corrections.md. Source sentences and original report lines supplied; no report lines invented for statements only in lane/referee notes. Open list does not claim present results from running lanes. |

## Compilation and validation

- `prepare_build.py`, run via `swarm/sw run X9`, copies the unmodified report and inserts only the new section before `\\section{Files}`. It asserts the length range, five subsections, lane coverage, exactly three running-lane TODOs, no duplicate labels and no unresolved static references. Hashes and source line counts are in `runs/build_manifest.json`.
- The first helper check mistakenly counted the opening paragraph as a sixth subsection; corrected to five. The first real LaTeX run caught an unbraced `\\B` in a subscript; fixed in the draft. A new overfull inline projection formula was changed to a display. These errors are resolved.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error` compiles the private copy successfully. Final log has no errors or undefined references. The final 242-line section gives a combined report of 25 pages. Extracted PDF text was inspected for headings, formulas, evidence qualifications and the running-lane text.
- A private unchanged baseline also compiled, confirming that the remaining LaTeX-release warning and 4.69255pt overfull line in the old Files paragraph (original lines 792–799) are pre-existing. The new section adds no overfull boxes. No package or format installation attempted.
- All PDFs, aux/log/fls/fdb files, build copies and extracted text are ignored by `build/.gitignore`. Build command output and manifest are small plain-text files in `runs/`.
- Original report/referee hashes still match the initial build manifest. No reports/src/other-lane files were edited. No research runs or background jobs are running.

## Handoff

The final build includes the X5 derivative correction and M10 numerical corrections. `runs/validation.txt` records passing checks and unchanged source hashes; `result.md` is the final lane summary. No further X9 work is needed. The orchestrator reviews/merges `round3_section.tex` and the proposed edits in `corrections.md`, and later fills the three running-lane placeholders after refereeing X1/X7/X8.
