Last updated 2026-12-06 21:58 by the brief writer of M146 (Claude Opus 5.5)

# M146: brief notes

Problem as agreed (R17 `LANES.md`, S2-1; `rounds/R17/N_proof_map/proof_map.tex`, Follow-ups item 1): one argument
for invariant curves and surfaces at w_0 h_F != 0, replacing [c398917b], the pole part of [58f63063], [0e11e0c0],
[1acb4528], [0d12eb98], [a5f03b8f], [b400eeac]. Statement: `statements/invariant_curves_surfaces.md` (new), dictionary
next to it.

**Closest earlier work.** The statement is proved, by the chain it should replace:
- curves: X73's pole table ([58f63063]: `swarm/X73/curvature_ends.md`), recomputed by M137 (`swarm/M137/a_proof.md`),
  and X75's exclusions ([c398917b]: `swarm/X75/alt1.md`, `alt2.md`, `alt3.md`, `arclength.md`), about 650 lines;
- surfaces: X84 (`swarm/X84/slope_projection.md`, `algebraic_centre.md`) on X83's wall (`swarm/X83/wall.md`), X78's
  log-regular primes and constant centre (`swarm/X78/bounded_speed_divisor.md`, `regular_center.md`, ...) and X75's
  transverse divisors (`swarm/X75/orbit_closure.md` l. 191-197), about 810 lines.
- The model argument is X88 (`swarm/X88/proof.md` Sec. 3, 5: no fourfold over a position surface, by the directions
  of the velocity boundary). X89 (running) works on threefolds only; no overlap.
So the problem is solved as a statement; what is open is a single, short proof. Not solved in that sense (graph
index, R17 lanes and reviews searched).

**What is new.** Only the demand for one argument. Nothing in the statement is new.

**First test** (`brief/firsttest.py`, transcript `brief/firsttest.txt`, 1 s per case; exact over Q, Singular).
The angle, tried on the easy half: a surface S whose position image B is a curve. Then over the generic point of B the
velocity fibre is a curve whose (a, u, v)-image is dense in an affine line l_P (X88 (1)); its point at infinity has
a != 0 (because dt != 0 on B) and must be a boundary direction of X88 (6): (u/a, v/a) = (Y, 0) or (0, Y). That pins
B: d = d0, c = c0 + k/t with k = (omega_F - 4)/(24 d0), or the mirror. On such a B invariance fixes u, v and eta as
functions of (t, a), and the coefficient equations of E1 = E2 and of the D eta equation alone (no row, not even Xi_4)
give, after saturating by d0 delta, the variety V(k, c0), where c = 0 on B: off the chart. Both cases. Control: E1 = E2
alone leaves a nonempty family (c0 = 0, k != 0), so the pipeline is not trivially inconsistent. **Result: surfaces over
position curves die by the boundary direction plus the level-4 field, at every complex profile with delta != 0,
h_F = 0 included.** The runs with all eight rows were stopped (redundant, see the transcript note); not results.
Checks of what the lane gets (all exact, symbolic in the 14 constants, transcripts in `brief/`): the attached field,
A and eight chart rows equal the X88 referee's independent engine (`check_own.txt`); jet and chart forms agree in
Python and Singular (`check_sing.txt`); the facts in the brief and README (`facts.txt`); at random stationary points
(Killing germs) the level-5 rows are consistent, rank 3 = augmented rank 3 (`knownjet.txt`).

