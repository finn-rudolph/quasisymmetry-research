# M289 · Magnetic shear on a single quasisymmetric torus

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside the aim of round R25; the user asked for it
(20 Dec): "we still don't have a clear picture what kind of magnetic shear is possible with a single QS flux
surface. … Must iota' be zero? Or are there examples of nonzero shear? It should distinguish smooth vs analytic
fields."

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation). A **filling** is a nowhere-zero
$\mathbf B$ with $\nabla\cdot\mathbf B=0$, $\mathbf J\times\mathbf B=\nabla p$ on a solid torus $U$, a smooth first
integral $s$ whose levels $S_s$ are nested regular tori filling $U\setminus\Gamma$ about a closed axis $\Gamma$, and
$p$ constant on each torus. Pressure is unrestricted: nonconstant, constant with current (force-free), or vacuum; say
which class each result covers. Let $S=S_{s_0}$ be one interior regular torus with
$|\mathbf B|=b(M\vartheta_B-N\varphi_B)$, $b$ nonconstant, in joint Boozer angles of $S$ for one primitive pair
$(M,N)$, any helicity, resonant ($M\iota(s_0)=N$) or transverse. Nothing is required on the other tori. Shear means
$\iota'(s_0)\neq0$ in a regular label (the condition does not depend on which).

The question is whether shear at $S$ is compatible with a field that is genuinely non-symmetric near $S$:

- **(A) analytic.** $\mathbf B$ real analytic in Cartesian coordinates on $U$ including the axis, with no nonzero
  Killing field $K$, $[K,\mathbf B]=0$, on $U$ (by analyticity, on any open set). Can $\iota'(s_0)\ne0$? This is
  [2baabc0b](../../knowledge/graph/2baabc0b.md).
- **(S) smooth.** $\mathbf B$ smooth, with no nonzero Killing field commuting with $\mathbf B$ on **any open set
  meeting $S$**. Can $\iota'(s_0)\ne0$? A weaker version, still new: $\mathbf B$ commutes with a rotation on one side
  of $S$ only.

Wanted, for each of (A) and (S): an exact example with $\iota'(s_0)\ne0$, or a theorem forcing $\iota'(s_0)=0$, or a
constraint short of that (a sign, an identity tying $\iota'$ to other data on $S$, a class of helicities or pressures
excluded). Keep resonant and transverse tori, QA ($N=0$) and other helicities, and the pressure classes apart. A
collar of nested tori about $S$ without the axis is an acceptable intermediate (an example on a collar is a step
towards a filling; an obstruction on a collar is stronger than one on a filling); say which you prove.

## Why the strict versions

