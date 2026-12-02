# M130: rigidity at level 4 by an argument at infinity

Brief by the orchestrator. The user chose this lane from the R14 strategy panel on 2 Dec. The idea is the panelist
Fable's (`rounds/R14/strategy/fable.md`, Sec. 1 point 3, P1 and Sec. 5); read those sections first.

## The question

(R4) [da2ce361] asks whether the level-4 near-axis system has non-Killing solutions. M126's level-4 flow X on 9 states
depends on 7 constants and W, and its solutions satisfy Xi_4 = const. If every solution is Killing, then (N), (N_sigma)
and Theorem 1's conclusion follow (M126 Cor. 3.1; Thm 6 for Q = 0).

All finite tests so far fixed constants or W (X64, Job S), so a non-Killing family over special constants stays
invisible to them. **This lane attacks all constants and all W at once.**

**Mechanism** (X62's dimension theorem, `swarm/X62/REVIEW.md` "Tools", `swarm/X62/lane/result.md`):
- Let Z be the Zariski closure over C of a non-stationary orbit of X, at fixed constants and W != 0.
- Z is X-invariant, lies in V = {X^k Xi_4 = 0}, and is not compact, so it reaches the boundary of the chart: infinity,
  K = 0 or Q = 0.
- At each place at infinity the solution follows a dominant balance (a weighted-homogeneous leading system).
  "Xi_4 is constant" then imposes infinitely many conditions on a Puiseux family with finitely many free constants.
- In algebraic terms: for each weight w in the tropical variety of Z, the initial variety in_w(Z) is invariant under
  in_w(X) and lies in the zero set of the leading parts of the X^k Xi_4.
- The constants enter only through finitely many coefficients, so any exceptional set comes out as explicit
  equations in the constants.

**Goal:** list the asymptotic regimes, and show that Xi_4 cannot stay constant in any of them. If none survives, V is
finite at each (constants, W) and its points are the Killing equilibria. Otherwise you get a finite list of regimes,
with the conditions on the constants under which each survives.

## Steps

1. **Gate (1 hour).** Choose coordinates adapted to the two torus actions: the frame rotation, and the dilation with
   weighted constants. M128's referee found further symmetries of the field (the rotation by pi, and a reversor); see
   `swarm/M128/review/field_symmetries.txt`. List the dominant balances of X with the constants and W symbolic.
   **If there are more than about twelve principal balances, stop: the list is the result.**
2. **Each balance.** Work out its resonances and its Puiseux family, and impose Xi_4 = const order by order. Record
   which constants each step divides by.
3. **Match the leading systems with the known limits:**
   - axis straightening, K -> 0;
   - the quadrupole-free case Q -> 0 (M126 Thm 6);
   - M126's scaling (S), i.e. the degenerate-axis system (`statements/degenerate_axis.md`). X62 closed the sector
     a_F = a_G = 0 there.

Fable's check (`rounds/R14/strategy/fable_check/`; X64's constants, p = 65537) shows that leading orders alone do not
finish the job:
- of 240 sampled box directions, the leading parts of N_1..N_8 exclude 106, leave 112 consistent, and 22 were
  undecided;
- for example, kappa -> 0 with |Q|^2 tending to a constant.

So the dynamical step (invariance under in_w(X), then the next orders) is the substance, as in X62.

## The critic's test (`rounds/R14/critic.md`)

State in `result.md` where a counterexample could still live.
- **Full success:** a counterexample lives only on axes with W = 0, with pressure, or in weak quasisymmetry.
- **Partial success:** it must be asymptotic to one of the listed regimes, under the listed conditions on the
  constants.
- **A formal non-Killing family** on some regime: the first concrete candidate. Give it explicitly.

## Known results (do not re-derive)

- **M126's flow:** `swarm/M126/lane/result.md` (Prop. 7.1).
- **X64's export:** `swarm/X64/lane/r4_mod.py`, `swarm/X64/lane/result.md` lines 13-25, `polys/`. Its review:
  `swarm/X64/REVIEW.md` (Killing points are equilibria of the quotient flow, v3).
- **X62:** every periodic solution at a_F = a_G = 0 of the degenerate-axis system is a circle (an algebraic
  dimension theorem).
- **X63:** level 3 has no local first integral at W != 0.

## How to work

Structure first: weights, Newton polytopes, leading systems, resonances. Computer algebra for exact checks of leading
systems and Puiseux coefficients, not for elimination. No case analysis beyond the gate's list.

## Setup

- Model: Fable, effort xhigh.
- Cores 8-11: run with `SW_CORES=8-11 swarm/sw run M130 ...`.
- Memory: 2 GB in total.
- Time limit: 4 hours from the start; gate at 1 hour.
- No cluster.
- Rules: `rules/LANE.md`.
- `result.md`: the regime list, what is proved for each regime with its evidence level, and the critic's test.
