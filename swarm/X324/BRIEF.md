# Lane X324 · NL1: 19π in Lean's frame and normalization

**Rules:** `rules/LANE.md`, in the repository. Write in `swarm/X324/`. Do not edit `lean-pressure/`. You may
elaborate scratch Lean files in `swarm/X324/` against the main checkout's cache
(`swarm/sw lean-pressure X324 lake env lean <file>`).

## The problem

X313's 19π is ACCEPTED. On an open conic subarc of type 1 or 2 with its lower wave, three combinations of level-six
row coefficients are explicit polynomials in the lower constants: H and L on type 1, B on type 2. They come from the
shapes through degree four, without a fifth shape. In the [plan](../../rounds/R25/X313_ending/plan.md) for X313's
shorter ending they are the level-six input of 23F and 23H, through the test predicate Π. X313 worked in its own
metric frame. The proof writers need 19π in Lean's frame and normalization, that is, for the objects of
[`PressureShape.lean`](../../lean-pressure/QS/Defs/PressureShape.lean) and
[`PressureRows.lean`](../../lean-pressure/QS/Defs/PressureRows.lean).

Deliver in two stages.

**NL1a, statement level: first, in its own file `swarm/X324/NL1a.md`.** The statement lane X325 waits for it. When it
is done, put `NL1a READY` in your status line and sync. Write it so that X325 can state D3, D4, 19π, 23F, 23H and 29′
(plan §3) without reading X313:
1. **The slot convention.** How a function on a conic subarc is written as a finite Laurent sum in K = k² with basis
   1, b, or with η = −b as in 23's `Expansion`. Give the dictionary between X313's draft indices [kʲwᵉ], its
   REVIEW's [Kʲbᵉ] and `Expansion`'s p, q, and the uniqueness lemma.
2. **Π's definition.** The plan (§2, NL1a item 2) recommends a form.
3. **19π's statement, independent of how it is proved.** The tested numbers of the representations of `Q d 5`,
   `C d 5 2` and `C d 5 3` equal explicit generated polynomials. Give:
   - their variables;
   - the exact hypotheses: the conic, the wave, the quartic pairs, b₀₃ = 0, P5 or not, connectedness of the subarc;
   - where the polynomials live. Statements import `QS/Defs` only, and no Defs file holds generated data today.
     Recommend a form and flag it as a decision.
4. **The interface to the consumers:**
   - P6 ⇒ Π;
   - 23F and 23H, which T2 and T3 will prove from 19π, the P5 pivots and M279's chains
     (`FullPole.regular_tests_excluded` takes F, D, H, L₈₃ and `HalfChain.half_B_excluded` takes B, Q, M, P, all
     polynomials in A, ω, I, V);
   - 29′.

   Check by program that 19π's polynomials, after the lower pivots, give the inputs of M279's chains, up to scaling
   and the r₃ residue F that M279's REVIEW names.

