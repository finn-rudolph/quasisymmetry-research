# X312: a mathematical cost map of the pressure proof

**Rules:** `rules/LANE.md` (in the repository; write only in `swarm/X312/`). This lane edits no Lean source and runs
no Lean.

## The problem

Map the **mathematical** cost of the proof of the pressure theorem (fact `9bf982ee`, frozen as
`QS.PressureRigidity`). The proof consists of the 44 companion statements
([diagram](../../lean-pressure/DEPENDENCIES.md), [register](../../rounds/R24/formalization/companions.md),
`lean-pressure/statements/X.md` with each statement's exact sources), their written proofs in the research notes those
statements cite, and the [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex).

The user's terms, 19 Dec 2026:
- A part is **mathematically costly** if it is a large case distinction, ugly, long, or made of explicit calculations.
- It is **mathematically cheap** if a general principle, a clean definition, or a new object whose properties can be
  exploited solves the problem.
- These terms are metaphors. Mathematical cost is not the number of lines.
- It probably correlates somewhat with Lean cost, but bringing it down matters in its own right.

Rank the parts of the proof by mathematical cost. For each costly part:
- say what makes it costly;
- name where a general principle, a definition or an object might replace it;
- report what earlier attempts at simplification found.

A "part" may be a companion, a group of companions carried by one argument, or a method that recurs across several
companions. An example of a recurring method is comparison at places of algebraic curves, used in 13, 20–22, 25, 27
and 28. A principle that replaces a recurring method cuts several companions at once.

## What is known

**Calibration inside the proof.** The proof itself contains cheap arguments by the user's definition:
- the circle action K, built from the translations that preserve strength (02);
- the defect h and its potential r_h (03);
- the joint angles, fixed by the periods of two closed forms (01);
- the constant vector τT + κB that closes the Frenet argument (08);
- the maximum-principle proof of 04 ([M203](../M203/result.md)).

The rigidity of the two periodic moment equations (10) is the cheap end of the circle tests. 25 is the other end:
its statement rests on fourteen lettered sub-arguments in as many files of X152.

**Proxies, none of them the cost asked for.** The brief writer's first test is in
[brief/first_test.txt](brief/first_test.txt), with its scripts in `brief/`. It compares three proxies by part of the
proof:
- the page estimate on p. 6 of the overview (246 pages);
- M273's recorded build time ([cost map](../M273/cost_map.md), [companions.tsv](../M273/companions.tsv));
- a count of proof-level case splits in the Lean text of each companion.

| part | pages | build time | splits |
|---|---:|---:|---:|
| action, extension, disk (1–8, 17–19) | 5 % | 0 % | 2 % |
| singular Hessians (9–16) | 19 % | 44 % | 27 % |
| particular algebra and quartic (20–23) | 24 % | 32 % | 33 % |
| transport in degrees 1–3 (24–30) | 33 % | 24 % | 30 % |
| rotation and continuation (31–40) | 19 % | 0 % | 7 % |

- Shared modules count for each of their home companions, so 13 and 20 overlap. Build time is M273's recorded
  time: "0 %" means no slow module on record.
- Across companions, splits and build time have a rank correlation of 0.49.
- 24, 27, 28 and 39 hold 22 % of the splits and under 1 % of the build time.
- 13 holds 44 % of the build time but 20 % of the splits. Its cost is in its explicit row calculations.
- Rotation and continuation fill a fifth of the pages and have no slow module. Most of their splits sit in 39.

**Local and global.** The definite branch proves local statements:
- 20–29 hold on any interval, or at a real Taylor center, with no periodicity and no spatial closure.
- The branch leaves through 29, whose only consumer is 30. 30 applies it to a closed axis.
- The singular branches use the closed axis. 10 rests on periodicity. 13 states that periodicity is essential, and
  a nonperiodic witness shows why.

The witnesses mark how far a cheaper proof can go:
- At P5 there are nonconstant data on the whole line, periodic in arclength (the witness of 25 and 29, from X164's
  matched conic). So periodicity of the axis data alone does not replace the sixth level.
- Spatial closure does replace it at zero pressure slope (`4211353a`, `ad58b373`).
- Closure at nonzero slope is open (`b99627ae`).
- The local form is tied to the smooth setting: 24–25 work with Taylor series because no analyticity in arclength is
  proved.

**Earlier simplifications.** Each entry below gives a scope. Read the verdicts, not only the claims.
- [M189](../M189/REVIEW.md), analytic fields:
  - Rank at most one, or one nonclosed line, gives h = r_h = 0 (`a0ec4287`).
  - The referee's open item 3 names the highest-value remaining simplification: exclude early transport on a
    definite filling whose lines are all closed, without the present algebra.
  - The smooth flat-primitive question `d6b9fd70` is open.
- [X165, first review](../X165/REVIEW_1.md): a common curvature projection in dimensions two and three shortens
  X161 (used in 28).
- [X168](../X168/REVIEW.md): a shorter rotation at a zero-Hessian core (alternative evidence for 39, `b8cd0d0d`).
- [X250](../X250/REVIEW.md): five local shortcuts in 13/20/27, 20, 42, 28 and 23, ACCEPTED with scopes. The review
  names what each still needs to reach its caller.
- [X224](../X224/result.md): the shorter fast point in 20.
- R22 strategy (`6b5184aa`): an eight-state pressure flow. On a real analytic arc with Q = C32 = 0, contact of
  order four at one point forces constant axis data. In the definite filling, order six suffices with transport.
- `46338eb0`: rotation holds exactly when χ = D_l χ = 0 at one point, and a failure would force a single sinusoid.
  This criterion needs no first-pair exclusion, but it uses the other exclusions.
- The finite-differentiability results (`606ceaad`, `d466bd3d`, `b8cd0d0d`) show how many derivatives each argument
  actually uses.
- The [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex) p. 4 points to shorter tests of the
  first two degrees in X164 and X165.

**The new theorem.** `QS.Rigidity` (fact `fc0f10e6`, being stated by M274) applies the pressure theorem to an inner
solid (`df0ad718`) and continues the rotation across isodynamic tori (`cb833b77`, `458d64a3`). So it needs every
costly part of the pressure proof, unless a new route avoids them. Its collar continuation is new mathematics that R25
will formalize.

**The R25 frame** ([aim](../../rounds/R25/aim.md)):
- Only `QS.PressureRigidity` and its witness are frozen.
- The other 43 statements may be replaced, merged or dropped.
- A cheaper proof may change the interfaces, not only the proofs behind them.

## What is wanted

`swarm/X312/math_cost_map.md` contains:
- a ranked map, with depth in proportion to cost (most cheap parts need a line);
- for each costly part:
  - what makes it costly. Give the case tree and where its branches come from, the explicit calculations and their
    order and size, the tests at exceptional parameter values, and the long estimates;
  - which of that cost is forced and which comes from the route. A forced cost is shown by the witnesses and
    near-misses, or by a hypothesis that cannot be dropped. A route cost comes from an interface that proves more
    than its consumer uses, from a coordinate choice, or from the order of the splits;
  - candidate principles, definitions or objects. Grade each one (heuristic, or tested on a small case). Give the
    smallest test that would show it can work, and run that test where it is cheap;
  - the earlier attempts and where they stopped;
  - the interface a replacement must deliver to its consumers;
  - M273's build cost for the same part;
  - whether `QS.Rigidity`'s route needs the part.
- a short ranked list of parts that merit fresh-proof lanes, each with the reason and a first question for the lane;
- a paragraph on the mathematical cost of the parts `QS.Rigidity` adds.

**If it works,** R25 aims its fresh-proof lanes at the parts where a new idea would remove the most mathematics,
together with M273's map. The map cannot see some cost:
- computations whose only explanation is a certificate, such as rank checks at special values. Flag them;
- the bridge from geometry to the ten rows (17–19), which is a long recursion even without generated tables;
- cost created by the interfaces of the R24 plan, which a box-by-box map can miss. The map should judge the route
  as well as the boxes.

**If it fails,** because no costly part shows a plausible principle, that is evidence that the cost is intrinsic at
the present interfaces. R25 should then aim at certificate formats (M273), or at restating the interfaces rather
than at new mathematics inside them. Say which.

## Setup

- Astra persistent, cores 8-11, 2 GB, in the repository, 5 h.
- The lane has the cluster (`rules/LANE.md`, Cluster). A pause for the cluster does not count toward the 5 h.
- No Lean on the workstation.

## Reading

- [R25 aim](../../rounds/R25/aim.md), the [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex),
  [DEPENDENCIES](../../lean-pressure/DEPENDENCIES.md) and the [register](../../rounds/R24/formalization/companions.md).
- `lean-pressure/statements/X.md` for each companion: the statement, its exact sources and its witnesses. Follow the
  sources into the research notes for the costly parts only.
- [M273's cost map](../M273/cost_map.md) §§1, 4 and 6.
- [X250's review](../X250/REVIEW.md), verdict table, and [M189's review](../M189/REVIEW.md#open-questions-and-next-steps).
- [First test](brief/first_test.txt).
