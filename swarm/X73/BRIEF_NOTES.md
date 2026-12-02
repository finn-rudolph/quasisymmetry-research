# X73 brief notes (brief writer, 2 Dec)

**Closest earlier work.**
- M126 (`lane/result.md` Sec. 7, Prop. 7.1) reduced levels <= 4 to the flow X with Xi_4 constant and posed (R4).
- M132 (`result.md`, `REVIEW.md`) found P*, a real non-Killing level-4 solution with a helical axis, and classified
  the helical ones at all constants. Its first referee showed P* dies at level 5. Its second referee showed, on two
  engines, that no non-Killing helical-axis germ satisfies the level-5 W-equation: the leading pole coefficient is
  5760. So (R5) is equivalent to "every level-<=5 solution has a helical axis".
- X64 attacked (R4) by elimination and stopped at its gate.
- X68 was dropped by its brief writer (`swarm/X68/BRIEF_NOTES.md`). An argument at infinity at level 4 needs
  algebraic orbits, which nothing provides there; ends at the complex zeros of Q survive.
- X59 and X62 closed the degenerate-axis limit by "first integrals make the orbits algebraic, then a Newton polygon at
  a place at infinity".
- M128's referee (Open questions 2, Next steps 3) asked whether the equations force an algebraic relation along every
  orbit.

**What is new.** Level 5 in general. Only the helical family has been computed at level 5 so far. The first test below
gives the structural fact the brief rests on.

**First test** (about 1 h; cores 16-19; each run under 10 s, so no cluster). Scripts and outputs are in `brief/`.

*What was computed.*
- `export_L5.py` exports the level-4 and level-5 residuals of M132's first referee's engine (M126's `dalg`/`nearaxis`
  with the quintupole) to `res_L45.json` (0.9 MB, regenerable in 13 s; sha256 70534653...).
- `rank_test.py` integrates X64's flow X (`r4_exact.json`) as a Taylor series in s over F_p[e_1..e_9]/(e_i e_j). This
  gives each quantity's value together with its gradient on W, exactly mod p (p = 67108837 and 67108709, both
  = 1 mod 4).
- It then evaluates the level-5 residuals along the orbit to order s^2.

*Results.* Exact mod p, internally checked, at the points in `rank_test_*.txt`:
- Controls pass at every point. The level-4 residuals vanish at s = 0 with h_FFF = Xi_4(x), as do all nine partial
  derivatives; so X64's flow and Xi_4 agree with the engine's polynomials. Every function is U(1)-invariant.
  dW.X = 0.
- **Pointwise, level 5 fixes all five new constants.** At s = 0 the seven complex components (W12, W21, H04, H13,
  H22, H31, H40) have rank 5 and augmented rank 5 at every point tested, random or on V. So the new constants are
  rational functions on W, and level 5 says that they are constant along the orbit. With the s^1 rows added, the
  augmented rank is 6 off V and at P*, which is expected: P* fails level 5.
- **Generic rank 7.** Take Phi = (W, Xi_4, M_1..M_4, Xi_5). Here M is the four m's, solved from the W-equation and
  its s-derivative, and Xi_5 is h_FFFF, from H22. The variant with all five constants taken from the pointwise
  system gives the same ranks.

  | point | rank of dPhi |
  |---|---|
  | 4 random complex points of W | 7 |
  | P* (a symmetric fixed point) | 6 |
  | 2 random points of P*'s orbit Phi(x) (M132 Theorem A) | 7 |
  | 2 random points of the symmetric fixed set | 6 |

  7 is the most U(1) allows: W has 9 dimensions and the quotient 8.
- **Consequence.** Every solution of levels <= 5 whose orbit has one point outside Delta = {rank < 7} is, modulo
  U(1), an algebraic curve: a component of a level set of Phi. This is the algebraicity that X68 lacked at level 4,
  and a first answer to M128's question at level 5.
- **Why the fixed set lies in Delta: parity.** At a fixed point, the five even functions (W, Xi_4, m_FFF, m_FGG,
  h_FFFF) have differentials in the 4-dimensional dual of the fixed space, and the two odd ones (m_FFG, m_GGG) add at
  most 2, so the rank is at most 6. Orbits cross the fixed set transversally, since X is reversed by the symmetry. So
  this part of Delta is harmless.

**Likely failure point.** The second half of the route.
- *Places at infinity of the algebraic orbits.* At level 4 X68 found ends at complex zeros of Q with balance
  families of dimension 3-6. Whether level 5 kills them is not measured. The case analysis can turn into the per-end
  resonance list the user does not want.
- *The X-invariant part of Delta.* It is unknown beyond the symmetric fixed set.
- A global tool may avoid the case list. For a meromorphic vector field on a compact curve, the number of zeros
  minus the number of poles is 2 - 2g. In the helical case X = (C - x^2) d/dx on P^1 has two zeros, at the Killing
  points, and is regular at the blow-up x = infinity, where level 5 fails. I did not test this; it is not in the
  brief.
- A realistic 4-hour outcome is algebraicity proved plus part of the ends, which leaves an explicit locus. That still
  answers the critic's test, but not (R5).
- An explicit counterexample is not expected: the census evidence is helical-only at level 4, and helical solutions
  die at level 5.

**Recommendation: launch.**
- Unlike X68, the step X68 lacked (algebraic orbits) now has a measured basis. Unlike the level-4 censuses, the target
  is a statement about every solution, not about generic constants.
- What the brief changed against the problem as given:
  - It includes M128's angle (the user's addition), posed at level 5. The first test answers it generically and
    names where it can fail (Delta, the ends).
  - It states the helical equivalence and the scope in Q.
  - It routes the lane away from duplicating M132's level-4 census and ladder.
  - It prescribes no method beyond the user's preference for structure over computer algebra.
- For the referee: the first test is internally checked and unrefereed. The parity explanation of rank 6 on the
  fixed set is an argument checked at three fixed points, not a proof.
