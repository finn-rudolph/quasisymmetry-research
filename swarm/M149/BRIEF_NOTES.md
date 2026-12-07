Last updated 2026-12-06 22:45 by the brief writer of M149 (Claude Opus 5.5)

# M149: brief notes

Problem as agreed (R17 `LANES.md`, S2-9; `rounds/R17/N_proof_map/proof_map.tex`, Follow-ups item 9): use the closed
axis earlier; (N) [2f15dd88] needs only that the level-5 system has no non-stationary periodic real solution at
h_F < 0; a dynamical or variational argument at level 5 would bypass (T) [a282cf5c]. Statement:
`statements/N_periodic.md` (new), dictionary next to it.

**Is it solved?** As a statement, yes: (P) follows from real (R5) at h_F != 0 [38754102] (through (T)), see the
dictionary. Open is a proof that uses periodicity and bypasses (T). Graph index, R17 lanes, lane results searched; no
lane has attempted a periodic-orbit proof at level 5 other than M140's critical-point route.

**Closest earlier work.**
- M140 (`swarm/M140/result.md`): the closed axis used through one critical point of kappa. No signed identity below
  order 5 of the level-5 integrals [43a6f663]; (D_J) dim Z_J <= 0 => (N) [73fb89f3], an elimination in 14 unknowns,
  never run; "signs are not the lever, dimension is". Given to the lane only as the obstacle.
- X67 (`swarm/X67/closed_axes.md`, `mean_and_endpoint.md`): closed embedded elliptic axes satisfy levels 2, 3 and W11
  with Xi_4 nonconstant [4f93b5f8]; averages and closure functionals miss (III) [9ca6d183]. Given as an obstacle.
