Last updated 2026-12-01 by the brief writer of X60 (Claude Opus 5.5)

# X60 brief notes: an energy identity for levels 3-4 (M126 review, next step 4)

**Closest earlier work.**
- M126 (`swarm/M126/lane/result.md`): level 2 in closed form (Thm 3, hyperbolic form), levels 3-4 as polynomials (Thm 4,
  Prop 5.1, Prop 7.1), the loop identities (S4.1), (LM) (Sec. 7c S4 item 1, l. 2083), loop inequalities at levels 3-4
  that stay affine in the unsigned constants (S4 items 2-3), and "S5. What is missing": no combination eliminating the
  constants found. The near-circle analysis (Sec. 7f). Referee (`swarm/M126/REVIEW.md`): verdict 6 and "The loop
  identity" (3): S4 items 2-4 are not a route as they stand; the operator reading D^2 k = h_F k; next step 4 is this
  lane.
- Round 3 (`swarm/ORCH/referee_round3.md` l. 1155-1340): M23 (third-order vacuum system in Garren-Boozer form, no
  Lyapunov function, no sign), X28 (no sign argument), M20 (positivity search negative: refined Kato, a Weitzenboeck
  form without contradiction).

**What is new.** (A), levels 3-4 in invariant operator form, exists nowhere (only level 2, as the referee's remark).
(B) as a precise question, an identity eliminating the seven unsigned constants or a negative for a stated natural
class, is new; M126's S5 states it informally.

**First test** (scripts in `swarm/X60/brief/`, all through `swarm/sw run X60`, each under a minute).
- `t1_level2_operator.py`, exact, PASS: M v <-> 2Q conj(v); D preserves the area form (SL(2)-connection); Dk <-> g,
  D^2 k <-> g' + 2Q conj(g), so (L2) <=> D^2 k = h_F k; W|_Gamma = 4 omega(k, Dk), constant; the energy identity behind
  (S4.1); the pointwise identity behind (LM) in operator form; Killing germs h_F = 4|Q|^2 - tau^2;
  [M1, M2] = 8 Im(conj(Q1) Q2) J0 and M^2 = -det(M) Id.
- `t2_level3_hyperbolic.py`, exact, PASS: M126's level-3 hyperbolic form (S3, checked there only numerically) holds
  exactly with the referee-confirmed C3: the three level-3 constants enter only as h_FF, through a cubic in z, and
  through an exact derivative.
- Known solutions: the referee's exact helical test (`swarm/M126/review/A_hierarchy/helical.py`, scratch copy, 6 s):
  (L2), (D), c, C3, O, w11, e03, e12 hold identically. The attached loader `polys/ring.py` passes its self-check under
  the lane's Python (3 s; run with `taskset -c 8-15` directly, not through `swarm/sw run`).
- What it shows. The brief's level-2 statements are exact. From T2: a loop integral of the level-3 equation against a
  local weight f keeps h_FF times the integral of f, and omega_F, omega_G times integrals that do not vanish
  identically; so no identity linear in the level-3 equation with local weights removes the constants. The elimination
  must combine levels, or use products of equations, or the first-integral form of the constants. This does not
  decide whether (B) is within reach.

**Likely failure point.**
- The positive part amounts to (N). Using only levels <= 4 it would prove more than (N): no real elliptic closed
  solution of M126's (R4), which is open. Unlikely in 4 h.
- The negative part has its witness: known result 7(d) of the brief (first-order elliptic closed axes on the
  exceptional set pass every level-<=4 equation through order eps). But the class must be chosen with care. In the
  small-W scaling, the frequency-2nu part of a multiplier at order eps^2 times the order-eps^2 residual is O(eps^4), the
  order of h_F; so a class with arbitrary local multipliers can in principle see the obstruction. A natural restriction
  is the degree of the multipliers in M and its derivatives (M = O(eps) there). Expect a negative of modest strength,
  and a possible dispute over whether the class is natural; the referee should judge it against the brief's criterion
  (intrinsic, contains (S4.1), (LM) and identities that use levels 3 and 4).
- (A) is concrete and checkable against the attached polynomials, and likely to come out.

**Recommendation: launch.** The problem is well posed as a two-sided question once "natural" is pinned down; the
realistic outcome is (A) plus a careful negative. Changes against the problem as given:
- (N) is stated for the field alone (QS germ, item 3 with h and w), as h_F >= 0 (equivalent; M126's referee checked the
  equivalence). Statement: `statements/N_closed_axis.md` (verbatim the brief's first section), dictionary next to it.
- "Natural" made precise, so that a negative cannot be trivial; the identity may use any level.
- Level-2 facts implied by the referee's operator reading added as known results, checked exactly (T1): D is an
  SL(2, R)-connection, (k, Dk) is a frame in which D is constant, M126's hyperbolic point z is the metric of N in that
  frame, (S4.1) also as h_F <|k|^2> = <2<Mk, Dk> - |Dk|^2>, (LM) as h_F = <|Dk|^2/|k|^2> - 2 omega_0 <tau/|k|^2>.
- Left out: M126's S4 items 2-3 and S5 (attempts), Theorems 5, 7, 8 (only a one-line list of known cases), the explicit
  Xi of Prop 7.1, the polynomials E1-E3, Phi and R(x) of Props 7.12-7.14.

**Overlap with X59.** X59's problem (closed solutions of the small-W limit equations) is the setting of known result
7(a)-(d). A global answer from X59 would be the global form of X60's test case; the referee should compare a negative
from X60 formulated in that regime with X59's result.

**For the launcher.** Copy `swarm/X60/attach/polys/` into the lane directory as `polys/`. The seven `.txt` files are
byte copies of `swarm/M126/review/lanepolys/` (exported from M126's engine; confirmed term by term by the referee's
independent derivation, REVIEW.md verdict 4). sha256:

    56ef5b1555b608c436e0f51b1341bdbdba52027a045a77e1e8c99a92cbab9a18  polys/C3.txt
    7bbe397c706bc8a60a5ec8dacc627fce2d44e9ecc8614797aceef69716a5085d  polys/c.txt
    c5c5ed970cbe8a1ba452c1a788f21c8aacaa2cfd12ccc1a5ae4670172149c256  polys/e03.txt
    5407afc36c2cc109580863928b5bd0c348420e2e27c0b94a415568e9181b96fe  polys/e12.txt
    1ed9a4fb990f5af97abc5b909721432fec756a4561c4911659a9b2dc7f990c42  polys/O.txt
    c50cd73b0533079bbe0a3d278db8c3bbaaf90e379f5f7314a129926a9447fdaf  polys/w0.txt
    f1e89ec03c3fb1ee5bbc267775953344bcadbe8bd7db7e75ab4b0fd219a854aa  polys/w11.txt

The brief's Setup leaves the start time to the launcher (as in M126's lane brief, "Setup at the start").

**On the rules.** `rules/BRIEF_INDEPENDENT.md` asks to check a statement against the project's engine on random jets.
`qslib` has no near-axis engine; I checked against M126's engine as confirmed by its referee, and on exact helical
solutions. A near-axis statement needs this exception, or a near-axis engine in `qslib`.
