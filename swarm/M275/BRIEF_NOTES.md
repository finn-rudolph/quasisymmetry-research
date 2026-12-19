Last updated 2026-12-19 15:05 by the brief writer of M275 (Claude Opus 5.5)

# M275 brief notes: new objects behind the rigidity of quasisymmetric fillings

For the user and the referee. The lane sees only [BRIEF.md](BRIEF.md) and `rules/INDEPENDENT_LANE.md`. Statement:
[`statements/qs_filling_rigidity.md`](../../statements/qs_filling_rigidity.md), a link-free copy of the frozen
[`Rigidity.md`](../../lean-pressure/statements/Rigidity.md), which stays the source of truth; differences and the
source of every test item are in the [dictionary](../../statements/qs_filling_rigidity.dictionary.md).

**Already solved?** No. The theorem is proved ([fc0f10e6](../../knowledge/graph/fc0f10e6.md)), but no lane has looked
for new objects that would give conclusions 1–2 conceptually in this setting. Not badly posed: the deliverable is
candidates with proofs, gaps and test checks, and an honest negative counts.

## Closest earlier work

- **[X312](../X312/math_cost_map.md)** (running, ends about 16:00): the mathematical cost map of the current proof. It
  names the cheap objects already in the proof (the circle action from strength-preserving translations, the defect
  $h$ and its potential, joint angles, the fixed vector $\tau T+\kappa B$, a maximum principle) and tests two metric
  invariants $F,G$ of the first disk metric. Repository lane, method-internal; nothing of it is in the brief except
  the condensed tests 10–11.
- **X76, X77, X82** (pressure, rounds 14–15): bundle form of a full-profile equilibrium, the torus-area criterion
  ([6628b8e7](../../knowledge/graph/6628b8e7.md): for Euclidean full-profile equilibria the circle generator $K$ is
  Killing iff $K(|K|^2)=0$ iff $K(|\nabla p|^2)=0$), the off-diagonal strain criterion on analytic tubes
  ([c4785b0e](../../knowledge/graph/c4785b0e.md)), Codazzi plus area on analytic tubes
  ([6bac4c5a](../../knowledge/graph/6bac4c5a.md), in outline). Geometric reformulations that reduce "Killing" to one
  scalar identity; none proved the identity. The same lanes produced the curved-metric insufficiency results used as
  test 9.
- **M126, X65** (vacuum (N)): the signature theorem ([1120cdc4](../../knowledge/graph/1120cdc4.md)) and
  [3ce08a68](../../knowledge/graph/3ce08a68.md): identity-only or curvature-scalar arguments cannot prove (N).
- **X140** (vacuum): a short shell theorem from (N) and an integer theorem
  ([ff4c5d30](../../knowledge/graph/ff4c5d30.md)), test 6. **M189** (analytic shortcut, [a0ec4287](../../knowledge/graph/a0ec4287.md)).
  **M163** (independent Fable lane, 7–8 Dec): a conceptual form of (T) in the vacuum proof of (N),
  [review](../M163/REVIEW.md); a different theorem, the closest earlier lane of this kind.

## What is new

The aim (objects and definitions, not a shorter calculation) for the full rigidity statement with pressure, and the
explicit test list: any proposal must survive single-torus, shell, local and curved-metric examples, and the
finite-order limits at the axis.

## First test

No computation of an hour decides whether a conceptual proof is within reach. The first test checks that the tests
handed to the lane are exact, and that the statement is the frozen one.
- [`brief/local_facts.py`](brief/local_facts.py) → [`brief/local_facts.txt`](brief/local_facts.txt), run with
  `SW_CORES=4-7 swarm/sw run M275 swarm/M275/brief/local_facts.py` (sympy, exact, a few seconds): every identity of
  tests 7 and 8 holds (one explicit member of the no-force-balance family; the force-balance family with symbolic
  constants: $J\times B=\nabla p$, $[u,B]=0$, $(\nabla u+\nabla u^{\mathsf T})B=0$, $u\cdot\nabla|B|^2=0$,
  $u\cdot B=A^2\alpha k$, $u$ not Killing, $\partial_zB=0$). Exit 0.
- Diff of the statement against `Rigidity.md` (command in the dictionary): only the listed editorial changes.
- Example (witness) by hand: Boozer angles exist with constant $b_i,c_i$ and helicity $(1,0)$.

What this shows: the tests discriminate. Each excludes a natural principle (quasisymmetry on one torus or a shell;
"the symmetry field is Killing" as a local fact; any Riemannian argument using only $\operatorname{Ric}(B,B)=0$, scalar
curvature and the core data; any argument using the axis jets through third order).

## Likely failure point

