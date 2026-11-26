Last updated 2026-11-26 08:41 by the prior-art checker of M96 (Claude Opus 5.5)

# M96: the anatomy of stage 10 of (AX)(i): a stratified Cramer rule, and what is left on E_T

**Why this lane.** The user (26 Nov) wants conceptual understanding of (AX)(i), the open core of Theorem 1
(c288533e, 73f54d5f): explanations of why things are as they are, at their evidence levels. The source is ledger U2
with U5 (`rounds/R11/IDEAS.md`). The prior-art check (`swarm/M96/PRIOR_ART.md`, read it first) re-aimed the question.

- Weights, gradings, symmetries and small global identities have all been tried and closed; they are out of scope.
- The geometric mechanism already exists in pieces (M40, M63, M65, M66).
- The check's first test turned that mechanism into explicit identities among the five stage-10 functions. They use
  only the four constant-coefficient ones.
- This lane proves those identities and decides, at evidence level, whether anything beyond genericity is left.

## The question

Stage 10 over an invariant stage-9 jet y with h g s != 0 is five functions F1..F5 on the 536-sheeted stage-9 cover
X9 (f306189d). (i) at stage 10 says they have no common zero. Explain this emptiness as far as it has a mechanism,
and say exactly where the mechanism ends:

1. **The rigid layer.** Prove that det M . g s is a combination of F1..F4 on X9, with polynomial multipliers from
   adj M:
   - M(y) is M40's linearised odd system, 28 x 32, of rank 28 off H;
   - the multipliers are the (P + u11)-row of M^-1 composed with the re-centring identity d23b8cb5;
   - prove in particular that F5 never enters.
   The check's reason, observed at points: the (P, u11)-rows of the solution operator vanish on the three z-free
   stage-9 odd rows x^5, x^3 y^2, x y^4. A triangular structure in the z-exponent, the odd analogue of d23b8cb5 (a),
   is the candidate.
2. **The layer on the pitchfork surface H = {rank M = 27}.**
   - Show that one combination mu . F of F1..F4 vanishes identically on H. This is M65's "1 + 4" (`result.md` Sec.
     4.4), a hand count until now.
   - Show that sigma := det[pi(n), v(y)], the (R_A) function of M40, equals a combination nu' . F of F1..F4 there.
   - Test both at points of H outside E_T: find H on the cover over a few lines mod p, where it is one condition on
     a curve (cheap, K63). The check had only the two E_T jets, where sigma = 0.
3. **Consequences.**
   - {F1 = .. = F4 = 0} lies in E_T u {g s = 0}. This would explain M67's quadruple census (09dced9c) off E_T.
   - (i) at stage 10 is equivalent to "three functions on the curve E_T have no common zero": two combinations of
     F1..F4 plus F5.
   - State each with its hypotheses, its proof or its evidence.
4. **The E_T layer: structure or genericity?** Does the mechanism have a third layer on E_T, for example from:
   - the pitchfork's next order (along the branch Y' the even part moves like t^2), or
   - stage 11's re-centring restricted to E_T?

   Or are the three residual functions generic on E_T? Test this at E_T jets with candidate structural quantities.
   - Exact jets: the two known F_p-points, (23, 26, 11) mod 43 and (1, 3, 39) mod 53 (M70, M73), or new ones found
     on lines.
   - Certified real jets: M81's 1464 points (`swarm/M81/`, M65's tools; b439afee).

   Either answer is a result: "a third identity" or "generic on E_T, margin 2, with the evidence".
5. **The explanation, written.** A section of `result.md` that a physicist can read:
   - the count (why stage 9 is a finite cover and stage 10 the first excess, M64; the odd half of U12 is exactly the
     square M that makes the rigid layer exist);
   - the layers and what they mean in S1's near-axis dictionary (2126543d: g = 2(tau + h) and sigma' = +-2 A s, so g s = +-(tau + h) sigma'/A; E_T as
     "the axis can leave the symmetric jets along the pitchfork branch to first order", M65 Sec. 4.4, M66 Sec. 6);
   - what is left.

   Every claim is graded.

## What is known (pointers; details in PRIOR_ART)

- **The first test** (`swarm/M96/prior/cramer.py`, logs `prior/cramer_p*.txt`; exact mod p at points, one engine,
  CLAIM):
  - the rigid layer holds with nu_5 = 0 at 107 jets in 14 orbits of four slices;
  - at the two E_T jets: rank M = 27, dim Pi = 1, v in Pi, one left null vector; mu . F = 0 and nu' . F = 0 with
    mu_5 = nu'_5 = 0, mu and nu' independent.