**NL1b, proof level: `swarm/X324/NL1b.md`, with programs.** The proof of 19π by route (b), written for a Lean
proof writer:
1. the frame dictionary for every quantity the proof touches;
2. the linearization at degree five, each step stated as a lemma about `terminal`, `beforeFree`, `free`, `advance`
   and `shape`, including the free solve (19's page gives the change of the columns under f·uᵐ);
3. the adjoint weights in Lean's normalization;
4. each factor of the contraction, identified with a slot of a lower shape, velocity or source;
5. a Lean skeleton:
   - the lemma list with statements and the order of proof;
   - which steps are ring identities and which are kernel checks;
   - which parts are shared with the lower-jet tables of T1–T3.

A program checks the adjoint contraction against a direct evaluation of 19's recursion on conic data at rational
points. It covers both wave branches and type 2. If route (b) turns out too large for Lean, say where it grows and by
how much. Route (a) is the user's fallback.

## What is known

**The mathematics of 19π.**
- [evaluation.md](../X313/evaluation.md): the derivation, the invariant
  6Q₅ = 4nc₀ + (D + 2εb/K)c₁, the finite adjoint, the erasure of the upper inputs, the sizes.
- [ProjectedPressureRows.md](../X313/statements/ProjectedPressureRows.md): the drafts of Π and 19π.
- X313's [REVIEW](../X313/REVIEW.md), lines 15–29: the conventions, and Π in [Kʲbᵉ], with H = Q₅[−2],
  L = Q₅[0] − 2ωC₅₂[0] + (4/3)AωC₅₂[1] − 4AωC₅₃[0,1] + (8/3)(3A² + 1)ωC₅₂[2] and B = C₅₂[2] − (5A² + 1)C₅₂[4].
  The draft writes the same numbers in [kʲwᵉ] (H = Q₅[−4]). Its section "Independent check of 19π" covers physical
  necessity, the forward comparison of all weights, and the poles and guards.
- The referee's [disk.py](../X313/review/disk.py) derives 19 independently, in the basis (N_f/k, kL_f, T_f).

**Lean's objects.**
- 19's recursion: [`PressureSources.lean`](../../lean-pressure/QS/Defs/PressureSources.lean), `PressureShape.lean`
  and `PressureRows.lean`, with [19's page](../../lean-pressure/statements/PressureRows.md). The frame
  (N_f, L_f, T_f) is orthonormal, `Q d m = (m − 1)·n·C d m 0`, `terminal` is the degree m − 1 curl divided by m + 1,
  and `free` solves column 1.
- The data: `PressureData`, `RegularOn` and `CompatibleOn` (b₀₃ = 0, g > 0 and the selection rule) in
  [`PressureProfiles.lean`](../../lean-pressure/QS/Defs/PressureProfiles.lean); the frozen `HasConicOn`
  (a ∈ {1, 2}) in [`PressureArc.lean`](../../lean-pressure/QS/Defs/PressureArc.lean).
- X325's drafts D1 and D2, under review and not frozen: `HasConicTypeOn` and `HasLowerWaveOn` in
  `QS/Defs/PressureConic.lean`, copied at X325's commit 29e70de into
  [swarm/M329/x325/](../M329/x325/lean-pressure/QS/Defs/PressureConic.lean); the orchestrator refreshes the copy and
  writes to your `INBOX.md` when they change or freeze. The wave is (U + iV)Z with
  Z = ξ + iη = K − A − ib. D2 does not cover the quartic pairs.
- 23's slot tools: `Expansion` and `Orbit.independent` in
  [`QuarticRigidityCoefficients.lean`](../../lean-pressure/QS/Proofs/QuarticRigidityCoefficients.lean); η and
  `Orbit` in `QuarticRigidityPhases.lean`. The plan recommends moving them to `QS/Lib`.

**M279.** The lane has ended. Its work is on branch M279, with copies in [`swarm/M330/m279/`](../M330/m279/); lane
M330 is harvesting its arithmetic into `swarm` now.
- `ProjectedFullEval` and `ProjectedHalfEval`: the 19π contraction for regular L and B, after X312's lower pivots,
  in X312's metric frame. They contain the slot coefficients `fac i`, the weights and a `contract` check. They take
  22 s / 1.9 GB and 43 s / 2.3 GB.
- The full-speed, half-speed and 4/3 chains, ACCEPTED as theorems about the stated polynomials.
- Route (a)'s bridge (`ProjectedBridge*`: `Rep`, `step_ok`, `terminalO`, `terminal5Rg_ok`) represents 19's recursion
  by 23's tables. Step five takes 442 s / 62 GiB on pivot-substituted data and 2,557 s / 238 GiB on 23's generic data.
- Its REVIEW: the b₀₃ gap; X312's step-four pivot values equal 23's modulo F, with
  F = (testQ4b − 2A·testQ4a)/(30Aω).

**Route (a) and 19π's hypotheses** (inferred). Route (a) proves 19π by evaluating 19's recursion. If 19π assumes P5,
it can evaluate at the pivot-substituted values, near M279's 442 s / 62 GiB. Without P5 it must evaluate at generic
constants, near the 2,557 s / 238 GiB above, plus the waves. P5 costs the consumers nothing, since 23F and 23H assume
it.

**Lower jets without waves** (M273): 23's `FullLowerJets` takes 249 s / 21.5 GB, `HalfLowerJets` 877 s / 88 GB.

**The brief writer's first test** ([lean_rows.py](brief/lean_rows.py), [log](brief/lean_rows.txt); exact, flint,
about one minute). It transcribes Lean's definitions in `PressureSources`, `PressureShape` and `PressureRows`
line by line into Python. It works in Lean's orthonormal frame with k as a variable, on a conic of type 1 or 2 with
its wave and both quartic oscillators, every constant symbolic.
- **All ten rows equal the referee's disk.py,** with b₀₃ = 0. So X313's tests are Lean's own.
- **Frame dictionary for the shapes.** For m ≤ 5, Lean's shape is (x/k, ky, t), where (x, y, t) are the referee's
  components. The rows contain no odd power of k, so they are Laurent polynomials in K with basis 1, b.
- **No P5 is needed for the identity.** With all constants free, H, L and B have 388, 496 and 90 terms.
  - H uses A, ω, I₂, I₄, pp, pp2, j₂, U, V and the strengths of degrees 2–4 other than b 0 3 = 0 and b 0 4.
  - L also uses b 0 4 and ω⁻¹.
  - B uses neither U nor b 3 1, b 1 3, b 0 4.
  - None of them uses the fifth strength, I₆, j₄, pp4 or a quartic amplitude. The rows themselves do depend on the
    quartic amplitudes.
- **b₀₃ is used.** With b₀₃ free, every row from Q₃ on, and H, L and B, depend on it.
- **Powers of K.**
  - Q₅ runs from K⁻⁸ (type 1) or K⁻¹⁰ (type 2) to K⁴.
  - C₅₂ starts at K⁻⁶ or K⁻⁸, and C₅₃ at K⁻⁵ or K⁻⁷.
  - `Expansion`'s factor K¹⁰ is just enough.
- **Sizes** ([frame_sizes.txt](brief/frame_sizes.txt), [forcing_sizes.txt](brief/forcing_sizes.txt)).
  - The generic shape at degree four has 3,765 terms on type 1 and 5,338 on type 2. The count is the same in Lean's
    frame and the referee's, and 11–14 % below X313's metric frame. The fifth shape has 23,405 and 30,233 terms.
  - Lean's degree-five forcing, the euler, longitudinal, Jacobian and curl residuals of `shape d 4`, has 92–118
    nonzero slots in each residual.

## What is wanted, and what we learn

**If it works,** X325 can state D3, D4, 19π, 23F, 23H and 29′ now. The proof writers of 19π, 23F and 23H (P19π, T2
and T3) start from one Lean-ready text. Nothing changes about where a counterexample to the equilibrium problem could
live, since 44 is proved. The gain is a formal ending without general level six. What success leaves open is the Lean
price of the lower jets with waves (T1–T3) and of the contraction. NL1b estimates these, but does not measure them.

**If it fails,** say where.
- The first test settles NL1a's normalization. A failure there is a failure of interface: a form X325 cannot express,
  or one T2 and T3 cannot consume. Say which.
- If route (b) is too large, say where it grows and give the numbers. The fallback is route (a), with its price set by
  19π's hypotheses (above).

## Decisions already taken (the user, 21 Dec)

- 19π is proved by route (b), with route (a) as the fallback. Its statement must not depend on the route.
- 19π, 23F and 23H assume `CompatibleOn` (b₀₃ = 0).
- 19 stays as it is. Frozen statements are not changed. Where one looks wrong, report it.
- There is no deadline. Take the time the work needs.

## Setup

- Astra persistent, in the repository (main checkout), cores 4-5, 3 GB, 5 h.
- The lane has the cluster.

## Reading

- The plan: §2 NL1, and §3's rows D3, D4, 19π, 23F, 23H and 29′.
- X313: [evaluation.md](../X313/evaluation.md), [ProjectedPressureRows.md](../X313/statements/ProjectedPressureRows.md),
  [REVIEW](../X313/REVIEW.md) (lines 15–29 and "Independent check of 19π"), [review/disk.py](../X313/review/disk.py).
- Lean: the Defs named above, 19's page, 23's `Expansion`, X325's `PressureConic.lean`.
- M279 in [`swarm/M330/m279/`](../M330/m279/): `result.md`, `REVIEW.md`, `ProjectedFullPole.lean`,
  `ProjectedHalfChain.lean`, the header of `ProjectedFullEval.lean`, and `gen/projected_eval.py`.
- The first test: [`brief/`](brief/).
