Last updated 2026-11-27 15:52 by the prior-art check of X56 (Codex)

# X56 — prior art for I112

## Closest earlier attempts

- **M48, M106.** Model J gives 76 raw rows or a 17-row core after inverting $hsg_1$. M106 decided stage 10 mod 65521 and 65519 in the complementary core charts and on $h=0$ (refereed CLAIM). [Fact ea4faafd](../../knowledge/graph/ea4faafd.md)
- **X47, I106, M108.** X47 closed native $h=0$ over $\mathbb Q$ and supplied $D(h,s)g_1^2$ in the ideal of the piece-A core by a 1769-square circuit with 77 exact left relations. Every possible piece-A jet projects to $D=0$. On slices, M108's alternative supports and orders gave smaller inferred common denominators, but the tested determinants still vanished at points of $C_V$, $C_{13}$ and $s=-h$. The existing determinant has degree at least 2600 on $h=3$ mod 65521. [X47 theorem](../X47/theorem.md#generic-two-parameter-base-in-characteristic-zero) · [M108 prior art, §§3–7](../M108/PRIOR_ART.md)
- **X47, X49, I107.** The lift at 65521 covers part of the boundary. In X49's level-8 quotient, graph comparison closes the integral low jets and some single-direction pole patterns. Multi-pole strata survived the necessary tests. At 65521 the tests report rank 13 of 14 with an $s$-tangent at all 40 normalized level-6 centres, after correction of the 10-centre evaluation error. [Facts d4dedf66](../../knowledge/graph/d4dedf66.md) · [0e37d935](../../knowledge/graph/0e37d935.md) · [3618a90b](../../knowledge/graph/3618a90b.md) · [X49 continuation verdicts 3–9](../X49/REVIEW_2.md#verdicts)

## What is new

I112 replaces the guard-divided core by the raw level-8 quotient and keeps $h,s$ as coefficients. The exact $s=0$ solution graph forces every ordinary fixed-support Cramer determinant for I112's target to carry $s$. This obstruction comes from the raw solution graph itself.

## Cheapest decisive first test

Let $F_i$ be the quotient raw rows, $A$ the coefficient matrix whose columns are the chosen jet-monomial multiples of $F_i$ over $\mathbb Q[h,s]$, and $e$ the coefficient vector of $g_1^k$. Put $M=A[R,C]$ and $d=\det M$. For the target $s^m e$, a valid adjugate circuit, including the omitted equations, satisfies
\[
d s^m e=A_C\operatorname{adj}(M)s^m e_R.
\]
Cancel $s^m$ in this polynomial vector identity. This gives $d g_1^k\in(F_i)$ before specialization. The raw $s=0$ graph has $g_1=1$ at every $h$, so evaluation gives $d(h,0)=0$. The conclusion $s\mid d$ holds for every support and pivot choice and every $m,k\ge0$. Both proposed corner lines therefore have zero determinant constant term. This exact argument replaces a point lift and sampled line orders.

The exporter test regenerates 76 stage-10 rows over $\mathbb Q$ and verifies the level-8 decomposition row by row. Two constant pivots leave 74 rows. Substituting $s=0,\ k3v0=-g_1/12-h^3/3$, with $h,g_1,k4v0,\ldots,k7v0$ free and the other coordinates zero, makes all 74 rows identically zero. The control $h=s=0,\ g_1=1,\ k3v0=-1/12$ also vanishes exactly. At the corner the 16-column normal Jacobian, including $s$, has full rank along the graph after inverting $g_1$. Fourteen pivots leave a two-column block with 629 nonzero minors. Their ideal with the inverse guard is unit over $\mathbb Q$, mod 65521 and mod 65519 in Singular. The run took 6.3 seconds. These exact computations are internal to the check and relative to model J. [Command and log](prior/graph.txt)

A separate attempt at a rational standard basis modulo $(h,s)^3$ ended at the 220-second cap without membership results. Even an answer on that thickening would address finite raw coordinates. [Unfinished run](prior/thick_unfinished.txt)

