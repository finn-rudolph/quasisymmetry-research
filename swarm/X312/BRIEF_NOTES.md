# X312 brief notes

**Closest earlier work.**
- [M273](../M273/result.md) maps the build cost: time, memory and the critical path by companion.
  - Its "conceptual weight" is judged from build cost and proof method.
  - It calls the geometric half cheap because no slow module is on record there.
  - It is paused for the measurement 33713390.
- The [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex), p. 6, estimates 246 pages over five parts.
  Length is not the cost the user asks for.
- Earlier simplifications each address one part. None ranks the whole proof by mathematical cost.
  - [X250](../X250/REVIEW.md): five local shortcuts, ACCEPTED with scopes.
  - [M189](../M189/REVIEW.md): an analytic shortcut. Its referee names an open simplification of early transport on
    filled definite fillings whose lines are all closed.
  - [X165](../X165/REVIEW_1.md): a shorter form of X161, used in 28.
  - [X168](../X168/REVIEW.md): a shorter route for 39.
  - [M203](../M203/result.md): 04 by a maximum principle.
  - [X224](../X224/result.md): the fast point in 20.

**What is new.**
- A map of the whole proof by the user's measure: case distinctions and explicit calculations against principles,
  definitions and objects.
- For each costly part, a judgment of which cost is forced and which comes from the route, with candidate
  replacements and the smallest test of each.

**First test** ([output](brief/first_test.txt); `brief/groups.py`, `cases.py` and `sources.py`; each runs in under
a second). Three proxies compared by part, from the overview's page table, M273's recorded times and the proof-level
case splits in the Lean text.
- **Do the proxies agree?** Not well, so M273's map cannot stand in for this one.
  - Across companions, splits and build time have a rank correlation of 0.49.
  - 24, 27, 28 and 39 hold 22 % of the splits and under 1 % of the build time.
  - 13 holds 44 % of the build time and 20 % of the splits.
  - Rotation and continuation fill 19 % of the pages and have no slow module.
- **Where do the case distinctions sit?** About 90 % of the counted splits are in 9–30. That is where a mathematical
  map has to spend its depth.
- **A structural finding.** Reading the statements shows that the whole definite branch (20–29) is local: no
  period, no spatial closure, real Taylor centers.
  - Its only consumer, 30, applies it to a closed axis.
  - The singular branches use periodicity: 10 does, and 13 says periodicity is essential.
  - The witnesses bound the room for a cheaper proof. Nonconstant P5 data that are periodic in arclength exist (the
    witnesses of 25 and 29), so periodicity alone does not replace P6.
  - Spatial closure does replace P6 at zero pressure slope (`4211353a`, `ad58b373`). At nonzero slope it is open
    (`b99627ae`).
  - The brief states this as known and leaves the conclusion to the lane.
- What the test cannot do: judge mathematical cost. All three numbers are proxies, and the brief says so.

**Likely failure point.**
- The main risk is a map that re-ranks by the proxies or restates the register without saying why a part is costly
  and whether the cost is forced.
- Second, candidate principles named without a test.
- Third, reading volume. The overview's selected sources are about 826 kB. The brief asks for depth in proportion to
  cost, and for the statements' exact sources to be followed only for costly parts.

**Recommendation: launch.**
- It serves the aim directly: R25's fresh-proof lanes are chosen from this map together with M273's.
- Against the problem as given, the brief changes five things:
  1. A "part" may be a method that recurs across companions (places of algebraic curves in 13, 20–22, 25, 27 and 28),
     because one principle there cuts several boxes.
  2. It asks for forced cost to be separated from route cost, using witnesses and near-misses.
  3. It points out the local form of the definite branch.
  4. It asks for the smallest test of each candidate principle.
  5. It adds a paragraph on the parts `QS.Rigidity` adds (X186's collar continuation), which R25 will formalize.
- Deliverable: `swarm/X312/math_cost_map.md`, named apart from M273's `cost_map.md`.
