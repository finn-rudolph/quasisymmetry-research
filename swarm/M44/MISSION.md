Last updated 2026-11-18 23:57 by the orchestrator (Claude Opus 5.5)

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

What is known (revised after `PRIOR_ART.md`; read it first):
- C1: an exact (W)-only example on a periodic CYLINDER (Salat-Kaiser straight ellipses with constant eccentricity and
  arbitrary twist alpha(z); `swarm/C1/sk_weak_qs.py`). With a regular axis, closed toroidal lines and B0 varying along
  the axis, (B) dies at first order (kappa = 0) while (W) survives first order (C1 NOTES R8, by hand).
- Already done in (W), not only in Boozer form: Lopez's closed-line vacuum field for any choice of surfaces (round 1;
  C7 Lemma 3 covers its whole class, accepted by the P1 referee); the closed-poloidal-line equilibria of Gomez-Serrano,
  Liehr, Taylor fall under C1's zero-field-axis lemma, which uses the weakest form, and their ellipse twist breaks C1's
  order-2 condition, so they are not (W); Landreman's iota = 2 field and Issan family 1 fail (W) (axis curvature != 0
  where B0' = 0), Issan's N-period families fail the Bmax-Bmin range test.
- Dead for analytic fields: a zero-field or degenerate axis does NOT escape the near-axis obstructions (C1's lemma is
  such an obstruction, in (W)); only pressure cores of rank <= 1 or flat remain (the gaps of K17).
- The ONLY live branch: L2's (regular axis, B0 varying along it, lines closing after one toroidal turn), overdetermined
  at Phi_5 (Phi_6 on the planar stratum). M7 solved it periodically along the axis without a decision; X1 / X14 found
  finite-order zeros (S4 certified at degree 75; planar S5 at 16, 17). Current numbers lean towards an obstruction:
  planar S4 residual 1.9e-6 unconverged, top-order tails about 1e-3, against 1e-8 for the planar S3 control.

## What to do

1. First (1-2 h, decisive): rerun M7's periodic solver (`swarm/M7/`) on the planar stratum at M = 12 and M = 16 until it
   converges, against the planar S3 control (KNOWLEDGE K24: calibrate before reading a stall). If the planar S4 residual
   and its top-order tails stall while the control converges, stop constructing and write the obstruction precisely
   (order, stratum, hypotheses) for `KNOWLEDGE.md`. If S4 converges, go on to S5 and to non-planar strata.
2. Only if 1 converges: turn the periodic solution into an exact (or validated, Krawczyk / Arb) solution at the order
   where the branch closes, then the field: force balance, nested tori, closed lines, |B| varying, no Euclidean symmetry.
3. Acceptance for (W) (corrected): `qslib.acceptance.evaluate()`'s "quasisymmetric" flag uses the Boozer two-term form
   and is FALSE on C1's (W)-only twisted pinch (triple 8e-17, two_term 0.21): read the `triple` residual only. A profile
   test along closed lines must use moments of order m >= 2 (the line average of B^2 is I/T, the same on every line of
   every closed-line equilibrium, so it tests nothing). K13's "|B| constant on the axis" screen is a Boozer screen and
   does not apply to (W). The checker's scripts: `swarm/M44/prior_art_checks/` (`sk_acceptance.py`, `osc_profile.py`).
4. Do not redo the screens and routes listed above as done or dead.

## Deliverable and stop

`swarm/M44/result.md` (and `theorem.md` for proofs): an exact (W)-only example with its verification, or the precise
obstructions found, with evidence levels. Stop when you have one of these, or when your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 12-15; 3 GB per run; one heavy run at a time (four lanes share 15 GB). JAX needs
`MALLOC_ARENA_MAX=2` under the 3 GB limit (`qslib.acceptance` sets it itself).
