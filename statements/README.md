Last updated 2026-12-19 by the brief writer of M275 (Claude Opus 5.5)

# statements/

The clean, self-contained problem statements that brief writers have written, kept for reuse
(`rules/BRIEF_INDEPENDENT.md`; until the drafts move there, `swarm/ORCH/drafts/BRIEF_INDEPENDENT.md`). Before reusing
a statement, check that it states exactly what is asked.

Each statement has two files:
- `<name>.md` is the statement itself, verbatim, exactly as it is handed to a lane. It has no `Last updated` line,
  which makes it an exception to `rules/COMMON.md`.
- `<name>.dictionary.md` is for referees and brief writers. It names the graph fact the statement states and the form
  chosen, maps the conventions to the graph's, and records how the statement was checked against the code.
Scripts of a check that belong to no lane directory go into `<name>.checks/` (so far only `AX.checks/`).

The statements:
- `AX.md` states [71997388], (AX) at finite stages: vacuum, a crossing with W != 0, parts (i), (ii-a), (ii-b), for
  all real g0 != 0.
- `AX0.md` states [67940337], (AX0): vacuum, a crossing where W has a simple zero on the line, jets (chi, u), parts
  (i) and (ii).
- `AXp.md` states [5120c321], (AX_p): pressure, parts (i), (ii-a), (ii-b), on the elliptic region with p0 != 0.
- `N_closed_axis.md` states (N), no closed elliptic axis for strongly quasisymmetric vacuum fields (the conclusion of
  [6493f896] without its hypothesis), as h_F >= 0 for QS germs along a closed curve, with the near-axis objects
  (normal bundle, D = nabla + M, levels). Not a finite-stage statement.
- `degenerate_axis.md` states M126's degenerate-axis problem (`swarm/M126/REVIEW.md`, open question 2): are the
  closed solutions of the small-W limit equations circles; first target near a circle without a frequency bound.
  M126's system reduced to one conservation law and one complex ODE (E2, E3 are consequences). No graph fact yet.
- `area_condition_vacuum.md` states the area condition in vacuum (R16 STRATEGY P1; the vacuum analogue of
  [5c4e1065], with the companion [2f603818]) for QS vacuum fields on flat (not necessarily Euclidean) tubes around an
  elliptic axis with W != 0: does flatness force u(|u|^2) = 0; does (L_u g)(u, grad psi) = 0 force Killing. Not a
  finite-stage statement. For tubes in R^3 question A is (N) (see the dictionary).
- `invariant_curves_surfaces.md` states the dimension-1 and -2 part of the proof of (N): at fixed complex constants
  with delta h_F != 0, no D-invariant curve or surface with t not constant, D != 0 and the eight rows (the surface
  half of [a282cf5c] and [c398917b] at h_F != 0; already proved, restated for M146's single-argument lane). Its rows
  are attached files (`swarm/M146/attach/rows/`).
- `threefold_dominance.md` states the dominance part of [5d4db2d5] (X78 verdict 1): at fixed complex constants with
  delta != 0, a D-invariant threefold with t not constant and the eight rows dominates the positions (t, c, d).
  Already proved, restated for M148's geometric lane. Same chart, field and rows as `invariant_curves_surfaces.md`
  (attached files `swarm/M146/attach/rows/`).
- `N_proof_nodes.md` states, without proofs, the nodes of the proof of (N) [2f15dd88] in S2's map (R17): the field
  step, the levels with the printed level-3 condition C3, the reduced system with facts (R1)-(R5), the core (T*) and
  its parts (P1)-(P5). Written for M150's literature lane (S2-8); reusable for formalization scoping. Attachments:
  `swarm/M146/attach/rows/`, `swarm/M150/attach/source_rows/` (staged by `swarm/M150/brief/stage.sh`).
- `N_periodic.md` states (P): every real-analytic periodic solution (t, q) of the level-<=5 near-axis system at real
  constants with h_F < 0 is constant (the frame-quotient state of a closed axis; closure in R^3 dropped). (N)
  [2f15dd88] follows from it by the endgame; it follows from [38754102]. Written in the q-form (rows regular where
  Q = 0); its rows are attached files (`swarm/M149/attach/rows/`). For M149's periodic-orbit lane.
- `T_level5.md` states (T) [a6f912ca] in the guarded rows form at every complex profile with delta != 0 (no
  invariant S of dimension >= 2 in Z with D != 0; both parts [a282cf5c], [30ee138c] proved), and in Part B the field
  origin of D and the rows (pairs, profile constants, levels, the reduction to the chart, constant solutions =
  Killing). For M163's conceptualization lane. Rows: `swarm/M146/attach/rows/`; source rows of levels 3-4:
  `swarm/M150/attach/source_rows/` (staged by `swarm/M163/brief/stage.sh`).
- `qs_filling_rigidity.md` states `QS.Rigidity` (fc0f10e6, frozen in `lean-pressure/statements/Rigidity.md`, which
  stays the source of truth) without project links, as a known theorem: quasisymmetric fillings, Boozer angles, the
  six conclusions. For M275's definitions lane.

In AX, AX0 and AXp, each part holds at its own finite stage, which may depend on the parameter point.

`KNOWN_THEOREMS.md` (not a statement, no dictionary): the known theorems and main open questions in plain terms, each
with its evidence and graph id, for the briefs of bare-question exploration lanes (X72's referee; the user); dated in
its first line; update it when the graph changes.
