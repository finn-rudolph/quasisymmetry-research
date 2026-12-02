# X71 brief notes (brief writer, 2 Dec): no brief written

The lane as given (`rounds/R14/strategy/fable.md` P3): the pressure near-axis hierarchy in M126's form up to its first
overdetermined level; which level, how many constants, does M126's Lemma 4.2 survive? The first test answers all three
at the level of counts. Its premise also fails: the first overdetermined level with pressure is level 4, as in vacuum,
but level 4 is not rigid with pressure, because known non-Killing families pass it. A 4-hour lane would re-derive
known counts in new variables and exclude nothing. I recommend not launching it as posed. Alternatives are at the end
of `swarm/M133/BRIEF_NOTES.md` (one proposal covers both pressure slots).

**Closest earlier work.**
- X28 Thm B (`swarm/X28/theorem.md`, `higher_order_reduction.md` (H0)-(H6); fact 5b666e97, accepted in outline): the
  Garren-Boozer hierarchy with pressure at all orders, on the "particular beta branch" (beta independent of phi; this
  leaves out the resonant homogeneous modes, which need all lines closed near the axis: my helper's reading, not
  checked further). At order n there are n - 1 scalar ODE conditions, and the one free function f_n is algebraic
  (H6). This is the Boozer-variable analogue of Lemma 4.2, and pressure enters only as sources and constants.
- M23 (`swarm/M23/theorem.md`, `engine_p.py`): Thm 6, with pressure third order (= M126 level 4) holds identically on
  the 3-parameter class kappa^2 = A + B cos 2 nu (s - s0), tau = I2 - nu/kappa^2 (zero quadrupole) with explicit
  constants. Its closed non-planar members are certified (X31) [e9ddaa30]. Thm 7: fourth order iff F4 = D4 = 0. X31
  adds a second component (H = 0). Both die at fifth order (= level 6) [1c5c866f].
- M126 (`lane/result.md` Sec. 4-5, 7): the vacuum strong-QS form; its referee's tool note (`REVIEW.md`, Tools: a
  pressure version needs the MHS analogue of Lemma 4.2).
- X70's brief notes, option 1 (the earlier pointer to this lane).

**What is new in the problem:** only the variables (M126's Bishop, strong-QS form: K, g, Q with W != 0) for a count
that exists in Garren-Boozer variables.

**First test** (by a helper of mine, core 17, under 2 GB; `swarm/X71/brief/`):
- Order conventions: X28/M23 order n = M126 level n + 1.
- **Count** (M126 levels; X28 (H6), which holds unchanged with pressure): cumulative free functions +2, +1, -1, -4,
  -8 at levels 2-6. **The first overdetermined level is 4.** About one profile constant per level enters with
  pressure (I2 at level 2, p' at 3, I4 at 4, ...; heuristic, by hand, consistent with M23's constants). Through
  level 4 that gives 11 constants in M23's normalisation: 8 vacuum ones and I2, pp, I4.
- **Exact** (`sep_p.py`, output `sep_p_order3.txt`, 1 s): at X28 orders 2 and 3 the jet orders and separants of every
  condition and of f_2, f_3 equal the vacuum ones. The pressure terms have strictly lower jet order. So M23 Thm 3's
  elimination should carry over: levels <= 4 with pressure are a flow on the same 7 numbers inside one hypersurface,
  with 11 constants. This is heuristic; it was not run (the helper estimates about an hour with M23's engine on
  EngineP).
- **Lemma 4.2 with pressure survives** (hand sketch, not refereed): "the current at degree n - 2 is lower data"
  replaces "curl B = 0". The kernel at each level is the vacuum one, with the same coefficient n(n - 1). This is
  consistent with X28's f_n and with the unchanged separants above. M126 Thm 6 (Q = 0 forces Killing) fails with
  pressure, and M23 Thm 6 is exactly the Q = 0 class.
- Order 4 (level 5) fully symbolic: killed at 2 GB (`sep_p_order4.txt`). Unfinished, not a result.

**Likely failure point** (had it run).
- Replacing M126's Laplace solver by a div-curl solver in Bishop coordinates (current J = -p' w - D B), and validating
  it, would take most of the 4 hours.
- The output would be the count above. At level 4 the pressure analogue of (R4) is already answered: no.
- The meaningful levels are 5, where the known families shrink to curves, and 6, where they die. Neither has been
  built in M126's form, even in vacuum (M126 Sec. 8.3).

**Critic's test.** Success excludes nothing. A counterexample with pressure can still live anywhere in the level-4
solution set, which contains non-Killing closed non-planar axes. We would learn the invariant shape of that set (a
flow, its constants), which the Garren-Boozer form mostly gives already.

**Recommendation: do not launch X71 as posed.**
- The useful residue of this test is that the level-4 pressure system has vacuum's shape. Its known non-Killing
  families are stellarator-symmetric curves (kappa and tau even about s0). The family has a sin-theta term c03 = c21
  at third order, so only the members with c03 = 0 are candidates for full stellarator symmetry; to be checked.
- This makes the stellarator-symmetric pressure class at level 4 a natural target for M132's census. There the known
  families are positive controls, which the vacuum census lacks.
- That proposal is written out in `swarm/M133/BRIEF_NOTES.md`. It needs M132's census to work first, and the level-4
  pressure reduction (this test's estimate: about an hour).