[OPEN_QUESTIONS 2.c](../../OPEN_QUESTIONS.md#2c-does-quasisymmetry-on-one-flux-surface-force-zero-magnetic-shear-there)
answers "no" from the smooth filling [5a842a33](../../knowledge/graph/5a842a33.md)
([X167 REVIEW](../X167/REVIEW.md#L23), items 4, 7). There the sheared QA tori lie inside a region where the field
commutes with a rotation; rotation is lost farther out, on a torus inside a band of **constant rational** transform.
So it answers the question for a field that is axisymmetric around $S$, and every non-symmetric example of a single
QS torus known so far has zero shear. The strict versions ask whether shear survives without that symmetry.

## What is known that the problem needs

1. **Zero-shear single tori exist, also analytic.** X141 resonant vacuum QA, $\iota=0$
   ([99f4cd15](../../knowledge/graph/99f4cd15.md)); transverse force-free QH, analytic through the axis
   ([2c218e3f](../../knowledge/graph/2c218e3f.md)); transverse QA and QH with $dp\ne0$
   ([d4dd018b](../../knowledge/graph/d4dd018b.md), analytic: [7a6b145b](../../knowledge/graph/7a6b145b.md)). All
   have closed lines and constant $\iota$.
2. **Where attempts at shear stopped.** Approximate sheared transverse QH: exact trace on the torus, force residual
   flat on it and $O(|\gamma|^N)$ for all $N$ ([0abde6c6](../../knowledge/graph/0abde6c6.md), X144). An all-order
   formal shear deformation of either X148 pressure example, no convergence
   ([7b714b57](../../knowledge/graph/7b714b57.md), [X148 shear.md](../X148/shear.md)). At fixed shear the crossed
   rationals near the torus impose matching conditions; the first different rational slope is open
   ([dce0af4c](../../knowledge/graph/dce0af4c.md), [X150 REVIEW, open questions](../X150/REVIEW.md#L219)). A
   necessary identity at integer $\iota$ on a transverse sheared torus, and local exclusion near the X144 $(1,2m)$
   example ([07660800](../../knowledge/graph/07660800.md)). The smooth transverse-QH question is
   [6b43c62c](../../knowledge/graph/6b43c62c.md).
3. **Restrictions on one torus.** Resonance with $dp\ne0$ is isodynamic, so a resonant QS torus has $p'(s_0)=0$
   ([bde114cd](../../knowledge/graph/bde114cd.md)); with shear $G=\mathbf B\cdot\nabla|\mathbf B|^2$ has normal order
   one somewhere ([8b534d33](../../knowledge/graph/8b534d33.md)). Analytic, X170: resonant shear needs growth of the
   angular spectrum of $|\mathbf B|^{2/k}$ ([63f3e5d1](../../knowledge/graph/63f3e5d1.md),
   [c8f8fa67](../../knowledge/graph/c8f8fa67.md), [e7405adc](../../knowledge/graph/e7405adc.md)); trigonometric
   resonant orbits ([a63fcd5b](../../knowledge/graph/a63fcd5b.md)); finite embedding spectra
   ([71828523](../../knowledge/graph/71828523.md), [2bc5eeb3](../../knowledge/graph/2bc5eeb3.md),
   [1f502959](../../knowledge/graph/1f502959.md)); transverse QA on a torus of revolution
   ([5b9fce30](../../knowledge/graph/5b9fce30.md)); separated total pressure
   $p+|\mathbf B|^2/2=F(x,y)-V(z)$: resonant QS forbids shear, irrational QS forces locally constant transform
   ([9fb472d0](../../knowledge/graph/9fb472d0.md)). Each needs a hypothesis that analyticity alone does not give.
   With shear and no rotation, analytic QS tori are finite in compact subsolids
   ([90812a34](../../knowledge/graph/90812a34.md)).
4. **Shear without QS is not the obstruction.** Landreman's sheared family
   ([refs/analytic_3d_equilibrium.tex](../../refs/analytic_3d_equilibrium.tex), section "Solutions with magnetic
   shear") is analytic, non-axisymmetric, with nested tori, $dp\ne0$ and varying $\iota$. No torus in it is QS
   ([a8cbc327](../../knowledge/graph/a8cbc327.md)). Its total pressure is separated in the sense of 9fb472d0
   ([brief/landreman_separated.txt](brief/landreman_separated.txt)), so inside that class only transverse QS at rational
   transform remains.
5. **Symmetry crosses sheared tori (smooth).** A Killing field commuting with $\mathbf B$ on one side continues
   across a torus where $\Omega(N,\mathbf B,[N,\mathbf B])$ never vanishes, and across any sheared torus when the far
   side has constant pressure ([ff24018c](../../knowledge/graph/ff24018c.md)). The one-sided version of (S) therefore
   needs local shear of changing sign and pressure on the far side, which is the open
   [ae364b1c](../../knowledge/graph/ae364b1c.md).

Neighbouring lanes running now: X314 (two analytic QS tori of one helicity) and M281 (smooth QS shells without
symmetry). A QS shell with shear would also answer (S); leave shells to M281 and work with one torus.

## What we learn

**If it works.** An analytic example is the first exact non-symmetric QS torus with shear and closes 2baabc0b; a
smooth strict example does the same for (S) and, if transverse QH, closes 6b43c62c. A theorem $\iota'=0$ for (A)
says that every exact QS surface in an analytic equilibrium without symmetry has zero shear; a counterexample to
"no QS with shear" could then live only among smooth non-analytic fields, and the lane should say whether (S) is
also closed or where in it a sheared torus could still be. A theorem for one class (resonant, QA, a pressure class)
leaves the others, and the result must name them.

**If it fails.** Name the step and the class where a sheared QS torus could still live, in each regularity.

## Setup

Fable 5.2 xhigh, in the repository (main checkout). Cores 10–11, at most 3 GB locally
(`SW_MEM_GB=3 swarm/sw run M289 ...`). The cluster is available under `rules/LANE.md`. Four hours from launch;
the orchestrator adds the start time. Write `result.md` with a table for (A) and (S) by resonance, helicity and
pressure class: precise hypotheses, proofs or reproducible evidence, evidence levels, and what remains open.

## Reading

[OPEN_QUESTIONS 2–2.c](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface);
the graph entries above (`swarm/sw facts show <id>`); [X167 REVIEW](../X167/REVIEW.md) items 4, 7, 9–10;
[X170 REVIEW](../X170/REVIEW.md), "What it answers"; [X148 REVIEW](../X148/REVIEW.md) item 10 and open question 1.