## Expected failure mode and replacement

A guarded certificate $u(h,s)(hsg_1)^N\in I$ with $u(0,0)\ne0$ could still exist, where $I=(F_i)$. A Cramer proof could certify exact powers of the guards dividing a determinant and show that the remaining factor has nonzero constant term. It could also divide exact row combinations by $h$ or $s$ on the torus, using boundary syzygies to change the columns. A line-order test prices a particular candidate. The bivariate divisibility and left relations need their own checks.

The characteristic-zero test is whether $E=(I:(hsg_1)^\infty)\cap\mathbb Q[h,s]$ contains an element with nonzero constant term. Adjoining an inverse for $hsg_1$ and eliminating gives the same kernel of the map from $\mathbb Q[h,s]$ to the ring of the guarded jets. Thus $V(E)$ is the closure of the piece-A projection. Stacks 056A starts “If $A \to B$ is a ring map with kernel $I$, then the scheme theoretic image”. Stacks 01R8 starts “Let $f : X \to Y$ be a morphism of schemes.” [Stacks 056A](https://stacks.math.columbia.edu/tag/056A) · [Stacks 01R8](https://stacks.math.columbia.edu/tag/01R8)

The main risk is that the divisions leave non-guard factors through the origin or a support too large for an exact lift. A finite-jet Jacobian yields a determinant involving jet coordinates, so the graph test leaves simultaneous poles open. The known modular guarded unit gives no size estimate for an exact identity. A characteristic-zero $u$ cuts out a principal open and, after clearing denominators, excludes reductions above primes where its constant term is a unit.

## What remains for Theorem A0

A corner certificate reduces piece A to $D=u=0$. Each component of $D=0$ through the origin then has only finitely many candidate base points. Components missing the origin can survive in full. Close each remaining component or fixed fibre with all $g_1\ne0$. Rational components can use K65 on verified parametrizations. The unidentified $C_{13}$, other shared factors and the size of $D$ leave the remainder unpriced by this test. M108 estimated the full bulk determinant/resultant approach at roughly 10% odds and thousands of cluster core-hours. [M108 cost analysis](../M108/PRIOR_ART.md#7-what-a-lane-would-deliver-the-odds-the-price)

For the lift at 65521, a cleared $u$ with unit constant term covers every reduction with both $h,s$ in the maximal ideal, including the triple corner, whatever the nonzero $g_1$'s valuation. The $g_1$-edge rank drops and $z$-unit thickness, guard corners outside that open, parameter poles and mixed jet infinity would still need coverage. Part (ii) and piece B are exact. The local Killing implication needs the full remaining piece A. Nested-axis nonexistence needs only the real strict-extremum subset with $h\ne s$. [Theorem A0 and scope](../../knowledge/graph/881d8f5d.md) · [Part (ii)](../../knowledge/graph/ec5ecdc5.md) · [X53 backbone §4](../X53/backbone.md#4-reduction-to-jets-at-a-crossing)

## Required reading

Read K23, K59, K65, K67 and K84 in `knowledge/methods.md`, the (AX0)(i) ledger in `knowledge/attempts.md`, and R11 I106, I107, I109, I112. Use `swarm/sw facts show` on 6957894c, 23824c47, ea4faafd, ec5ecdc5, d4dedf66, 0e37d935, 3618a90b and 881d8f5d. Read X47's generic two-parameter certificate, X49's quotient construction and the corrected continuation verdicts for the open strata, and M108 §§3, 5–7.

## Recommendation

**Do not launch I112 as posed.** A raw determinant regular at the origin has zero chance for the ordinary circuit. The replacement is a gated structural target for an exact guard-cleared identity. Heuristic odds of finding a corner certificate by the replacement are 10–20% in one or two agent sessions. Price the first structural gate at 2–4 hours on four local cores. Size any reconstruction from the candidate's measured support. A full A0 proof remains low-odds on existing routes even with a corner certificate. No cluster job is needed for this gate. [Candidate brief](MISSION.md)