- **The mechanism:**
  - M40 Theorem 2 (ae63ff29): stage 10 forces v(y) in Pi(y);
  - M40 Lemma 1: v_P + v_u11 = g s;
  - d23b8cb5: stage 10 is M(y) xi(y) = 0;
  - dd5bb762: the container E_T;
  - rank C <= 26 (bcdabf6c);
  - F1..F4 are d_x-lifts of the stage-9 functionals, F5 is not (7ba570a5).
- **Engines.** M40's engine through M63's `m63lib.Slice` (about 60 s per slice mod p, 0.9 GB):
  - `m40_point.odd_matrix_at` gives M;
  - `Slice.system` gives A and b;
  - the F_i formulas are in `swarm/M73/prior/t1_points.py` (copied into `cramer.py`).
  
  Second models: CORE10 (identified with M63's functionals by c6e4bc52) and M56's Q-model (K46).
- **What not to redo:** weights (M42, STRATEGY_i T1), symmetry (M64 Sec. 5), small certificates (STRATEGY_i Sec. 3),
  identities in the odd block one stage up (M74), sign or Positivstellensatz arguments (K66), censuses (K54, saturated
  for (i)).
- **U5 is a reading, not a task.**
  - M88/W11ALL gave UNIT for (i) at stage 11 on all h0 g0 s0 != 0 mod 65521 (CLAIM, one prime, unrefereed).
  - So Z_11 is empty over F_p-bar up to non-integrality at 65521 (M93's question).
  - The lane quotes this and does not compute it.

## What we learn

- **If the layers are proved:**
  - "why stage 10 is empty" has a mechanism everywhere except on the curve E_T, written as identities a referee can
    check;
  - the quadruple census is explained off E_T;
  - (i) at stage 10 becomes "three functions on a curve";
  - the role of F5 (the only jet-dependent stage-10 function) is pinned down.
- **If E_T has a third layer:** a genuine structural reason for (i), and possibly for U28 (coordinate with M94
  through the orchestrator).
- **If E_T is generic:** the honest answer to U2. Emptiness off E_T is structure; on E_T it is the expected outcome
  of a count with margin 2, and (i) is closed by computation (M88, M93), not by an identity. That is worth knowing
  and stating clearly.
- **If a layer fails at some jet:** the mechanism has a gap that nobody has seen. Report it at once.

## Kind, model, cores, limits

- **Kind:** an exploration lane (`rules/LANE.md` item 7). No required result; the deliverable is the explanation with
  evidence levels, plus proofs in `theorem.md` where it gets them.
- **Stop:** when items 1-5 are answered or each is shown blocked with the reason.
- **Model:** Fable (structural, explanatory); Opus if Fable is out. Effort xhigh.
- **Cores:** 0-3 (assigned by the orchestrator, 26 Nov). Local runs only, through `swarm/sw run M96` (3 GB is enough; about
  1 GB per slice).
- **No time limit.** No cluster request is expected. If one is needed (say points of H on many lines), the lane
  requests it through `rules/LANE.md`.

## Standards

- `rules/COMMON.md`, `rules/LANE.md`.
- A general identity is "proved" only with a written proof. Points mod p are CLAIM: at least two primes, extension
  orbits included.
- Check a polynomial identity on the cover in a second model (CORE10 rows via c6e4bc52, or M56's Q-model), not only
  M40's engine (K57).
- State the domain of each layer: guards h g s != 0, rank C = 26, Omega's denominator 2240 h s.
- Keep "observed at points" apart from "proved for all jets".
- Physical readings are heuristic unless derived through 2126543d.

## Out of scope

- Row sizes, edges and asymptotics on E_T(R): that is M94.
- Closure at singular fibres: M95.
- Lifting UNITs: M93.
- New three-parameter eliminations.
- The near-axis periodicity route (S1's P1, I53): set aside by the user on 23 Nov. A separate lane if wanted.
- U31, U34: note any role of g0 = 2h0 (zero torsion) in the layers, but do not pursue it.

## Required reading

- `swarm/M96/PRIOR_ART.md`, `swarm/M96/prior/cramer.py` and its logs.
- Facts: f306189d, d23b8cb5, ae63ff29, dd5bb762, bcdabf6c, 7ba570a5, 09dced9c, ca81d136, 2126543d, c6e4bc52.
- K28, K45, K57, K63, K66, K71.
- `swarm/M40/theorem.md` Sec. 0-3, 5.
- `swarm/M63/result.md` Sec. 2-6.
- `swarm/M65/result.md` Sec. 4.4-4.5, 7.
- `swarm/M66/result.md` Sec. 5.2, 6.
- `swarm/M64/result.md` Sec. 6.
- `swarm/M67/REVIEW.md` verdicts 5-6.
- `swarm/S1/result.md` Sec. 1-3.
- `rounds/R10/STRATEGY_i.md` Sec. 1, 3, 5.
