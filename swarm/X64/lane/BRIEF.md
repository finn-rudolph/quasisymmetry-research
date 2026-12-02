# Are the near-axis equations up to level 4 of finite type?

## The problem

Setting: a vacuum field $B=\nabla\chi$ that is quasisymmetric near a closed field line $\Gamma$ (the axis), with
$W|_\Gamma\ne0$; see the attached `X60_BRIEF.md`, known results 1-6. The axis is elliptic iff $h_F<0$. The conjecture
(N) is $h_F\ge0$. Killing data (the symmetry field $u$ is a Euclidean Killing field) are understood: a closed Killing
axis is a circle with $h_F\ge0$.

By M126's Proposition 7.1 (attached `M126_sections_4-7b.md`, Section 7; exact, `M126_code/reduce4.py`), the equations
up to level 4 along the axis are: a polynomial vector field $X$ on a 9-dimensional space $\mathcal W=\{(K,g,Q,Q',J)\}$,
depending on 7 constants, and one function $\Xi_4$ that must be constant ($=h_{FFF}$) along the integral curve. So the
solutions lie in $V=\{X^k\Xi_4=0,\ k\ge1\}\subset\mathcal W\times\mathbb R^7$ (dimension 16). The Killing family has
dimension 9, and at a nondegenerate Killing jet seven independent conditions cut it out.

**Problem (R4).** Does $V$ have a component other than the Killing family? If not, every QS germ is Killing through
level 4, and (N) and its stellarator-symmetric form follow (M126, Section 7). If yes, (N) needs level 5 or more, or
closedness of the axis.

**This lane decides (R4) as far as computer algebra allows, in two steps with a gate.**

1. **Feasibility (at most 1 hour).** Build $X$ and $\Xi_4$ (from `M126_code/`; the polynomials have $10^3$-$10^5$
   terms) and the prolongations $X^k\Xi_4$ modulo a prime, at random values of the 7 constants. Measure how far $k$
   can go, and whether a dimension test is affordable. The model is the attached
   `X59_referee_elimination.py`: it settled a smaller system of the same type (the degenerate limit of this one) by
   fixing random values of some coordinates in $\mathbb F_p$ and asking Singular whether the prolonged ideal, saturated
   away from the degenerate locus, is the unit ideal. Positive control: the Killing family must survive the test.
   **Gate:** if after 1 hour the test is not affordable at the needed $k$, write up the measurements and why, and
   stop.
2. **The test (if the gate passes).** At several random parameter points and two primes: is the dimension of $V$ at
   fixed constants that of the Killing family? Then, if it is: what is the exceptional set of constants where it
   fails (for instance the stellarator-symmetric constants, where M126 found one extra first-order direction at
   Killing data)? If it is not: describe the extra component (its dimension, a point on it, whether it contains real
   points with $h_F<0$).

## Known results (do not re-derive)

- Near a nondegenerate Killing jet, in $C^{11}$, there are no non-Killing solutions (M126, Theorem 5; 12-jet rank
  certificates). With $Q\equiv0$ there are none (Theorem 6). M126's numerical walk-down (Section 7b) reached only 10 of
  the 13-14 conditions needed and decided nothing.
- In the degenerate limit $W|_\Gamma\to0$ the analogous system is of finite type away from special constants, and its
  moving solutions are classified (X59, X62). At $W\ne0$, level 3 alone has no local first integral (X63). So no
  conserved quantity will shortcut this: it is an elimination question.
- The near-circle analysis (M126, Section 7f): through second order in the deviation from a circle (R4) has formal
  elliptic closed solutions, which higher orders exclude. So a component of $V$ with elliptic points would have to be
  far from circles, or not exist.

## How to work

This lane is computer algebra, deliberately: one yes/no question. Work modulo primes and at random parameter points;
report results as evidence with their parameters and primes, and positive and negative controls. No floating-point
searches. Singular is at `/usr/bin/Singular` (call it directly; the attached script used a project wrapper
`qslib.singular` that you do not have, so replace it by a small subprocess helper). Python 3.12 with python-flint,
sympy, numpy and scipy is at `~/Code/lanes/.venv/bin/python`; M126's code is plain Python (`dalg.py` is its
polynomial ring). `result.md`: what was computed, the measurements, the answer at the tested points, its scope.

## Setup

- Time limit: 2 hours from the start; the start time is added below. The feasibility gate is at 1 hour.
- Cores: 8 (0-7; pin your processes, e.g. `taskset -c 0-7`). Memory: 6 GB for all your processes together. No cluster.
- Attached in this directory: `X60_BRIEF.md` (the setting), `M126_sections_4-7b.md` (the hierarchy, Theorem 5,
  Proposition 7.1, (R4), the test of Section 7b), `M126_code/` (exact code; run from inside it), `polys/` (levels 3 and
  4 as exact polynomials, an independent form), `X59_referee_elimination.py` (the model test).

## Setup at the start

- Started: 2026-12-01 21:28 (workstation time; the command date shows it). Time limit: 2 hours, until 2026-12-01 23:28.
- Cores: 8 (0-7). Memory: 6144 MB for all your processes together.
