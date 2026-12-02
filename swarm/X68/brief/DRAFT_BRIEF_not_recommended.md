> **Not a brief.** The brief writer recommends not launching X68 as posed; see `../BRIEF_NOTES.md`. This draft (with
> its first-test section superseded by the notes) is kept only in case the user launches the lane anyway.

# X68: rigidity at level 4 by an argument at infinity

Brief by the brief writer of the R14 panel lanes. The user chose this lane from the round-14 strategy panel on 2 Dec:
`rounds/R14/strategy/fable.md` P1.

## The problem

**(R4)** [da2ce361]. By M126's Proposition 7.1 [7f4c1a9f] the QS vacuum germs with W != 0 and Q != 0 on the axis are,
through level 4, the integral curves of a polynomial vector field X on a 9-dimensional state space, depending on
seven constants, along which one function Xi_4 is constant (= h_FFF). So they lie in
V = {X^k Xi_4 = 0, k >= 1}. **Strong form, the target: for every value of the seven constants and every W != 0, every
solution in V is Killing**, i.e. a stationary point of X64's quotient flow (X64 `result.md`, "The Killing control":
the stationary points are exactly the Killing pattern). Over C, so that the argument needs no sign; the exceptional
constants, if any, come out as explicit equations.

**Why it matters.** It implies, with no finite input: every elliptic QS germ is Killing along its axis through
level 4, hence a circular helix (M126 Cor. 3.1; Q = 0 by M126 Thm 6), hence (N) [2f15dd88], (N_sigma) [7f470209], and
the conclusions of Theorems 1, G and G*. It is the smallest statement in the project that does.

