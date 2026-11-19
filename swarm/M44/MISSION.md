Last updated 2026-11-18 23:41 by the orchestrator (Claude Opus 5.5)

# M44: an exact weakly quasisymmetric (W) equilibrium with nested tori (round 8, long shot)

You are lane M44 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md` (in particular
"Which definition"), `rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K12, K13, K17, K24, K25, K26, K30), and `PRIOR_ART.md` in
this directory.

## Question

On a surface where every field line closes, the symmetry-field / triple-product form of quasisymmetry ("weak QS", (W);
Rodríguez, Helander, Bhattacharjee 2020, `refs/quasisymmetry_conditions.tex` l. 176-239) is strictly weaker than the
Boozer form: (W) means that every field line of the surface carries the same profile of |B| along the line, up to a
shift; C = u.B and D are then only constant along each line (`swarm/C1/NOTES.md` R2; `swarm/L2/closed_line_near_axis.md`).
The user's decision (18 Nov): a nonexistence proof is wanted for the Boozer form, but an exact example that is
quasisymmetric only in the weak sense (W) and otherwise meets conditions 1, 2 and 4 of `PROBLEM_STATEMENT.md` (exact
force balance, nested tori around one closed axis, |B| varying on the surfaces, no continuous Euclidean symmetry) would
be of real interest. Your task: find one, or a precise obstruction.

What is known (read the files; do not repeat dead ends without a new ingredient):
- C1: an exact (W)-only example on a periodic CYLINDER (Salat-Kaiser straight ellipses with constant eccentricity and
  arbitrary twist alpha(z); `swarm/C1/sk_weak_qs.py`); with a regular axis and closed toroidal lines, (B) dies at first
  order (kappa = 0), (W) survives first order with curvature ~ dB0/dl (C1 NOTES R8, by hand).
- L2, M7, X1, X14: the closed-toroidal-line branch around a regular axis in (W): finite-order zeros exist (X1: S4
  certified at Taylor degree 75; X14: planar S5 zeros at degrees 16, 17), S5 near degree 30 and non-planar strata
  undecided, no periodic axis; bending the twisted elliptic pinch on a shell fails at first order in curvature (L2).
- Isodynamic and degenerate branches are closed (K17): |B| constant along closed lines with grad p != 0 is isodynamic;
  B.grad B = 0 with closed curved lines is Euclidean-symmetric (C3).

## What to do

1. First (cheap, possibly decisive): screen the known exact non-symmetric equilibria and vacuum fields with closed lines
   for (W) rather than for Boozer QS: the closed-poloidal-line equilibria of `refs/grad_conjecture_counterexamples.tex`
   (zero-field axis; "non-symmetric equilibria in abundance"), the closed-line vacuum field of
   `refs/vacuum_closed_line_field.tex`, and any family where all lines close on an open set of surfaces. Test: on each
   surface, do all field lines carry the same |B| profile up to a shift? (`qslib.acceptance` gives the triple-product
   residual; for closed lines compare the profiles directly.) Earlier screens tested the Boozer form only.
2. Construction routes (choose by what step 1 and the prior-art check show): a toroidal version of C1's twisted family
   with twist varying along a closed axis (not a bending of the straight one); a zero-field or degenerate axis (where the
   near-axis obstructions do not apply); the closed-line equations of `swarm/L2/closed_line_near_axis.md` Sec. 1 solved
   globally (periodicity along the axis) instead of as a Taylor series; an integrable reduction of "every line has the
   same |B| profile".
3. Any candidate: exact verification (symbolic identity or 40-digit check, `rules/COMMON.md` Standards), compact nested
   tori (not a cylinder or open tubes), no Euclidean symmetry (`qslib.acceptance.killing_defect`), |B| not constant on
   the surfaces, and the field lines on the test surfaces closed. Post a candidate as `CLAIM` with what passed; it is NOT
   a `FOUND` for the problem as stated (that needs the Boozer form).
4. If every route fails, write the obstruction precisely (which condition breaks, at which order, under which
   hypotheses) for `KNOWLEDGE.md`.

## Deliverable and stop

`swarm/M44/result.md` (and `theorem.md` for proofs): an exact (W)-only example with its verification, or the precise
obstructions found, with evidence levels. Stop when you have one of these, or when your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 12-15; 3 GB per run; one heavy run at a time (four lanes share 15 GB). JAX needs
`MALLOC_ARENA_MAX=2` under the 3 GB limit (`qslib.acceptance` sets it itself).