- X63 (level-2 sign criterion [db986b4a]; no finite-order first integral at level 3 [7fe43306]); M126 (loop
  identities [4e61c220]; quadrupole-free [5c076437]/[8af2d63b]; local rigidity near Killing jets [07a01a20]);
  M147 (`swarm/M147/composition.tex` Sec. 3: the Riccati identity, the pointwise form of (LM)); S1's P1
  (`swarm/S1/result.md` Sec. 4: periodicity as the resource the point approach discards; M23's open question).
- Q8 [4b1dee36]: closed orbits of the third-order (level <= 4) flow far from the circle: open.

**What is new.** The periodic form itself, written so that it is rigorous where Q vanishes: the q-form
(q_j = Q^(j) Kb/K), in which the rows are the raw rows (no division by Q) and the derivation is regular at Q = 0.
New file `rows_q.txt` (X88's raw rows written back, `brief/export_q.py`), loader `rows/qform.py`. The closure of the
curve in R^3 is dropped: (P) is stronger than (N), weaker than real (R5).

**Checks of the statement** (exact; `brief/check_real.txt`, `check_q.txt`, `pivots.txt`, `qform_selfcheck.txt`, `rank_l5.txt`):
the real structure (an involution commuting with D, mapping rows to rows up to sign and powers of t; the q-form R0 is
real only modulo C3, W11 and derivatives); q-form = chart form (rows and derivation) at random chart points; known
solutions: real Killing points with h_F < 0 satisfy all ten rows with real constants; the (K5) ranks (5, and 4 at
Da = 0; the seven rows are not consistent at a generic chart point, only along level-4 orbits, so the brief claims
no pointwise consistency).

**First test** (`brief/lin_test.py`, `q0_rank.py`, `div.sing`; transcripts `.txt`; exact over Q(i), seconds to
minutes). No cheap test decides an exploratory problem like this one; these test the three shortcuts a periodic
argument would try first.
1. *Perturbative.* At three random real Killing points with h_F < 0, at fixed constants: ker J = 0 (stationary points
   isolated), D hyperbolic there (no imaginary eigenvalues), and the largest J-invariant subspace in the linearized
   R0 is already 0 (so also with R0..R7). Small periodic orbits near generic stationary points die at level 4, at the
   linear level (consistent with [07a01a20], local rigidity at third order). So (P) has no perturbative content: any
   obstruction or near-counterexample lives far from the Killing points (where P* is).
2. *Zeros of q.* Every one of the ten rows has terms free of q0, qb0; at random real data with q = 0 the rows still
   solve for hFF, lFF, hFFF and the five level-5 constants (rank 5). So q = 0 is admissible pointwise (two real
   conditions on free jets remain); by counting (heuristic) a real solution through q = 0 is excluded only after about
   three prolongations (33 unknowns, 40 equations), an elimination like M140's. The passage off the chart is a real
   feature of the periodic problem; the q-form makes it regular, it does not remove it.
3. *Volume.* div D = D log(t (cd)^-3) + (c + d)/(8 t c d): no monomial invariant volume, and the remaining rate,
   kappa^2 Re(1/q)/4 on real data, has no sign. No Liouville or Dulac shortcut on the 7-dimensional chart.

**Likely failure point.** Periodicity supplies (i) extrema of kappa, where M140 found nothing below order 5 and the
rest is an elimination in 14 unknowns; (ii) integral identities (oint f' = 0), which need a signed combination of
rows with 800-2200 terms each, and none is known (X67: averages of R0 already fail); (iii) the passage through
q = 0. A conceptual argument needs structure in R1..R7 that nobody has found. Expect partial results: (P) under
extra hypotheses, or a reduction to a finite elimination; a full proof is unlikely (low probability, as S2 said).

**Recommendation: launch** (Fable, xhigh, 4 h, 2 GB). Cheap, checked inputs, a sandbox-usable package, and the user
asked for the follow-up. It need not wait for cores 0-9: the work is reasoning with light exact computations, and
2 cores suffice; if launched on fewer than 10 cores, edit the last line of the brief.

**What the brief changed against the problem as given, and why.**
- Statement in the q-form (t, q periodic; rows regular at Q = 0), with the chart form as the equivalent form where
  q != 0: "the periodic orbit passes through Q = 0, off the chart" needs a statement that is defined there.
- Closure in R^3 dropped, "non-stationary" made "nonconstant", h_F < 0 only, real data only; the lane is asked where
  it uses h_F < 0, reality, periodicity and which rows.
- The setup's "any such route must use level 5" is established only locally (P* is not periodic; X67's closed axes
  fail R0); whether nonconstant periodic real solutions of levels <= 4 exist is open (Q8). The brief says so, and
  does not claim that level 5 is needed for periodic solutions.
- Told the lane that (P) is true and follows from a local theorem whose proof (a long case analysis) is withheld, so
  that it does not hunt for counterexamples.
- Included: the statement, the rows (both forms), (K1) origin and (N) <= (P), (K2) the Riccati identity with (LM) and
  (S4.1), (K3) Q == 0, (K4) constant curvature, (K5) level 5 as first integrals (X73's rank lemma); the obstacles:
  level 2 free and its sign criterion, X67 (R0 pointwise; no first integral at level 3), P*, M140's extrema, signature
  (plus: constant real solutions with h_F < 0 exist), scalar Bochner and X77.
- Withheld: (T) and its case tree, the velocity boundary and the 24 generators (X88), [c398917b] and its pole
  tables, the one-slope theorem, M140's (D_J) reformulation, local rigidity near Killing jets.

**For the launcher.** Copy right after the launch returns: `cp -r swarm/M149/attach/rows ~/Code/lanes/M149/rows`
(no `__pycache__`). sha256 of the eight files (field.txt, laurent.py, load.sing, rows_chart.txt, rows_jet.txt are
byte copies of M146's):

    6d5aaf15b85519522fc98aec3876e22403f882e806b78e6d98b9bdcd5bf5602a  rows/field.txt
    6ceb99dfd0e085d05737cc5d0d260d34149b9c61f3c5edfabf1a5fdb9c19b739  rows/laurent.py
    dd6d4c146dab9f48bed53246f7192bd97aaba90769a90244ba688900bad95ead  rows/load.sing
    949eee367ec10ee98d92afa448f5756fec81ca44f4b1287ff04f140b83426562  rows/qform.py
    20e24e73e994bca7d264cfc92ddbe4cfde9b0f09a7843972bcbe08ff886845f7  rows/README.md
    481d57c755ffbd508d0554a00a93cf348301452b2a494715463c305a978a723d  rows/rows_chart.txt
    bd716e9dc903a54e88061f04a9a5147650be63746d174ecea4eebd4e17e3f4d8  rows/rows_jet.txt
    4621057c5fb3a6dd4d533f1abbd6356d86c7460bd6358bdff10d7ef2b41f7a24  rows/rows_q.txt

Regenerate `rows_q.txt`: `swarm/sw run M149 swarm/M149/brief/export_q.py` (1 s; needs the main `.venv`, sympy and
flint, through X88 `raw.py`).

**On the rules.** Two checks of seconds (the `qform.py` self-check, `div.sing`) were first run outside
`swarm/sw run`; reruns through it are in the transcripts where Python is involved. As M146 noted, `qslib` has no
near-axis engine; the comparison engine is X88's (and its referee's, through M146's checks).
