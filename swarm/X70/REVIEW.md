Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# X70 review: the first test of "field and pressure on a foliation of tori" (not launched)

Scope. The brief writer's first test and recommendation in `BRIEF_NOTES.md` (no `BRIEF.md`, no lane). The lane as
posed: `rounds/R14/strategy/astra.md` proposal 1. Read: `BRIEF_NOTES.md`, all of `brief/` (`torus.py`,
`test_ratios.py`, `generic_census.py`, `linear_allratios.py`, `solovev.py` and their outputs), astra's proposal,
`rounds/R14/critic.md`, `swarm/C6/lemma2_branchA.md` (hypotheses and statement).

Reruns on cores 12-15 (`swarm/sw run X70`), copies in `review/`:

| what | output | time | result |
|---|---|---|---|
| `solovev.py` (exact, sympy) | `review/rerun_solovev.txt` | 3 s | identical to `brief/solovev.txt` |
| `generic_census.py` (20 random tori, N = 32 and 48) | `review/rerun_generic_census.txt` | 24 s | identical, byte for byte |

## Verdicts

1. **The setup** (beta = B^flat restricted to a torus is closed because J.n = 0; m *beta is closed because div B = 0;
   the normal force balance is (L_N B^flat)(B) = -p'(t) with N = grad t / |grad t|^2). **ACCEPTED** (re-derived by
   hand). The last identity holds for every field tangent to the level sets of t: B.N = 0 gives
   N.(B.grad)B = -B.(B.grad)N, and N.(J x B) = N.(B.grad)B - N.grad|B|^2/2 = p'. For the second: with
   vol = m dt ^ dA, *B^flat = -m dt ^ *_Sigma beta, and d(*B^flat) = 0 gives d_Sigma(m *_Sigma beta) = 0.
2. **Solov'ev control**, (L_N B^flat)(B) = 8 + 2c = -p' (exact). **ACCEPTED** (rerun, identical). As the notes say, it
   has a' = 0 and does not exercise the reconstruction of a(t).
3. **Generic tori pass no ratio** (23 random tori; smallest normalised singular value over all ratios 0.13-0.73;
   N = 32 and 48 agree to 1e-4). **CLAIM (numerical)**; the 20-torus census reproduces exactly. An incidental
   observation: one passing ratio is infinitely many conditions on a torus, so this is the expected behaviour.
4. **Symmetric controls pass every ratio; non-symmetric tori with exactly one passing ratio exist** (phi(x), m(y)).
   **ACCEPTED**: by hand, with G = 1 and m = m(y), beta = dx solves d(m *beta) = 0, F = e^{-2 phi(x)}, invariant along
   d/dy.
5. **First order around two symmetric tori, "all ratios pass" survives only symmetry-preserving perturbations**
   (null space 14 = 2(2K + 1), gap 1e5). **CLAIM (numerical)**, not rerun. It supports astra's dichotomy; it does
   not check her written proof (as the notes say).
6. **The critic's test fails** (the decisive point). **ACCEPTED.**
   - The all-ratios branch: on an open set of tori it gives a circle isometry of (g_t, m_t) on each torus. Where
     F_c = |B|^2 is not constant, its invariant direction is unique, so the QS direction u is that isometry: L_u g_t =
     0 and u.grad m = 0, i.e. u.grad|grad p| = 0. That is exactly the hypothesis of C6 Lemma 2 (ACCEPTED, P1 R18),
     whose conclusion is Euclidean symmetry. The dichotomy only recognises C6's class from one torus.
   - The ordinary branch carries every non-symmetric QS equilibrium. Success there (B and p fixed by the foliation
     up to finitely many choices and two constants) restates the problem in the foliation; it excludes no foliation.
     A counterexample could live on any ordinary branch, and we would learn only that its equations have no profile
     freedom left.

No errors found in the notes.

## Relation to the graph

Nothing to enter. Verdicts 1-4 are standard or incidental; the all-ratios branch is C6 Lemma 2's class
(`swarm/C6/lemma2_branchA.md`), which has no graph fact of its own as far as `swarm/sw facts search` shows.

## Does the test stop the lane?

Yes, as posed, and not only one route to it. The lane's two deliverables were the dichotomy and the reconstruction of
(a, p) on a branch. Its exceptional branch is a known class (C6), and its main branch is a reformulation; the first
test does not need its numerics for this, which only confirm that the dichotomy is probably true. A lane that
succeeds exactly as hoped would still leave every non-symmetric counterexample possible, on an ordinary branch. The
drop stands.

## Alternative route

The notes' option 3 (rigidity on the ordinary branch with the embedding relations) is the original problem with
pressure restated; I see no 4-hour form of it either. The notes' options 1 and 2 are the pressure lanes discussed in
`swarm/X71/REVIEW.md` and `swarm/M133/REVIEW.md`. One idea to keep: astra's single-torus test (f1, f2 linearly
dependent) is an exact, cheap test of Boozer symmetry on one torus given its metric and spacing. It could serve as a
checker for candidate equilibria from other routes (a torus from a near-axis expansion or a numerical equilibrium),
not as a lane.

**Verdict: first test reproduced; the critic's-test argument ACCEPTED (numerics CLAIM). Drop stands.**