**Likely failure point.** The other half: S finite over its position image (dim S = dim B: surfaces over position
surfaces, and every curve). There is no velocity curve over a position; boundary directions only constrain places
where the velocities blow up at finite positions, and S may have none. The decisive behaviour then sits over t = 0
(curvature blow-up) or c, d -> 0, infinity, which is the territory of the withheld pole tables, the square-root wall and
log terms (the "wall attacked twice" of S2's map). The lane may well rediscover a valuation analysis at t = 0 there;
success means one such analysis serving dimensions 1 and 2. The first test says nothing about this half.

**h_F = 0** (the orchestrator's question, after M144's referee). The half done in the first test does not use h_F at
all. Curves are already known at h_F = 0 ([c398917b] holds at all constants). In the known surface proof h_F != 0
enters only at the log-regular prime over t = 0 ([1acb4528]), exactly where [30ee138c] is open. So covering h_F = 0
costs little only if the lane's argument for the finite half avoids that prime, which is not likely but possible.
The brief asks the lane, at no cost, to say where it uses h_F != 0 and delta != 0, and to say so if a step does not
need h_F != 0; it does not make h_F = 0 an aim. If the user wants it as a secondary aim, one line under "What is
wanted" suffices: "Secondary, only after the statement: does your argument also exclude surfaces at h_F = 0?"

**Recommendation: launch** (Fable, xhigh, 4 h, cores 14-15, 2 GB). The angle bites at once on one half, the inputs
are small and checked, and a sandboxed lane can compute with them. Expect a clean proof for surfaces over position
curves and a real attempt at the finite half; a full single proof is uncertain.

**What the brief changed against the problem as given, and why.**
- Added hypothesis 2, D != 0 on C(S) (as in (T) [a282cf5c]): the composition needs only moving orbits, and without it
  the statement would also have to exclude curves and surfaces of stationary points.
- Kept every delta != 0 and every complex h_F != 0 (M142 Link 4); the statement reads "delta h_F != 0".
- Shipped the rows as text in the 7 chart coordinates (Singular syntax), in two forms (chart, 1.3 MB; jets, 255 KB),
  with a plain-Python loader and a Singular loader: the sandboxed lane has `python3` with numpy and scipy only (no
  sympy, no flint; M139 found the same), plus Singular, msolve and julia.
- Included X88 Sec. 2 (the 24 generators and X_P) besides Sec. 1, 3, 5, because Sec. 3 and 5 rest on it; left out
  Sec. 4 (state limit, degree bound), which dimensions 1, 2 do not need.
- Told the lane the statement is true (proved by a withheld case analysis), so it does not hunt for counterexamples;
  no method of the withheld proofs is named.

**For the launcher.** `independent_lane.sh` refuses an existing directory, so copy right after the launch returns:
`cp -r swarm/M146/attach/rows ~/Code/lanes/M146/rows` (no `__pycache__`). sha256 of the six files:

    6d5aaf15b85519522fc98aec3876e22403f882e806b78e6d98b9bdcd5bf5602a  rows/field.txt
    6ceb99dfd0e085d05737cc5d0d260d34149b9c61f3c5edfabf1a5fdb9c19b739  rows/laurent.py
    dd6d4c146dab9f48bed53246f7192bd97aaba90769a90244ba688900bad95ead  rows/load.sing
    d2772bcfd551754bbbff5ccb8ed25389cd7828f4ebcbccef46a822cb7933e57a  rows/README.md
    481d57c755ffbd508d0554a00a93cf348301452b2a494715463c305a978a723d  rows/rows_chart.txt
    bd716e9dc903a54e88061f04a9a5147650be63746d174ecea4eebd4e17e3f4d8  rows/rows_jet.txt

Regenerate: `swarm/sw run M146 swarm/M146/brief/export.py` (7 s; `laurent.py`, `load.sing`, `README.md` are written by
hand).

**On the rules.** `~/Code/lanes/.venv` (sympy, flint, per `~/Code/lanes/pyproject.toml`) is hidden from Claude lanes
by the sandbox (`independent_lane.sh` denies reads of `$HOME` except the lane directory), so independent Claude lanes
run without sympy. Either allow that directory in the sandbox or drop the venv. `rules/BRIEF_INDEPENDENT.md` asks for
a check with "the project's engine": `qslib` has no near-axis engine; I used the X88 referee's engine, as X60's brief
writer did with M126's.
