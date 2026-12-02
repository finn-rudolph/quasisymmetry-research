# X68 brief notes (brief writer, 2 Dec): no brief recommended

The lane as given, "rigidity at level 4 by an argument at infinity" (`rounds/R14/strategy/fable.md` P1), is unlikely
to succeed. Its first tests show that the step meant to carry it adds nothing beyond fable's own leading-form test.
X62's real step needs the orbit to be algebraic, and at W != 0 nothing makes it so. Even for algebraic orbits, ends
survive at leading order with families of balances. I recommend not launching it. My draft brief is kept in
`brief/DRAFT_BRIEF_not_recommended.md` in case the user launches it anyway; its first-test section is superseded by
these notes.

**Closest earlier work.**
- X62 (`swarm/X62/REVIEW.md`, Tools): the argument at infinity in the degenerate-axis limit system at
  a_F = a_G = 0. A Puiseux expansion at a place over m = infinity, with the field of first integrals (E, C, K) as
  coefficients, shows that the derivation disagrees with the ODE there. The orbit is algebraic over that field, so
  the places are places of a curve.
- X59's "algebraic trajectories are circles" (fact 642cf922) is the other half of the same proof.
- X64 (`swarm/X64/lane/result.md`, `REVIEW.md`): (R4) by elimination, stopped at its gate. Its outputs: the exact
  quotient model, dim V between 2 and 6, only Killing points over F_13 and F_17, and a five-free-coordinate fibre
  that is empty.
- Fable's panel check (`rounds/R14/strategy/fable_check/`). M130 (the orchestrator's brief, dropped after 2 min):
  nothing kept.

**First tests.** All exact mod 65537 at X64's seed-64 constants, W fixed (delta = 19325), in X64's quotient
coordinates. N_k is the numerator of X^k Xi_4, k <= 8. Core 17, minutes each. Scripts and outputs are in `brief/`.
1. **The invariance of in_w(Z) under in_w(X) is automatic** (`invariant_closure.py`; `invariant_closure_K8.txt`,
   `..._survivors.txt`). Fable's 240 sampled directions in {-1,0,1}^7: closing the initial forms of N_1..N_8 under
   the initial derivation never adds a generator (one round everywhere). The counts are 107 excluded, 112 survive,
   21 undecided; fable's leading forms alone give 106 / 112 / 22. This is expected: the initial form of
   N_{k+1} = X N_k is in_w(X) applied to in_w(N_k), whenever that is nonzero. The survivors carry 90 distinct
   initial ideals; 105 of the 112 cut a hypersurface of the torus. So the mechanism as stated in fable.md ("in_w(Z)
   is invariant under in_w(X) and lies in the zero set of the leading parts") is the tropical prevariety of V and
   nothing more.
   - A correction: my first run treated the torus variable z = 1/(product) as constant under the derivation. That
     imposes a false condition and "excluded" 16 more directions. Those outputs are kept as `*_zconst_WRONG.txt`.
2. **What X62's step really uses is the balance at a place of an algebraic orbit** (`balance_test.py`,
   `balance_control.py`, `balance_full.py`). If the orbit closure Z is a curve, then at each of its places at
   infinity X = phi d/dpi, so X(x_i) has leading coefficient lambda w_i c_i with lambda != 0 the same for all i. This
   is the Kovalevskaya condition, and it is not automatic.
   - Positive control: the flow X alone has balances in 24 of the 181 directions of {-2..2}^7 that pass the
     support filter (`balance_control_box2.txt`).
   - With the initial forms of N_1..N_8 added (`balance_full_box2.txt`): 6 directions keep a family of balances of
     dimension 3-6, 2 lose them, and 16 are undecided in 30 s. The 16 have huge initial forms; most of them move
     only the affine coordinates towards 0, so they are not ends.
   - All 6 surviving directions send c or d to 0 and u or v to infinity: these are the complex zeros of Q or
     conj(Q), where M126's reduced flow is singular (it needs Q != 0). Every non-Killing solution meets such points
     at complex s. Excluding them needs a resonance analysis, singularity by singularity.
   - In the box {-1,0,1}^7, none of the 67 non-degenerate survivors of test 1 has a balance (`balance_K8.txt`).
     But the control shows that genuine balances need weights outside that box, so this says little.
3. **Non-algebraic orbits are not reached at all.** If dim Z >= 2 (at fixed constants and W), the orbit is
   transcendental and Z's places are not places of the orbit. The orbit may even be bounded: a real closed axis is a
   bounded orbit. Then nothing at infinity constrains it beyond the tropical variety of V, that is, beyond knowing V
   itself. That is the elimination X64's referee found to be beyond 1 TB.

**Likely failure point.** Two, both measured:
- the mechanism needs algebraic orbits, which the level-4 flow at W != 0 has no reason to have (X63: no first
  integrals of level 3; at level 4 only W and Xi_4 are conserved);
- even for algebraic orbits, the ends at the zeros of Q survive at leading order with positive-dimensional families.
  The next orders give a resonance analysis per end: the case list the user does not want.

**What we would learn if it ran.** At best: "every algebraic non-Killing solution of (R4) is excluded at all
constants". Against the critic's test, a counterexample could then still live on any transcendental solution, which
is the generic kind. X59 plus X62 closed the limit system only because there the dimension theorem forced
algebraicity. Here the analogue of that theorem is the missing piece, and it is the whole difficulty.

**Recommendation: do not launch X68 as posed.** What would be necessary first is a reason for the orbits of (R4) to
be algebraic: first integrals on V, or a dimension theorem like X62's. I see no 4-hour lane for that. If the user
wants this slot (astra max, cores 4-7) used now, the best-justified complement to the running work is the
stellarator-symmetric census with the constants free (`fable.md` P2). It is described in `swarm/X69/BRIEF_NOTES.md`
as the alternative for X69's slot; only one of the two slots should take it. Otherwise leave the slot free: Job S
and X67 address the same question from the computational and the geometric side.
