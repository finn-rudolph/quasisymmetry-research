# M290 · Sums of quasisymmetric fields: shared and different symmetry fields

Question 4 of [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md#4-what-structure-does-the-space-of-quasisymmetric-solutions-carry),
made precise. Read its full text, including the vacuum example of why there is no general addition rule.

## The problem

A **QS pair** on a connected open set $W\subset\mathbb R^3$ is $(\mathbf B,\mathbf u)$ with
$\nabla\cdot\mathbf B=\nabla\cdot\mathbf u=0$, $\mathbf B\times\mathbf u=\nabla\psi$ with $\nabla\psi\ne0$,
$\mathbf u\cdot\nabla B=0$ ($B=|\mathbf B|$) and $\mathbf B\cdot\mathbf u=C(\psi)$. These are the open-tube conditions of
Question 4; on tori, ask in addition for the Boozer form of [PROBLEM_STATEMENT.md](../../PROBLEM_STATEMENT.md#goal).
Write $h_{\mathbf u}=L_{\mathbf u}g$ for the strain of $\mathbf u$. A field is Killing iff $h_{\mathbf u}=0$.

Decide when a sum of QS fields is QS, in three parts. The order is the order of priority.

**(A) A shared symmetry field.** Let $(\mathbf B_1,\mathbf u)$ and $(\mathbf B_2,\mathbf u)$ be QS pairs on $W$.
1. Prove or refute: if $(\mathbf B_1+\mathbf B_2,\mathbf u)$ is also a QS pair, then $h_{\mathbf u}=0$ at every point
   where $\mathbf B_1,\mathbf B_2,\mathbf u$ are linearly independent.
   *Reason to expect it:* $[\mathbf u,\mathbf B_i]=0$ gives $\mathbf u(|\mathbf B_i|^2)=h_{\mathbf u}(\mathbf B_i,\mathbf B_i)$
   and $\mathbf u(\mathbf B_i\cdot\mathbf u)=h_{\mathbf u}(\mathbf B_i,\mathbf u)$. So QS of the sum is the bilinear
   condition $h_{\mathbf u}(\mathbf B_1,\mathbf B_2)=0$, and $h_{\mathbf u}$ is trace-free.
2. Classify the QS pairs $(\mathbf B',\mathbf u)$ that share a non-Killing $\mathbf u$ with a given $(\mathbf B,\mathbf u)$.
   Expected: $\mathbf B'=a(\psi)\mathbf B+\beta(\psi)\mathbf u/|\mathbf u|^2$, with $\mathbf u(|\mathbf u|^2)=0$ where
   $\beta\ne0$. Then add force balance for $\mathbf B'$ and for the sum: with pressure, force-free and vacuum.
   **Control:** the known solutions have $\mathbf u=p'(\psi)\mathbf K$ with $\mathbf K$ Killing, and this
   $\mathbf u$ is *not* Killing where $p''\ne0$. The classification must reproduce what is true for them in
   Grad–Shafranov form.
3. On tori: what changes with the Boozer form, in particular when all field lines close.

**(B) Different symmetry fields in the linear classes.** Vacuum fields ($\nabla\times\mathbf B=0$) and linear Beltrami
fields with one eigenvalue ($\nabla\times\mathbf B=\lambda\mathbf B$) form vector spaces. There, force balance of a
sum is automatic and only quasisymmetry is in question. Let $\mathbf B=\mathbf B_0+\mathbf B_1+\mathbf B_2$ near a
straight axis. Here $\mathbf B_0$ is invariant under both $\partial_z$ and $\partial_\theta$, and $\mathbf B_i$ is
invariant under the screw $\mathbf K_i$, with $\mathbf K_1\nparallel\mathbf K_2$. Assume neither $\mathbf B_i$ is
invariant under both $\partial_z$ and $\partial_\theta$.
- Target theorem: $\mathbf B$ is not even weakly quasisymmetric on any open set. That is,
  $T=\det(\nabla F,\nabla G,\nabla H)\not\equiv0$, with $F=|\mathbf B|^2$, $G=\mathbf B(F)$, $H=\mathbf B(G)$.
- Give the sharp list of exceptions if the statement is false as posed. Examples: amplitudes on special loci, or
  pitches for which the mode lines coincide.
- Then the tubes whose axes are not straight. A circle or a helix is preserved by only one continuous Euclidean
  motion. So Killing-QS fields about the same such axis share their symmetry, and in a linear class their sums are
  QS. Check this, and say what happens for summands about different axes.

**(C) The map of operations.** Collect, with proofs or pointers, the natural operations that do produce QS
equilibria, and state precisely what is excluded. Candidates: Euclidean motions and scalings;
$\mathbf B\mapsto a\mathbf B$; the toroidal-field shift; superposition for linear Grad–Shafranov profiles;
data-preserving maps; $\mathbf u\mapsto f(\psi)\mathbf u$. Also: is the set of symmetry fields of one $\mathbf B$
closed under the bracket? Do (A) and (B) answer the closing question of Question 4, "What compatibility conditions
suffice when the symmetry directions differ?" State the answer.

## What is known

- **Weak quasisymmetry is local and testable:** [L4 Lemma 1](../L4/lemma1_test_structure.md). On the stratum
  $dF\wedge dG\ne0$, $G\ne0$, $T\equiv0$ iff a weak QS field exists locally, and then $\mathbf u=\lambda\,\nabla F\times\nabla G$.
  For analytic vacuum fields $T\equiv0$ on one open set propagates (Lemma 1(c)). Weak vs Boozer form:
  [PROBLEM_STATEMENT.md](../../PROBLEM_STATEMENT.md), K12.
- **Flat QS vacuum tubes are Killing:** fact `d1f7594a`; statement and hypotheses in
  [statements/area_condition_vacuum.md](../../statements/area_condition_vacuum.md). Check hypothesis 4 ($W\ne0$ on
  the axis) before using it for (B). In the vacuum example of Question 4, $dF$ vanishes to order $r^3$ on the axis,
  so $W=0$ there and the fact does not apply as stated.
- **Strain criteria for Killing:** M139's facts `2b5e496e`, `958cc407`, `f1cc4d3d` (vacuum, $g(\mathbf u,\mathbf B)=1$),
  and X80's `79ea58dd`. [M275](../M275/lane/result.md) Lemma S3: on its set $V^*$, $h_{\mathbf u}\mathbf u=0$ implies
  $h_{\mathbf u}=0$. Its §11: data-preserving maps carry QS pairs to QS pairs; its referee
  [accepted this and found no sum rule](../M275/REVIEW.md).
- **Tori:** QS on every torus of a filling forces a rotation (fact `fc0f10e6` and its sources, the smooth extension of
  [X162](../X162/proof.md)). So on tori with QS throughout, the only sums left are sums of axisymmetric fields.
- **Jets:** near a closed axis the QS jets over fixed lower-order data form an affine space
  ([M277 result, item 6](../M277/result.md)). Its directions are shear and transported pairs. The first nonlinear
  constraint is bilinear: periodicity of $\beta_4$ requires $j_2H_2=0$ ([M278 §1](../M278/result.md#1-the-notion-of-a-fourth-order-jet)).
  This is context; it is not part of the task.
- **First test (brief writer):** [brief/beltrami_sum.py](brief/beltrami_sum.py), output
  [brief/beltrami_sum.txt](brief/beltrami_sum.txt). Background: the Lundquist field ($\lambda=1$). Added at amplitude
  $1/5$: Chandrasekhar–Kendall modes. One mode $(1,\tfrac12)$ gives $T=0$ exactly. The sums
  $(1,\tfrac12)+(1,-\tfrac12)$ and $(1,\tfrac12)+(2,\tfrac13)$ give $|T|/\max|\nabla|^3$ between $4\cdot10^{-4}$
  and $5\cdot10^{-2}$ at three points. The run used 30 digits and $\operatorname{curl}\mathbf B-\lambda\mathbf B\sim10^{-31}$.
  So the vacuum example extends to linear Beltrami fields, at these points.

## What is wanted, and what it teaches

Wanted: (A) as a theorem with its classification; (B) as a theorem, or the sharp list of exceptions with
an example for each; (C) as a short, checked map. Each claim needs its evidence level.

If (A) and (B) hold as expected, the answer to Question 4 is negative. Superposition does not create quasisymmetry.
Sums with a shared symmetry field keep the flux surfaces and move only within $\mathrm{span}(\mathbf B,\mathbf u)$.
Sums with different symmetry fields are not quasisymmetric even in the weak sense. Superposition is then ruled out
as a route to a non-Killing QS field.

A nontrivial operation could then still live in three places. The first is the nonlinear classes with pressure, where
the cross force $\mathbf J\times\mathbf B'+\mathbf J'\times\mathbf B$ must be a gradient and a symmetry field might be
built from both. The second is fields QS on one torus only (Question 2), where summands do not share surfaces. The
third is non-Killing QS pairs on open tubes, of which none is known. If the lane closes (A) and (B), say which of the
three it has narrowed. This lane does not advance the round's formalization aim; it settles a structural side
question that the user asked for.

If (A) fails, the counterexample is a non-Killing $\mathbf u$ with a three-dimensional isotropic span, which is
new and important. If (B) fails, a sum with different symmetries is weakly QS. Then test it for the Boozer form and
for nested surfaces, because it would be a candidate for Question 2 or for the main problem.

## Setup

Repository lane (main checkout), Opus max. Cores 6-7, 3 GB, time limit 4 h; the orchestrator adds the start time.
The cluster is available ([rules/CLUSTER.md](../../rules/CLUSTER.md)). Rules: [rules/LANE.md](../../rules/LANE.md),
[rules/COMMON.md](../../rules/COMMON.md).

## Reading

OPEN_QUESTIONS.md §4; [L4 Lemma 1](../L4/lemma1_test_structure.md);
[statements/area_condition_vacuum.md](../../statements/area_condition_vacuum.md); M275
[result.md](../M275/lane/result.md) Lemma S3 and §11.