The objects that come to mind (the circle action of the symmetry, its averaged metric or area functional, the strain
$\mathcal L_Kg$, Riemannian quantities of $B$) reformulate rigidity as one scalar identity such as $K(|K|^2)=0$, as
X77 and X82 did. Proving that identity is the whole difficulty: it must use flatness of the Euclidean metric
(test 9), force balance (7), quasisymmetry on every torus down to the axis (1–4) and closure of the axis in space,
not only periodicity (11), and it must fail for smooth shells with current (4) while holding for vacuum shells (6).
Heuristic, from X312 and M189: for analytic fields the hard remainder is the case where all field lines close
(rational plateaus with a definite Hessian), and at nonzero pressure slope closure of the axis alone is not known to
replace the highest order; a conceptual argument has to handle these cases. Expect partial
results: reformulations, proofs in vacuum or for analytic fields, and an honest list of tests that candidate objects
fail.

## Recommendation

**Launch**, as set up: independent, Claude Fable 5.2 xhigh, cores 4–7, 3 GB, 5 h, when X312 ends.

**X312's table: do not include its rows as such.** They are statements about the interfaces of the current proof:
row systems P4–P6 of one normal form, transported first and second waves, clocks, Hessian ranks, rank-one circles. In
plain words they are either imprecise, and then useless as tests, or they need that normal form, which steers the
lane into the expansion the user excluded. Several rows are X312's own CLAIMs, internally checked only
([vcircle](../X312/vcircle.md), [mixedcircle](../X312/mixedcircle.md), [returnmode](../X312/returnmode.md),
[meeting](../X312/meeting.md)). The brief instead has two plain tests built on accepted facts:
- **10** (third order on closed non-planar axes, [e9ddaa30](../../knowledge/graph/e9ddaa30.md)): the plain
  counterpart of X312's first row ([bec5ac7b](../../knowledge/graph/bec5ac7b.md) is the same phenomenon with
  transported terms; not needed separately);
- **11** (fourth order, periodic intrinsic data, closure only at zero slope; [3a5e47e5], [4211353a], [b99627ae]):
  X312's rows "P5 and periodic functions of arclength", "P5 and actual closing at zero slope", "P5 at general slope".
  Stated honestly as a statement about the known proof's necessary conditions.

When comparing with X312's final table: add a row only if it is accepted and statable without the normal form. One
optional row, if the user wants a test against linearization arguments, marked as unreviewed: "(reported, not
independently checked) About suitable rotationally symmetric equilibria with circular axis, for every integer
$n\ge2$ there are first-order perturbations with toroidal mode number $n$ that satisfy the linearized equations
through fourth order in the distance from the axis, including closure of the perturbed axis; the obstruction appears
only at second order in the amplitude, at twice the frequency." Check its scope against X312's final
`vcircle.md`/`mixedcircle.md` first (they concern degenerate, rank-one axis backgrounds).

**What the brief changed against the problem as given, and why.**
- Shell test, sharpened (item 4): in the smooth shell example the field **is** rotational on the quasisymmetric
  shell and on the whole quasisymmetric inner solid (every torus from the axis to the joining torus is
  quasisymmetric there); the symmetry is lost only outside. So "a principle using quasisymmetry only on a shell
  cannot force rotation for smooth fields" holds for rotation of the field on all of $U$, while rotation on the
  shell itself is not refuted by any known smooth example ([366eb6f1](../../knowledge/graph/366eb6f1.md) open). The
  brief says this.
- Added tests the problem did not list: vacuum shells for smooth fields (6), analytic accumulation (5, second half),
  the local facts 7–8 (as suggested) and the curved-metric results 9, the finite-order tests 10–11.
- The brief says that the known proof is an expansion near the axis, needed to state the user's "not wanted".
- Deliverable format: a verdict list of candidates first, then (a)–(e) per candidate.
- Added by ORCH (15:20), with the user's setup ("approaches known not to work, with the reason"): item 12, the
  Euclidean corollary of the torus-area criterion ([6628b8e7](../../knowledge/graph/6628b8e7.md), ACCEPTED), so that
  the lane does not spend its time rediscovering the reduction to one scalar identity named above as the likely
  failure point.

**For the launch.** Provide `pyenv/` in the lane directory as for M163 (numpy, scipy, sympy, python-flint), or delete
the Tools line of the brief. The launcher adds the start time. Item 9 rests partly on a fact accepted only in outline
([3533ee53]); the brief says so.

**How BRIEF.md is built.** `brief/head.md`, then `statements/qs_filling_rigidity.md` without its title and with
headings one level down, then `brief/tail.md` (the tests, side question, deliverable, tools, setup). Edit the pieces
and rebuild, or edit BRIEF.md directly and drop the pieces.