**The mechanism** (`fable.md` P1; X62's tool). At fixed constants and W, let Z be the Zariski closure over C of a
non-stationary orbit in X64's phase-quotient coordinates (t, a, c, d, u, v, j). Z is X-invariant, lies in V, and has
positive dimension, so it is not compact in the chart (t, c, d in C*, the rest in C): it has ends. For a weight w in
the tropical variety of Z at an end:
- in_w(Z) lies in the zero set of the initial forms of all X^k Xi_4;
- in_w(Z) is invariant under the initial derivation in_w(X) (from X(I) in I; one line) and under the
  one-parameter torus of weight w;
- the constants enter each leading system through finitely many coefficients.
If no end survives, Z is finite, the orbit is stationary, and the germ is Killing. Where an end survives, it does
so for explicit conditions on the constants, or it is a formal non-Killing family to be tested at level 5.

**The known obstacle.** X62's dimension theorem worked because the limit system had enough first integrals: the
orbit's function field had transcendence degree 1 over the field of first integrals, so a place at infinity is
a place of a curve (`swarm/X62/REVIEW.md`, Tools). At W != 0 level 3 has no finite-order first integral (X63, fact
7fe43306); at level 4 only W and Xi_4 are conserved. So Z may have dimension up to 4 at fixed constants and W, and
the argument must run on initial degenerations of a higher-dimensional Z, not on Puiseux series of one curve.

## First test (brief writer, exact mod 65537 at X64's seed-64 constants, W fixed; `brief/invariant_closure.py`)

Fable's panel check (`rounds/R14/strategy/fable_check/`): of 240 sampled weight vectors in {-1, 0, 1}^7, the initial
forms of N_1..N_8 (numerators of X^k Xi_4) exclude 106, leave 112 consistent and 22 undecided. Adding the dynamical
condition (in_w(Z) invariant under in_w(X), iterated to a fixed point; `brief/invariant_closure_K8.txt`):
- 107 excluded, **112 survive**, 21 undecided in 8 s. At leading order the dynamics removes essentially nothing
  (one direction).
- **45 of the 112 survivors are degenerate:** in_w(X) vanishes identically on the initial variety, so the leading
  order says nothing and the next order decides. On the other 67 the invariant set is still a hypersurface (or, in
  a few cases, of codimension 2) in the torus.
- The survivors carry 90 distinct initial ideals (`brief/invariant_closure_K8_survivors.txt`); 105 of the 112 cut a
  hypersurface, many a single torus binomial (one monomial ratio fixed, e.g. cd constant, or t proportional to d).

So **in these coordinates the ends are many, and leading order plus the first dynamical step excludes almost none
of them**: a case list. That is the patchwork the user does not want. Box directions over-sample the fan, so the number
of genuinely different ends may be far smaller; that is what the gate must find out.

## What is wanted

1. **Gate (first hour).** Organise the ends of V. Expected (fable) to be natural limit systems: axis straightening,
   kappa -> 0 (at fixed W = 4 Im(conj(K) g) this forces |g| -> infinity, so it is not the straight-axis field with
   W = 0); vanishing quadrupole, Q -> 0 (M126 Thm 6 settles Q = 0 exactly); the dilation end, M126's scaling (S), whose
   leading system is the degenerate-axis system (`statements/degenerate_axis.md`; X62 settles a_F = a_G = 0 there).
   Choose coordinates adapted to the dilation (constants weighted) in which these appear as single ends, and find a
   uniform treatment of the degenerate ends (in_w(X) = 0 on the initial variety). **Stop at the gate** if, after one
   hour, the ends do not reduce to a short list (about twelve) with a uniform argument for the degenerate ones; then
   the list with the leading system of each end is the result.
2. **If the gate passes:** exclude each end for all constants, recording which constants each step divides by. For
   the dilation end, check whether X62's theorem applies as it stands or which part of its sector is reached.
3. **Controls:** the Killing equilibria must survive as finite points (12 of them at X64's sample, W fixed); at
   X64's sample point the result must agree with X64's census (only Killing points over F_13 and F_17).

## The critic's test (`rounds/R14/critic.md`), answered in advance

- Full success: every QS vacuum germ with W != 0 on the axis is Killing through level 4, for all constants. A
  counterexample to the original problem can then live only with W = 0 on the axis (Theorem B), with pressure or a
  force-free current, or under weak QS. Nothing is left at special constants except the explicit equations the proof
  produces.
- Partial success: a finite list of ends, each with its leading system and the conditions on the constants under
  which it survives. A non-Killing level-4 germ must then be asymptotic to one of them: a statement about the place
  where a counterexample lives, valid for all constants.
- An end on which Xi_4 stays constant to all computed orders: a formal non-Killing family, the first concrete
  candidate; test it at level 5 and for real points with h_F < 0.
- Failure at the gate: the list of ends and why they do not reduce. That says the method is a case analysis here;
  do not continue it in later lanes without a new idea.
A statement at sampled constants or in sampled directions is a check, not an answer.

## What is known (pointers; do not re-derive)

- The flow, the constants and Xi_4: `swarm/M126/lane/result.md` Sec. 5 and 7 (Prop. 7.1); Thm 5 (no non-Killing
  solutions near nondegenerate Killing jets), Thm 6 (Q = 0), Thm 7 (symmetric class), Cor. 3.1.
- Exact polynomials, quotient coordinates, prolongations X^k Xi_4 to k = 14 in seconds, the Killing locus, the
  census over F_13 and F_17, dim V between 2 and 6 at fixed constants: `swarm/X64/lane/result.md`,
  `swarm/X64/lane/r4_mod.py` (input ACCEPTED, `swarm/X64/REVIEW.md` verdict 1; Job S is the symmetric test at one
  symmetric constant point, running on the cluster).
- X62's tool and its scope: `swarm/X62/REVIEW.md` (Summary, Tools, the stellarator-symmetric case A not in reach);
  the limit system: `statements/degenerate_axis.md` and its dictionary.
- X63: no finite-order first integral of level 3 at W != 0 (`swarm/X63/REVIEW.md`).
- Fable's scan and the brief writer's test: `rounds/R14/strategy/fable_check/`, this lane's `brief/`.

## How to work

Structure first: weights, initial degenerations, limit systems with a meaning, valuations. Computer algebra for the
leading systems and for exact checks only. No growing case lists: if the cases do not organise, stop and say why.

## Setup

- Agent: astra (gpt-6.2-astra), effort max, in the repository. Rules: `rules/LANE.md` and `rules/COMMON.md`.
- Cores 4-7 (`swarm/sw run X68 ...` pins them). Memory 2 GB (`SW_MEM_GB=2`).
- Time limit: 4 hours from the start (the orchestrator adds the start time below); the gate at 1 hour.
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).
- `result.md`: the list of ends with their leading systems, what is proved for all constants, the exceptional
  constants as equations, and the critic's test answered as above.

## Reading

`rounds/R14/critic.md`; `rounds/R14/strategy/fable.md` Sec. 1 point 3 and P1; `swarm/X62/REVIEW.md` (Summary,
Tools); `swarm/X64/lane/result.md` (coordinates, Killing control); M126 `result.md` Sec. 7; this lane's
`brief/invariant_closure.py` and its two outputs.
