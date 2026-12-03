# X75 brief notes (brief writer, 3 Dec)

**Closest earlier work.**
- X73 (`swarm/X73/result.md`, `REVIEW.md`) proved three things: constant curvature implies Killing at level 5
  (ACCEPTED); orbits are algebraic off E_6 (accepted in outline); and the table of zeros and poles of k on
  algebraic orbits (accepted in outline). It left two items open: transcendental orbits in E_6, and the
  alternative-2 pole with the zeros of k.
- X73's referee proposed this lane (Next steps 1-3): the remaining ends, dim Z, and the degree count.
- M132 holds the level-4 census and P*; it does not overlap.
- Nothing in R15 overlaps.

**What is new.** Nothing on the algebraic side beyond X73's leading orders, and nothing at all on E_6. The first
test below supplies a new fact: alternative 2 is the principal balance of X, and level 5 has poles of order 8 there.

**First test** (about 1 h of runs on cores 0-3; scripts and outputs in `brief/`).
- `alt2_kovalevskaya.py` (exact over Q(i)): in the Bishop gauge, alternative 2 is a weight-homogeneous balance of
  M126's flow X (weights 1 for K, Kbar, g, gbar, Q, Qbar; 2 for Q1, Qbar1; 4 for J).
  - Only omega_G enters the dominant part (top-weight terms of ImQQ3). The characteristic polynomial of the
    Kovalevskaya matrix does not depend on it.
  - Resonances: -1, 0, 0, 1, 1, 2, 2, 3, 4. The balance is principal.
- `alt2_laurent.py`, `alt2_constprobe.py` (mod p = 67108837, random constants; CLAIM):
  - Logarithmic obstructions at resonances 2, 3 and 4, one each, generically nonzero.
  - O2 is quadratic in an order-1 coefficient and depends on h_F, h_FF, omega_F, omega_G. When it has no root mod
    p, the reason is that its discriminant is a nonsquare at those constants (seed 3).
  - O3 is linear in an order-2 coefficient. O4 times the O3 slope is linear in l_FF.
  - Two log-free points were constructed to order 22 (seeds 2 and 4).
- Results along both log-free points:
  - Controls: w_0 is constant to precision.
  - Xi_4 is regular.
  - The four components of M and L have poles of order exactly 8. The recovery determinant has valuation -4 instead
    of the nominal -14.
- Measured: alternative 2 survives level 4 locally. At level 5 it meets up to 40 polar conditions on a 3-parameter
  family (plus constants).
- Not measured:
  - the rank of those conditions;
  - their constant-free leading parts;
  - alternatives 1 and 3;
  - E_6.
- Also: the degree count (Poincare-Hopf for D on the normalization) is consistent with the table alone, for
  example genus 0 with two equilibria. So "use the table to force constant curvature" needs exclusion of pole
  types, not the count.

**Likely failure point.**
- *Uniformity in the constants at alternative 2.* The obstructions and polar coefficients depend on the constants.
  A proof needs leading parts free of constants, or an elimination with constants symbolic. The 40 conditions make
  this plausible, but the 4-hour budget is tight.
- *E_6.* No route is known; the count is only heuristic. If the lane closes only the algebraic part, a
  counterexample can still live as a transcendental orbit in E_6. That is the same unknown set as before for that
  part, so the critic's test is only half answered. The psi-series idea (alternative 2 excluded for every level-5
  solution, logarithms included) is the most promising bridge, but it is untested.
- *Alternatives 1 and 3* are probably lower-dimensional balances and easier, but they are untested.

**Recommendation: launch**, with alternative 2 as the primary target and E_6 secondary.
- What the brief changed against the problem as given:
  1. **"Show that E_6 is empty" became "no moving orbit lies in E_6".** Emptiness is more than (R5) needs. With
     D w_0 = 0, the expected codimension 14 is below the 15 dimensions of state times constants, so E_6 may be
     nonempty at special constants.
  2. **"Use the table to force constant curvature" became "exclude every pole type of k at level 5".** The degree
     count alone does not contradict the table. A nonconstant k on a compact curve has a pole, so excluding the pole
     types suffices. The first test identifies alternative 2 as the generic case and shows that level 5, not level 4,
     is what can kill it.
- For the referee: the first test is mod p at two or three constant points and unrefereed.
  - The Kovalevskaya exponents are exact.
  - The statements "logarithms are absent at places of algebraic orbits" and "N = 2" are expected, not proved.
  - The count for E_6 is heuristic.
  - The referee's earlier count "(14-6)(8-6) = 16" treated D w_0 as a nonzero row.
