Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# X68 review: the first test of "rigidity at level 4 by an argument at infinity" (not launched)

Scope. The brief writer's first tests and recommendation in `BRIEF_NOTES.md` (the draft brief
`brief/DRAFT_BRIEF_not_recommended.md` only for the lane's target). The lane as posed: `rounds/R14/strategy/fable.md`
P1. Read: `BRIEF_NOTES.md`, the draft, `brief/invariant_closure.py`, `balance_test.py`, `balance_control.py`,
`balance_full.py` and their outputs, fable's `rounds/R14/strategy/fable_check/init_K8.txt`, `swarm/X64/lane/result.md`
(coordinates, Q = tc, Qbar = d/t), the graph facts da2ce361, 42a45e8c, 85a384b9 (`swarm/sw facts show`).

Reruns on cores 12-15 (`swarm/sw run X68 swarm/X68/review/<script>`; copies of the brief scripts), outputs in
`review/`:

| script | output | time | result |
|---|---|---|---|
| `invariant_closure.py 8 240 20` | `rerun_invariant_closure_K8.txt` | about 10 min | the same 107 directions UNIT; 114 NONUNIT, 19 TIMEOUT (two of the brief's 21 timeouts finished, both NONUNIT); every decided direction at round 1 |
| `balance_control.py` (box {-2..2}^7) | `rerun_balance_control_box2.txt` | 64 s | identical: 181 directions pass the support filter, 24 have a balance |
| `balance_full.py` (the 24, with in_w N_1..N_8) | `rerun_balance_full_box2.txt` | about 9 min | identical: 6 BALANCE, 2 NOBALANCE, 16 TIMEOUT |
| `degenerate_check.py` (mine) | `degenerate_check.txt` | 2 s | the 2 NOBALANCE directions have no degenerate end either (UNIT) |

## Verdicts

1. **The invariance of in_w(Z) under in_w(X) adds nothing to the leading forms** (240 directions of {-1,0,1}^7,
   exact mod 65537 at X64's seed-64 constants, W fixed): 107 excluded, 112 survive, 21 undecided at 20 s; the closure
   never adds a generator. **ACCEPTED (exact, one prime, one constant point, sampled directions)**, reproduced. All
   107 exclusions happen at round 1, i.e. by the leading forms alone. The difference from fable's 106 / 112 / 22 is
   one direction, (-1,1,1,1,-1,-1,0), that fable's 4 s cap left undecided; it is not an effect of the dynamics (the
   draft's "removes one direction" was this artefact; the notes have it right). Also reproduced: 45 of the 112
   survivors are degenerate (in_w(X) vanishes on the initial variety), 90 distinct initial ideals, 105 hypersurfaces.
2. **The reason, and that it is general.** **ACCEPTED**, with a sharper form than the notes'. V is X-invariant, so
   for every w in Trop(V) the initial variety in_w(V) is itself nonempty, invariant under in_w(X) and under the
   w-torus. Conditions (a)-(c) as stated in fable's P1 can therefore never exclude a weight of Trop(V); with
   N_1..N_K they give an outer approximation of Trop(V) (the prevariety), and computing Trop(V) itself means knowing
   V. Information beyond Trop(V) needs the dimension of Z: for a curve Z, in_w(Z) is a finite union of w-torus
   orbits, and in_w(X)-invariance becomes the balance condition of verdict 3. For dim Z >= 2 the corresponding
   condition (a w-invariant, in_w(X)-invariant subvariety of dimension dim Z) is weak and needs dim Z, which is not
   known.
3. **Balances (algebraic orbits).** The flow X alone has balances in 24 of the 181 support-filtered primitive
   directions of {-2..2}^7; with in_w N_1..N_8, 6 keep positive-dimensional families of balances, 2 lose them, 16
   are undecided at 30 s. **ACCEPTED (exact mod 65537, same scope)**, reproduced. A check I added: `balance_test.py`
   forces lambda != 0 (lam*mu = 1), so NOBALANCE alone excludes only non-degenerate ends. For the two lost directions
   the degenerate case (in_w N_k = 0 and the leading part of X zero at the same torus point) is empty too, so they
   are excluded at leading order.
4. **The six surviving directions lie at complex zeros of Q or Qbar.** **ACCEPTED**, with a correction of wording
   (Errors). From X64's section Q = tc, Qbar = d/t: in each of the six, Q -> 0 with u -> infinity or Qbar -> 0 with
   v -> infinity, and j -> infinity.
5. **Non-algebraic orbits are not reached; at level 4 with W != 0 nothing makes orbits algebraic.** **ACCEPTED as an
   assessment** (verdict 2 shows why). The supporting facts: X63 (no finite-order first integral of
   level 3 at W != 0, 7fe43306); at level 4 no first integral beyond W and Xi_4 is known (see Errors).
6. **New since the notes: the lane's target is false.** P* [42a45e8c] (ACCEPTED, exact) is a real elliptic non-Killing
   solution of levels <= 4 at constants with omega_G = l_FG = 0, so (R4) as posed is refuted [da2ce361], and with it
   the draft's "strong form" (every solution Killing for every constant and W). P*'s orbit also has an end in X64's
   chart: Re(g/K) has a pole at s = 2.968, and a = g in the section K = 1. So at P*'s constants a non-Killing orbit
   of levels <= 4 does reach infinity, and no argument at infinity at level 4 can be uniform in the constants. This confirms the notes'
   conclusion from the other side.

## Errors and overstatements

- `BRIEF_NOTES.md`, test 2: "All 6 surviving directions send c or d to 0": in (-1,0,1,0,0,-1,-1) and
  (-1,1,1,0,0,-1,-1), c -> 0 but Q = tc stays finite, and it is Qbar = d/t that tends to 0 (t -> infinity). Correct:
  "send Q or Qbar to 0". The conclusion (zeros of Q or conj(Q)) is right.
- "at level 4 only W and Xi_4 are conserved": no theorem says so at level 4 (X63 is level 3). Correct: "no further
  first integral is known".
- The balance verdicts depend on two filters that the notes state only in part: the box {-2..2}^7 and the support
  filter (both drop degenerate ends in the other directions). Survivors are therefore a lower bound; this only
  strengthens the notes' conclusion.

## Relation to the graph

Proposed note on (R4^hel) [85a384b9] (or on Levels <= 4 [7f4c1a9f]):

> Method note (X68 first test, refereed): the argument at infinity (initial degenerations of an orbit closure Z in
> X64's quotient chart, invariant under the initial derivation) excludes no weight of Trop(V), since V is itself
> X-invariant; it constrains algebraic orbits, through Kovalevskaya balances. At X64's seed-64 constants (mod 65537,
> W fixed), balances survive the level-4 conditions N_1..N_8 in 6 directions of {-2..2}^7, all at complex zeros of
> Q or Qbar (6 survive, 2 excluded, 16 undecided). P*'s orbit has an end (a pole of g/K), so no such argument is uniform in the constants at
> level 4. Exact mod one prime at one constant point, sampled directions. `swarm/X68/brief/`,
> `swarm/X68/REVIEW.md` verdicts 1-6.

`rounds/R14/RESULTS.md` (observations 3 and 7) already cites this test as unrefereed; its wording there is correct.

## Does the test stop the lane?

Yes, and not only one route to it. The lane is the route (an argument at infinity at level 4), and verdict 2 shows it
can only see algebraic orbits, which level 4 does not supply; verdicts 3-4 show that even for algebraic orbits ends
survive at leading order at Q = 0, the recurring chart boundary. Verdict 6 removes the target itself. The drop
stands.

## Alternative route

The tool belongs where orbits are algebraic: at level 5, where seven rational first integrals make every orbit
meeting the complement of E_6 algebraic (X73 v3, in outline), and places at infinity decide constant curvature and
constrain curvature poles (X73 v5, v7). That is already being done, against (R5) [4033d044]. For (R4^hel) the
computational complement (M132's census and ladder) is the active route. I see no new lane here.

**Verdict: first tests reproduced (ACCEPTED, exact at one constant point); the structural conclusion ACCEPTED and
strengthened (verdicts 2, 6). Drop stands.**
