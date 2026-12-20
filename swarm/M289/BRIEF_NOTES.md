# M289 brief notes

**Closest earlier work.**
- X167: smooth sheared QA interval ([5a842a33](../../knowledge/graph/5a842a33.md)). The field commutes with a rotation
  there, and rotation is lost on a torus with constant rational transform. This gives the "no" of OPEN_QUESTIONS 2.c.
- X144, X148, X150: sheared transverse QH/QA on one torus. Results: approximate only (0abde6c6), formal only
  (7b714b57), crossing conditions (dce0af4c, 09997a2d open).
- X170: analytic restrictions on one sheared torus, each under an extra hypothesis (finite spectrum, separated total
  pressure, torus of revolution, trigonometric orbits). Its verdict: 2baabc0b open, with no example and no theorem.

**What is new.** The problem as posed in the graph is closed in the smooth case only by a field that is
axisymmetric around the torus. The brief therefore states the smooth question strictly: no Killing symmetry on any
open set meeting $S$, with a one-sided version below it. It puts (A) and (S) side by side and asks for a table by
resonance, helicity and pressure. It also adds two connections:
- the continuation theorem ff24018c reduces the one-sided smooth route to ae364b1c;
- Landreman's sheared family lies in the separated class of 9fb472d0 (see below).

**First test.** `brief/landreman_separated.py` (mpmath, 50 digits, central differences), output in
`brief/landreman_separated.txt`. At 5 points of Landreman's sheared family ($\varepsilon=0.3$, $S=1.2$,
$\lambda=1.4$):
- $\nabla\cdot\mathbf B$ and the force residual are at most $1.4\times10^{-24}$;
- $\partial_x\partial_z$ and $\partial_y\partial_z$ of $p+|\mathbf B|^2/2$ are at most $1.3\times10^{-28}$,
  against $|\partial_z(\cdot)|\approx0.27$.

This is a numerical CLAIM. It is also visible exactly in the formulas: $W$ depends on $(x,y)$ only, and
$p+|\mathbf B|^2/2=p_a-Q=p_a+|W|^2/2-\sin^2(\lambda z)/(2\lambda^2)$. So the only known analytic non-symmetric
sheared equilibrium family is in the class where 9fb472d0 already forbids resonant QS with shear and forces locally
constant transform at irrational QS. Deforming it inside that class leaves only transverse QS at rational transform.

The test does not decide whether the lane will succeed. In about 15 minutes I found no cheaper decisive
computation: the question is open at the level of the existence of an example.

**Likely failure point.** Shear makes rationals accumulate at $S$ from both sides. Every known attempt stopped at
the conditions those crossed rational tori impose:
- the X150 matching, where the first different rational slope is open;
- the non-convergence of the X148 and X144 series.

The analytic restrictions all need an extra structural hypothesis. A 4 h lane will most likely produce a new
restriction in one class (for example transverse rational, or one pressure class), or the one-sided smooth case
through ae364b1c, rather than the full table.

**Recommendation.** Launch: the user asked for it, and it is outside the R25 aim. It clarifies 2.c, which the graph
records as answered when the answer comes only from a symmetric field. The brief changed the problem as given in
these ways:
- It made "non-symmetric near $S$" explicit for smooth fields. Without that, X167 answers the question trivially.
- It fixed the setting: a filling, any pressure, any helicity, with collars allowed as intermediates.
- It left shells to M281 and two tori to X314.

I suggest an `OPEN_QUESTIONS.md` 2.c edit at merge, saying that the smooth "no" comes from a locally axisymmetric
field.
