# M141 brief notes (brief writer, 4 Dec): brief written, launch recommended

**Closest earlier work.**
- **M132** (`swarm/M132/result.md`, `REVIEW.md`): the vacuum census of the symmetric level-4 set, at all constants, on
  8 coordinates. It ran at p = 13-61 (p = 41 and up on the cluster), found P* [42a45e8c], and nothing else
  [4033d044]. Its tools are `lane/hz.py`, `lane/census_slice.py` and `cluster/census.sh`.
- **M23 and X31**: the pressure engine (`swarm/M23/engine_p.py`) and the two known non-Killing level-4 families with
  pressure. Both die at level 6 [1c5c866f].
- **X71's first test** (`swarm/X71/REVIEW.md`): the pressure separants equal the vacuum ones. A reduction to a 7-number
  flow was heuristic there.
- **M133's proposal and its referee** (`swarm/M133/BRIEF_NOTES.md` end; `swarm/M133/REVIEW.md`): this census, with the
  correction that M23's class is not a positive control on a chart with T != 0.

**What is new in the problem.** No census with pressure has been run, at any constant. Every pressure result so far is
either an explicit ansatz (M23, X31) or a slice ((AX_p)).

**First test** (cores 8-11, under 2 GB; `brief/`, outputs in `brief/runs/`; exact, one engine).
- **The level-<=4 pressure system reduces exactly as in vacuum.** It is a flow X on M23's seven numbers, plus one
  constraint Xi-hat (3439 terms). Xi-hat and P''' are affine in the four level-4 constants (c30, c12, j2, I4).
- **Symmetry.** The parity is right, and the fixed set is Fix = (k0, P1, T0). With the nine symmetric constants the
  census has 12 coordinates, 11 after solving N_0. Vacuum in the same chart has 8.
- **Primes.** Denominators are powers of 2 only. So, unlike M132's chart, any prime p >= 7 can be used, not only
  p = 1 mod 4.
- **Controls.**
  - X31's family passes to order 13 at random F_p-points of H = 0, at both symmetry points.
  - Helices are fixed points of X.
  - Random points and perturbed family points fail at N_0.
- **Sizes.** On Fix with the constants symbolic: N_0 415 terms, N_2 3843 (vacuum slice: 147 and 977). N_2 was
  checked against the series.

**Likely failure point.** The cost at p >= 11.
- Pressure adds three coordinates, the profile constants I2, pp and I4, so at the same prime a census has p^3 more
  points than in vacuum: 2.1e11 at p = 11, 1.4e12 at p = 13.
- Its conditions are 3-4 times larger at the first orders.
- M132's filters by matrix products then need N_4..N_12 with the constants symbolic. Their size beyond N_2 is
  unmeasured. M132's p = 61 already spent 7 h per slice on its coefficient matrices (C61t).
- So p = 11 and 13 need the cluster and good engineering, and 17 a better formulation. The 10-coordinate trade in the
  brief is by hand and unchecked.
- Second risk: the level-5 filter. Fully symbolic order 4 did not fit 2 GB (X71). It has to be built pointwise.
- Third: the classification. At level 4 there are about p^3 non-Killing survivors from X31's family. The membership
  test is explicit but by hand.
- In 4 hours I expect p = 7 complete with its controls, cluster requests for p = 11 and 13, and a level-5 filter on
  the p = 7 survivors.

**The user's question (provisional answer).** No: decisive evidence is not as easy with pressure.
- A census at prime p costs about what vacuum costs at a prime near p^(11/8): p = 7 corresponds to about 15,
  p = 11 to about 27, p = 13 to about 34.
- The level-4 survivor set is positive-dimensional (X31's family), so a clean statement needs the level-5 filter.
- Partly in pressure's favour: small primes are allowed in M23's chart, and there is a positive control on the chart.

**Recommendation: launch.** It is the first test with pressure at all constants. Its controls work, and its cost is
measured well enough to plan p = 7 on the workstation and 11 and 13 on the cluster.

What the brief changed against the problem as given, and why:
- **Primes 7, 11 and 13 instead of 13 to about 31.** At p^3 times vacuum's cost per prime, 17 and above are out of
  reach in this form. Small primes are allowed here.
- **Chart: M23's real chart, with the reduction done.** The fixed set, parity, weights and dimension are passed in
  the brief, so M133's gate is done.
- **Controls.** X31's family is the positive control on the chart. M23's class lies on the excluded stratum
  T(s0) = 0, as M133's referee said. The vacuum slice adds P* as a control that must fail level 5.
- **The level-5 filter is part of the lane from the start.** Without it the level-4 survivors are not finite.
